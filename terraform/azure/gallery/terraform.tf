# The gallery stage of an Azure run: a resource group, an Azure Compute Gallery and an image
# definition for each image, which Packer then publishes versions into. State is local to the run,
# since `just azure-destroy` removes everything the run made (see docs/azure.md).
terraform {
  required_version = ">= 1.11.0, < 2.0.0"

  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = ">= 5.0.0, < 6.0.0"
    }
  }
}
