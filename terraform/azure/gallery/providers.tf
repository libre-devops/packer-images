# Signs in as `az login` locally, and with the workflow's OIDC token in CI (ARM_USE_OIDC and the
# ARM_* ids come from the environment). The subscription is ARM_SUBSCRIPTION_ID.
provider "azurerm" {
  features {
    resource_group {
      # The run's resource group holds only what the run made, and Packer's image versions are not
      # in this state, so deleting the group must not stop at them.
      prevent_deletion_if_contains_resources = false
    }
  }

  # azurerm 5 registers no resource providers by default.
  resource_providers_to_register = ["Microsoft.Compute"]
}
