# The smoke test stage of an Azure run: a VM from an image's new version in the run's gallery, with
# a network, an NSG that lets in SSH from the build host only, and a public IP, so the test can run
# the checks and the CIS audit against it (docs/azure.md). One Terraform workspace per image; state
# is local to the run, which destroys everything at its end.
terraform {
  required_version = ">= 1.11.0, < 2.0.0"

  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = ">= 5.0.0, < 6.0.0"
    }
  }
}
