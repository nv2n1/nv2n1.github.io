---
title: "labgrid-suggest(1)"
name: "labgrid-suggest"
section: "1"
letter: "l"
url: "/docs/linux/man/1-labgrid-suggest/"
description: "labgrid-suggest – generator for YAML config files"
---

<p>labgrid-suggest – generator for YAML config files</p> <h2>LABGRID-SUGGEST GENERATOR FOR YAML CONFIG FILES</h2> <h3>SYNOPSIS</h3>
<p><b>labgrid-suggest</b> <b>--help</b></p>
<p><b>labgrid-suggest</b> <b>--debug</b></p> <h3>DESCRIPTION</h3>
<p>Labgrid is a scalable infrastructure and test architecture for embedded (linux) systems.</p>
<p>This is the man page for a helper tool which will output the proper YAML formatted snippets for udev scanned devices. The snippets can be added under the resource key in an environment configuration.</p> <h3>OPTIONS</h3> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>display command line help</dd> 
<dt><b>-d<b>,</b><b> --debug</b></b></dt> 
<dd>enable debug mode</dd>
</dl><h3>EXAMPLES</h3>
<p>For a device that has an <b>ID_SERIAL_SHORT</b> key with a unique ID embedded in the USB-serial converter, <b>labgrid-suggest</b> shows two alternatives:</p> 
<pre>=== added device ===
USBSerialPort for /devices/pci0000:00/0000:00:01.3/0000:02:00.0/usb1/1-3/1-3.1/1-3.1:1.0/ttyUSB0/tty/ttyUSB0
=== device properties ===
device node: /dev/ttyUSB0
udev tags: , systemd
vendor: Silicon_Labs
vendor (DB): Advanced Micro Devices, Inc. [AMD]
model: CP2102_USB_to_UART_Bridge_Controller
revision: 0100
=== suggested matches ===
USBSerialPort:
  match:
    ID_PATH: pci-0000:02:00.0-usb-0:3.1:1.0
---
USBSerialPort:
  match:
    ID_SERIAL_SHORT: P-00-03564
---
</pre>
<h3>SEE ALSO</h3>
<p><b>labgrid-device-config</b>(5)</p> <h2>AUTHOR</h2>
<p>Jan Luebbe, Rouven Czerwinski</p> <h2>COPYRIGHT</h2>
<p>2016-2025 Pengutronix, Jan Luebbe and Rouven Czerwinski</p>
