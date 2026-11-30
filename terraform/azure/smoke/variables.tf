variable "admin_password" {
  description = "The test account's password, for sudo only (SSH stays key-only): the image allows no passwordless sudo. Made for this test by ansible/azure-run/smoke.yml and passed as TF_VAR_admin_password."
  type        = string
  sensitive   = true
}

variable "allowed_address" {
  description = "The build host's public address, the only one the NSG lets in over SSH."
  type        = string
}

variable "location" {
  description = "The run's region."
  type        = string
}

variable "network_name" {
  description = "The test network's name, from scripts/images.py."
  type        = string
}

variable "nsg_name" {
  description = "The test NSG's name, from scripts/images.py."
  type        = string
}

variable "public_ip_name" {
  description = "The test VM's public IP's name, from scripts/images.py."
  type        = string
}

variable "resource_group_id" {
  description = "The run's resource group, where the gallery is."
  type        = string
}

variable "source_image_id" {
  description = "The image version to boot: the image's definition in the run's gallery, at the run's version."
  type        = string
}

variable "ssh_public_key" {
  description = "The public half of the key made for this test only, passed as TF_VAR_ssh_public_key."
  type        = string
}

variable "tags" {
  description = "Tags for everything the test makes (azure.yml tags, the run's id and the image)."
  type        = map(string)
  default     = {}
}

variable "vm_name" {
  description = "The test VM's name, from scripts/images.py."
  type        = string
}

variable "vm_size" {
  description = "The test VM's size (azure.yml smoke_vm_size)."
  type        = string
}
