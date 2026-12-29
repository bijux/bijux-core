# Shared Bijux standard source-of-truth checks and updates.

BIJUX_STD_CHECK_SCRIPT ?= .bijux/shared/bijux-checks/check-bijux-std.sh
BIJUX_STD_UPDATE_SCRIPT ?= .bijux/shared/bijux-checks/update-bijux-std.sh
BIJUX_STD_PIN_FILE ?= .github/standards/bijux-std.sha
BIJUX_STD_REF ?= $(strip $(shell cat "$(BIJUX_STD_PIN_FILE)"))
BIJUX_STD_GIT_URL ?= https://github.com/bijux/bijux-std.git
BIJUX_STD_CHECK_CAPABILITIES ?= $(if $(filter undefined,$(origin BIJUX_STD_CAPABILITIES)),python rust,$(BIJUX_STD_CAPABILITIES))
BIJUX_STD_UPDATE_CHANNEL ?= branch
BIJUX_STD_TAG_PATTERN ?= v*
BIJUX_STD_PYCACHE_DIR ?= artifacts/bijux-std/pycache

.PHONY: bijux-std-checks bijux-std-update bijux-std

bijux-std-checks: ## Verify shared directories match bijux-std (set BIJUX_STD_REF for pinning)
	@mkdir -p "$(BIJUX_STD_PYCACHE_DIR)"
	@PYTHONPYCACHEPREFIX="$(abspath $(BIJUX_STD_PYCACHE_DIR))" \
		BIJUX_STD_CAPABILITIES="$(BIJUX_STD_CHECK_CAPABILITIES)" \
		BIJUX_STD_REF="$(BIJUX_STD_REF)" \
		BIJUX_STD_GIT_URL="$(BIJUX_STD_GIT_URL)" \
		BIJUX_STD_STRICT_REMOTE=1 \
		BIJUX_STD_REQUIRE_REMOTE_MATCH=1 \
		bash "$(BIJUX_STD_CHECK_SCRIPT)"

bijux-std-update: ## Update shared directories from bijux-std (set BIJUX_STD_UPDATE_CHANNEL=branch|tag)
	@mkdir -p "$(BIJUX_STD_PYCACHE_DIR)"
	@PYTHONPYCACHEPREFIX="$(abspath $(BIJUX_STD_PYCACHE_DIR))" \
		$(if $(filter undefined,$(origin BIJUX_STD_CAPABILITIES)),,BIJUX_STD_CAPABILITIES="$(BIJUX_STD_CAPABILITIES)") \
		BIJUX_STD_REF="$(BIJUX_STD_REF)" \
		BIJUX_STD_GIT_URL="$(BIJUX_STD_GIT_URL)" \
		BIJUX_STD_UPDATE_CHANNEL="$(BIJUX_STD_UPDATE_CHANNEL)" \
		BIJUX_STD_TAG_PATTERN="$(BIJUX_STD_TAG_PATTERN)" \
		bash "$(BIJUX_STD_UPDATE_SCRIPT)"

bijux-std: bijux-std-checks ## Backward-compatible alias
