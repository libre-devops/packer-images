# Signs in as `az login` locally, and with the workflow's OIDC token in CI. The subscription is
# ARM_SUBSCRIPTION_ID.
provider "azurerm" {
  features {}

  # azurerm 5 registers no resource providers by default.
  resource_providers_to_register = ["Microsoft.Compute", "Microsoft.Network"]
}
