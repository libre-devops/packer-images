# Target: Azure (docs/azure.md). Starts from the golden image's version in the run's gallery, as the
# qemu target starts from its disk, and publishes a version of this image's definition beside it. Every value comes from azure.yml and
# the gallery stage's outputs, through scripts/images.py, so nothing here is site-specific.

variable "azure_base_image_name" {
  type        = string
  default     = ""
  description = "The golden image this role image builds on, whose version in the run's gallery is the source."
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

  os_type = "Linux"

  shared_image_gallery {
    subscription   = var.azure_subscription_id
    resource_group = var.azure_gallery.resource_group
    gallery_name   = var.azure_gallery.name
    image_name     = var.azure_base_image_name
    image_version  = var.azure_gallery.image_version
  }

  # Trusted launch (Secure Boot and a vTPM) when the image definitions are TrustedLaunch (azure.yml
  # security_type): Azure captures a trusted launch VM only into such a definition.
  security_type       = var.azure_security_type == "TrustedLaunch" ? "TrustedLaunch" : null
  secure_boot_enabled = var.azure_security_type == "TrustedLaunch"
  vtpm_enabled        = var.azure_security_type == "TrustedLaunch"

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
