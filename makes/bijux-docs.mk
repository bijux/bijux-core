# Shared Bijux docs shell synchronization and contract enforcement.

# Prefer repository-managed Python interpreters so docs contract checks run in
# the same environment where docs dependencies were installed.
PYTHON_BIN ?= $(or $(VENV_PYTHON),$(DOCS_PYTHON_BIN),$(shell command -v python3 2>/dev/null))
BIJUX_UI_REF ?= $(strip $(shell cat .github/standards/bijux-ui.sha))
BIJUX_UI_ROOT ?= $(abspath artifacts/accepted-ui/$(BIJUX_UI_REF))
export BIJUX_UI_ROOT BIJUX_UI_REF
BIJUX_UI_SOURCE_SCRIPT ?= .bijux/shared/bijux-checks/scripts/materialize-ui-source.sh
BIJUX_DOCS_SYNC_SCRIPT ?= $(BIJUX_UI_ROOT)/v1/tooling/sync_docs.sh
BIJUX_DOCS_SOT_GUARD ?= .bijux/shared/bijux-checks/scripts/verify-documentation-components.sh
BIJUX_DOCS_CONTRACT_GUARD ?= $(BIJUX_UI_ROOT)/v1/shared/bijux-docs/tooling/quality/validate_bijux_docs_contract.py

.PHONY: bijux-ui-source bijux-docs-sync bijux-docs-check shell-sync shell-check

bijux-ui-source: ## Materialize the pinned UI documentation source
	@bash "$(BIJUX_UI_SOURCE_SCRIPT)"

bijux-docs-sync: bijux-ui-source ## Synchronize shared Bijux docs shell into docs assets
	@bash "$(BIJUX_DOCS_SYNC_SCRIPT)"

bijux-docs-check: bijux-ui-source ## Validate Bijux docs shell contract and drift checks
	@"$(PYTHON_BIN)" "$(BIJUX_DOCS_CONTRACT_GUARD)" .
	@bash "$(BIJUX_DOCS_SOT_GUARD)"

# Backward-compatible aliases.
shell-sync: bijux-docs-sync ## Alias for bijux-docs-sync
shell-check: bijux-docs-check ## Alias for bijux-docs-check
