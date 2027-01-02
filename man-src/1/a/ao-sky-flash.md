---
title: "ao-sky-flash(1)"
name: "ao-sky-flash"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ao-sky-flash/"
description: "ao-sky-flash – flash GPS firmware program to a SkyTraq GPS chip"
---

<p>ao-sky-flash – flash GPS firmware program to a SkyTraq GPS chip</p> <h2>SYNOPSIS</h2>
<pre><code>ao-sky-flash [-T tty-device] [--tty tty-device] [-D altos-device] [--device altos-device] [--loader boot-loader] [--firmware gps-firmware] [--query] [--quiet] [--raw]</code></pre><h2>DESCRIPTION</h2>
<p><i>ao-sky-flash</i> loads the specified GPS firmware file into the target GPS chip flash memory using the specified boot loader.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-T tty-device | --tty tty-device</dt> 
<dd>This selects which tty device the debugger uses to communicate with the target device.</dd> 
<dt>-D AltOS-device | --device AltOS-device</dt> 
<dd>Search for a connected device. This requires an argument of one of the following forms:</dd>
<dd>TeleMetrum:2 <br/> TeleMetrum <br/> 2</dd> 
 
<dd>Leaving out the product name will cause the tool to select a suitable product, leaving out the serial number will cause the tool to match one of the available devices.</dd></dl>
<dl> 
<dt>--loader boot-loader</dt> 
<dd>This specifies the desired boot loader to use for reflashing the device. You should use srec_115200.bin unless you have a good reason not to. This should be in S record format.</dd> 
<dt>--firmware gps-firmware</dt> 
<dd>This specifies the new GPS firmware image to load onto the target GPS chip. No checking is done on this device at all; flash garbage and the GPS chip will probably fail to boot.</dd> 
<dt>--query</dt> 
<dd>Instead of loading new firmware, query the current version of firmware running on the target device.</dd> 
<dt>--quiet</dt> 
<dd>Normally, ao-spy-flash is quite chatty. This shuts it up, except for error messages.</dd> 
<dt>--raw</dt> 
<dd>The expected target for reflashing is an Altus Metrum product with the GPS chip connected to the CPU on that board and not directly to the USB serial port. This option says that the target GPS chip is directly connected, which changes how things are initialized a bit.</dd>
</dl> <h2>USAGE</h2>
<p><i>ao-sky-flash</i> loads the specified bootloader into device RAM and then uses that to load new firmware to flash.</p> <h2>AUTHOR</h2>
<p>Keith Packard</p>
