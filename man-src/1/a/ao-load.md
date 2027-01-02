---
title: "ao-load(1)"
name: "ao-load"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ao-load/"
description: "ao-load – flash a program to a AltOS device"
---

<p>ao-load – flash a program to a AltOS device</p> <h2>SYNOPSIS</h2>
<pre><code>ao-load [-T tty-device] [--tty tty-device] [-D altos-device] [--device altos-device] [--cal radio-calibration] file.ihx device serial number</code></pre><h2>DESCRIPTION</h2>
<p><i>ao-load</i> loads the specified .ihx file into the target device flash memory, customizing the AltOS image with the specified serial number.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-T tty-device | --tty tty-device</dt> 
<dd>This selects which tty device the debugger uses to communicate with the target device. The special name 'BITBANG' directs ao-dbg to use the cp2103 connection, otherwise this should be a usb serial port connected to a suitable cc1111 debug node.</dd> 
<dt>-D AltOS-device | --device AltOS-device</dt> 
<dd>Search for a connected device. This requires an argument of one of the following forms:</dd>
<dd>TeleMetrum:2 <br/> TeleMetrum <br/> 2</dd> 
 
<dd>Leaving out the product name will cause the tool to select a suitable product, leaving out the serial number will cause the tool to match one of the available devices.</dd></dl>
<dl> 
<dt>-c radio-calibration | --cal radio-calibration</dt> 
<dd>This programs the radio calibration value into the image for hardware which doesn't have any eeprom storage for this value. The value here can be computed given the current radio calibration value, the measured frequency and the desired frequency:</dd>
<dd>	cal' = cal * (desired/measured)</dd> 
 
<dd>The default calibration value is 1186611.</dd></dl> <h2>USAGE</h2>
<p><i>ao-load</i> reads the specified .ihx file into memory, locates the matching .map file and edits the image to customize it using the specified serial number. It then connects to the specified target device and writes the program to the target device flash memory.</p> <h2>AUTHOR</h2>
<p>Keith Packard</p>
