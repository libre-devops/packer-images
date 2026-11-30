output "gallery_id" {
  description = "The gallery's id; images.py takes the subscription from it."
  value       = module.gallery.id
}

output "gallery_name" {
  description = "The gallery Packer publishes into."
  value       = module.gallery.name
}

output "image_definitions" {
  description = "Map of image name to its image definition's name in the gallery."
  value       = module.images.names
}

output "image_version" {
  description = "The version every build in this run publishes. Each run makes its own gallery, so it is always the first."
  value       = "1.0.0"
}

output "location" {
  description = "The run's Azure region."
  value       = var.location
}

output "resource_group_name" {
  description = "The run's resource group, which holds the gallery."
  value       = module.gallery.resource_group_name
}
