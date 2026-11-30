output "public_ip_address" {
  description = "The test VM's public address, which the test connects to."
  value       = module.public_ip.public_ip_addresses[var.public_ip_name]
}

output "vm_name" {
  description = "The test VM's name."
  value       = var.vm_name
}
