locals {
  subnet_name = "snet-${var.network_name}"
}

module "network" {
  source  = "libre-devops/network/azurerm"
  version = "~> 5.0"

  resource_group_id = var.resource_group_id
  location          = var.location
  tags              = var.tags

  vnet_name     = var.network_name
  address_space = ["10.90.0.0/24"]
  subnets = {
    (local.subnet_name) = { address_prefixes = ["10.90.0.0/26"] }
  }
}

# SSH from the build host only. The module's default rules restrict outbound traffic to Azure service
# tags, which is stricter than a deployment usually is and would fail the image's own checks (git
# reaching GitHub, for one), so Azure's ordinary rules apply instead: everything else inbound is
# denied, and outbound is open.
module "nsg" {
  source  = "libre-devops/nsg/azurerm"
  version = "~> 5.0"

  resource_group_id = var.resource_group_id
  location          = var.location
  tags              = var.tags

  name                = var.nsg_name
  apply_default_rules = false
  security_rules = {
    "AllowSshFromBuildHost" = {
      priority                   = 100
      direction                  = "Inbound"
      access                     = "Allow"
      protocol                   = "Tcp"
      source_port_range          = "*"
      destination_port_range     = "22"
      source_address_prefix      = "${var.allowed_address}/32"
      destination_address_prefix = "*"
      description                = "The smoke test, from the build host only."
    }
  }
  subnet_associations = { (local.subnet_name) = module.network.subnet_ids[local.subnet_name] }
}

module "public_ip" {
  source  = "libre-devops/public-ip/azurerm"
  version = "~> 5.0"

  resource_group_id = var.resource_group_id
  location          = var.location
  tags              = var.tags

  public_ips = {
    (var.public_ip_name) = {}
  }
}

# The account is the one the test connects as, with the key made for this test and a password for
# sudo, as the qemu test's cloud-init seed makes it.
module "vm" {
  source  = "libre-devops/linux-vm/azurerm"
  version = "~> 5.0"

  resource_group_id = var.resource_group_id
  location          = var.location
  tags              = var.tags

  linux_virtual_machines = {
    (var.vm_name) = {
      size                            = var.vm_size
      source_image_id                 = var.source_image_id
      subnet_id                       = module.network.subnet_ids[local.subnet_name]
      public_ip_address_id            = module.public_ip.public_ip_ids[var.public_ip_name]
      admin_username                  = "tester"
      admin_password                  = var.admin_password
      disable_password_authentication = false
      admin_ssh_keys                  = [{ public_key = var.ssh_public_key }]
    }
  }
}
