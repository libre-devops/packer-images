variable "gallery_name" {
  description = "The gallery's name, from scripts/images.py (azure.yml name_prefix and location_short, and the run's id)."
  type        = string

  validation {
    condition     = can(regex("^[A-Za-z0-9]{1,80}$", var.gallery_name))
    error_message = "gallery_name must be 1 to 80 letters and digits."
  }
}

variable "security_type" {
  description = "The image definitions' security type (azure.yml security_type): TrustedLaunch, so every VM from an image uses Secure Boot and a vTPM, or TrustedLaunchSupported, so each may. The build VM runs to match."
  type        = string
  default     = "TrustedLaunch"

  validation {
    condition     = contains(["TrustedLaunch", "TrustedLaunchSupported"], var.security_type)
    error_message = "security_type must be TrustedLaunch or TrustedLaunchSupported."
  }
}

variable "gallery_sharing" {
  description = "How the gallery is shared (azure.yml gallery_sharing): Private, this tenant only through Azure RBAC, or Groups, also shared directly with chosen subscriptions or tenants."
  type        = string
  default     = "Private"

  validation {
    condition     = contains(["Private", "Groups"], var.gallery_sharing)
    error_message = "gallery_sharing must be Private or Groups."
  }
}

variable "images" {
  description = <<-EOT
    Image definitions to make, keyed by image name (images/<name>), as `scripts/images.py azure-vars`
    writes them from each image's image.yml: its OS type, a description, and the identifier
    (publisher, offer and sku) that is unique in the gallery.
  EOT
  type = map(object({
    os_type     = string
    description = string
    identifier = object({
      publisher = string
      offer     = string
      sku       = string
    })
  }))
}

variable "location" {
  description = "The Azure region for the run (azure.yml location), for example uksouth."
  type        = string
}

variable "resource_group_name" {
  description = "The run's resource group, from scripts/images.py, which also deletes it as a last resort."
  type        = string
}

variable "run_id" {
  description = "Identifies the run in every name, so two runs never collide: the GitHub run id in CI, or a local one. Letters and digits only, since gallery names cannot contain hyphens."
  type        = string

  validation {
    condition     = can(regex("^[a-z0-9]{1,20}$", var.run_id))
    error_message = "run_id must be 1 to 20 lower-case letters and digits."
  }
}

variable "tags" {
  description = "Tags for everything the run makes (azure.yml tags); the run adds its id."
  type        = map(string)
  default     = {}
}
