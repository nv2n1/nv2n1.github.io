---
title: "ao-usbload(1)"
name: "ao-usbload"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ao-usbload/"
description: "ao-usbload – flash a program to an ARM-based AltOS device"
---

<p>ao-usbload – flash a program to an ARM-based AltOS device</p> <h2>SYNOPSIS</h2>
<pre><code>ao-usbload [-T tty-device] [--tty tty-device] [-D altos-device] [--device altos-device] [--cal radio-calibration] [--serial serial-number] [--raw] [--verbose=verbose] [--wait\ file.elf or file.ihx</code></pre><h2>DESCRIPTION</h2>
<p><i>ao-usbload</i> loads the specified .elf or .ihx file into the target device flash memory via the AltOS boot loader, using either existing serial number and radio calibration values or taking either of those from the command line.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-T tty-device | --tty tty-device</dt> 
<dd>This selects which tty device the debugger uses to communicate with the target device. The special name 'BITBANG' directs ao-dbg to use the cp2103 connection, otherwise this should be a usb serial port connected to a suitable cc1111 debug node.</dd> 
<dt>-D AltOS-device | --device AltOS-device</dt> 
<dd>Search for a connected device. This requires an argument of one of the following forms:</dd>
<dd>TeleMega:2 <br/> TeleMega <br/> 2</dd> 
 
<dd>Leaving out the product name will cause the tool to select a suitable product, leaving out the serial number will cause the tool to match one of the available devices.</dd></dl>
<dl> 
<dt>-s serial-number | --serial serial-number</dt> 
<dd>This programs the device serial number into the image. If no serial number is specified, then the existing serial number, if any, will be read from the device.</dd> 
<dt>-c radio-calibration | --cal radio-calibration This programs the</dt> 
<dd>radio calibration value into the image for hardware which doesn't have any eeprom storage for this value. If no calibration value is specified, an existing calibration value will be used. The value here can be computed given the current radio calibration value, the measured frequency and the desired frequency:</dd>
<dd>	cal' = cal * (desired/measured)</dd> 
 
<dd>The default calibration value is 7119667.</dd></dl> <h2>USAGE</h2>
<p><i>ao-usbload</i> reads the specified .elf file into memory, edits the image to customize it using the specified serial number and radio calibration values. It then connects to the debug dongle and writes the program to the target device flash memory.</p> <h2>AUTHOR</h2>
<p>Keith Packard</p>
