# Target: Azure (docs/azure.md). Starts from the Marketplace image pinned in image.yml and publishes
# a version of this image's definition into the run's gallery. Every value comes from azure.yml and
# the gallery stage's outputs, through scripts/images.py, so nothing here is site-specific.

variable "azure_base" {
  type = object({
    publisher = string
    offer     = string
    sku       = string
    version   = string
  })
  default     = null
  description = "The Marketplace image the build starts from, pinned in image.yml."
}

variable "azure_subscription_id" {
  type        = string
  default     = ""
  description = "The subscription of the run's gallery."
}

variable "azure_location" {
  type        = string
  default     = ""
  description = "The run's region, from azure.yml."
}

variable "azure_security_type" {
  type        = string
  default     = "TrustedLaunch"
  description = "The image definitions' security type, from azure.yml: TrustedLaunch or TrustedLaunchSupported."
}

variable "azure_vm_size" {
  type        = string
  default     = ""
  description = "The build VM's size, from azure.yml."
}

variable "azure_os_disk_size_gb" {
  type        = number
  default     = 64
  description = "The OS disk's size, from azure.yml: bigger than the Marketplace image's, for the CIS volumes the base play carves at its end."
}

variable "azure_allowed_inbound" {
  type        = list(string)
  default     = []
  description = "The addresses allowed to reach the build VM over SSH: the build host's public address."
}

variable "azure_tags" {
  type        = map(string)
  default     = {}
  description = "Tags on the build's temporary resources, from azure.yml."
}

variable "azure_gallery" {
  type = object({
    resource_group = string
    name           = string
    image_name     = string
    image_version  = string
  })
  default     = null
  description = "Where the build publishes: the run's gallery, this image's definition and the run's version."
}

source "azure-arm" "image" {
  use_azure_cli_auth = true
  subscription_id    = var.azure_subscription_id
  location           = var.azure_location
  vm_size            = var.azure_vm_size
  azure_tags         = var.azure_tags

  os_type         = "Linux"
  image_publisher = var.azure_base.publisher
  image_offer     = var.azure_base.offer
  image_sku       = var.azure_base.sku
  image_version   = var.azure_base.version

  # Trusted launch (Secure Boot and a vTPM) when the image definitions are TrustedLaunch (azure.yml
  # security_type): Azure captures a trusted launch VM only into such a definition.
  security_type       = var.azure_security_type == "TrustedLaunch" ? "TrustedLaunch" : null
  secure_boot_enabled = var.azure_security_type == "TrustedLaunch"
  vtpm_enabled        = var.azure_security_type == "TrustedLaunch"

  # Canonical publishes no LVM image, so the base play carves the volumes CIS asks for at the end of
  # a bigger OS disk, never on a data disk: Terraform's azurerm_linux_virtual_machine cannot make a
  # VM from an image that carries one. The custom data stops cloud-init growing the root partition
  # into that space on the build VM.
  os_disk_size_gb  = var.azure_os_disk_size_gb
  custom_data_file = "${path.root}/azure-arm/build-user-data"

  shared_image_gallery_destination {
    subscription         = var.azure_subscription_id
    resource_group       = var.azure_gallery.resource_group
    gallery_name         = var.azure_gallery.name
    image_name           = var.azure_gallery.image_name
    image_version        = var.azure_gallery.image_version
    storage_account_type = "Standard_LRS"

    target_region {
      name = var.azure_location
    }
  }

  # SSH from the build host only. Packer makes the build VM's key and account itself.
  allowed_inbound_ip_addresses = var.azure_allowed_inbound
  communicator                 = "ssh"
  ssh_username                 = var.build_username
}
