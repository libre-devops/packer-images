locals {
  tags = merge(var.tags, { RunId = var.run_id })
}

module "rg" {
  source  = "libre-devops/rg/azurerm"
  version = "~> 5.0"

  resource_groups = [
    { name = var.resource_group_name, location = var.location, tags = local.tags },
  ]
}

module "gallery" {
  source  = "libre-devops/compute-gallery/azurerm"
  version = "~> 5.0"

  name              = var.gallery_name
  location          = var.location
  resource_group_id = module.rg.ids[var.resource_group_name]
  description       = "Images built by packer-images, run ${var.run_id}."
  tags              = local.tags

  # Private by default: this tenant only, shared through Azure RBAC.
  sharing = { permission = var.gallery_sharing }
}

# Generation 2, x64, generalised, accelerated networking and trusted launch supported are the
# module's defaults, which is what the Azure builds make.
module "images" {
  source  = "libre-devops/compute-gallery-image/azurerm"
  version = "~> 5.1"

  gallery_id = module.gallery.id
  location   = var.location
  tags       = local.tags

  images = {
    for name, image in var.images : name => {
      os_type     = image.os_type
      description = image.description
      identifier  = image.identifier
      # Azure captures a trusted launch build VM only into a TrustedLaunch definition.
      trusted_launch_enabled   = var.security_type == "TrustedLaunch" ? true : null
      trusted_launch_supported = var.security_type == "TrustedLaunchSupported" ? true : null
    }
  }
}
