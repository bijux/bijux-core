# Documentation targets are implemented by the accepted bijux-ui source.
ifeq ($(strip $(BIJUX_UI_ROOT)),)
  $(error Documentation targets moved to bijux-ui; set BIJUX_UI_ROOT to the accepted UI checkout)
endif
include $(BIJUX_UI_ROOT)/v1/makes/python/root/docs.mk
