---
title: "dahdi_hardware(8)"
name: "dahdi_hardware"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dahdi_hardware/"
description: "dahdi_hardware - Shows Dahdi hardware devices."
---

dahdi_hardware - Shows Dahdi hardware devices.

<h2>Synopsis</h2>

dahdi_hardware [-v][-x]

<h2>Options</h2>

<dl><dt>-v
</dt><dd>Verbose ouput - show spans used by each device etc. Currently only implemented for the Xorcom Astribank.
</dd><dt>-x
</dt><dd>Show disconnected Astribank unit, if any.</dd></dl>

<h2>Description</h2>

Show all dahdi hardware devices. Devices are recognized according to lists of PCI and USB IDs in Dahdi::Hardware::PCI.pm and Dahdi::Hardware::USB.pm . For PCI it is possible to detect by sub-vendor and sub-product ID as well. The first output column is the connector: a bus specific field that shows where this device is. The second field shows which driver should handle the device. a ``-'' sign marks that the device is not yet handled by this driver. A ``+'' sign means that the device is handled by the driver. For the Xorcom Astribank (and in the future: for other Dahdi devices) some further information is provided from the driver. Those extra lines always begin with spaces. Example output: Without drivers loaded: <pre> usb:001/002 xpp_usb- e4e4:1152 Astribank-multi FPGA-firmware
 usb:001/003 xpp_usb- e4e4:1152 Astribank-multi FPGA-firmware
 pci:0000:01:0b.0 wctdm- e159:0001 Wildcard TDM400P REV H</pre>With drivers loaded, without -v: 
&nbsp;&nbsp;usb:001/002&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;xpp_usb+&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;e4e4:1152 Astribank-multi FPGA-firmware 
&nbsp;&nbsp;usb:001/003&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;xpp_usb+&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;e4e4:1152 Astribank-multi FPGA-firmware 
&nbsp;&nbsp;pci:0000:01:0b.0&nbsp;&nbsp;&nbsp;wctdm+&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;e159:0001&nbsp;&nbsp;Wildcard&nbsp;TDM400P&nbsp;REV&nbsp;E/F With drivers loaded, with -v: 
&nbsp;&nbsp;usb:001/002&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;xpp_usb+&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;e4e4:1152 Astribank-multi FPGA-firmware 
LABEL=[usb:123]&nbsp;CONNECTOR=usb-0000:00:1d.7-1&nbsp;&nbsp; 
&nbsp;&nbsp;&nbsp;&nbsp;XBUS-00/XPD-00:&nbsp;FXS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Span 2&nbsp; 
&nbsp;&nbsp;&nbsp;&nbsp;XBUS-00/XPD-10:&nbsp;FXS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Span 3&nbsp; 
&nbsp;&nbsp;&nbsp;&nbsp;XBUS-00/XPD-20:&nbsp;FXS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Span 4&nbsp; 
&nbsp;&nbsp;&nbsp;&nbsp;XBUS-00/XPD-30:&nbsp;FXS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Span 5&nbsp; 
&nbsp;&nbsp;usb:001/003&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;xpp_usb+&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;e4e4:1152 Astribank-multi FPGA-firmware 
LABEL=[usb:4567]&nbsp;CONNECTOR=usb-0000:00:1d.7-4&nbsp;&nbsp; 
&nbsp;&nbsp;&nbsp;&nbsp;XBUS-01/XPD-00:&nbsp;FXS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Span 6 XPP-SYNC 
&nbsp;&nbsp;&nbsp;&nbsp;XBUS-01/XPD-10:&nbsp;FXO&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Span 7&nbsp; 
&nbsp;&nbsp;&nbsp;&nbsp;XBUS-01/XPD-20:&nbsp;FXO&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Span 8&nbsp; 
&nbsp;&nbsp;&nbsp;&nbsp;XBUS-01/XPD-30:&nbsp;FXO&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Span 9&nbsp; 
&nbsp;&nbsp;pci:0000:01:0b.0&nbsp;&nbsp;&nbsp;wctdm+&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;e159:0001&nbsp;&nbsp;Wildcard&nbsp;TDM400P&nbsp;REV&nbsp;E/F 
