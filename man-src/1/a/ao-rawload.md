---
title: "ao-rawload(1)"
name: "ao-rawload"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ao-rawload/"
description: "ao-rawload – flash a program to a AltOS device"
---

<p>ao-rawload – flash a program to a AltOS device</p> <h2>SYNOPSIS</h2>
<pre><code>ao-rawload [-T tty-device] [--tty tty-device] [-D altos-device] [--device altos-device] file.ihx</code></pre><h2>DESCRIPTION</h2>
<p><i>ao-rawload</i> loads the specified .ihx file, without modification, into the target device flash or ram (depending on the base address of the .ihx file).</p> <h2>OPTIONS</h2>
<dl> 
<dt>-T tty-device | --tty tty-device</dt> 
<dd>This selects which tty device the debugger uses to communicate with the target device. The special name 'BITBANG' directs ao-dbg to use the cp2103 connection, otherwise this should be a usb serial port connected to a suitable cc1111 debug node.</dd> 
<dt>-D AltOS-device | --device AltOS-device</dt> 
<dd>Search for a connected device. This requires an argument of one of the following forms:</dd>
<dd>TeleMetrum:2 <br/> TeleMetrum <br/> 2</dd> 
 
<dd>Leaving out the product name will cause the tool to select a suitable product, leaving out the serial number will cause the tool to match one of the available devices.</dd></dl>
<dl> 
<dt>-r | --run</dt> 
<dd>After the file has been loaded, set the PC to the base address of the image and resume execution there. the .ihx file.</dd>
</dl> <h2>USAGE</h2>
<p><i>ao-rawload</i> reads the specified .ihx file into memory. It then connects to the specified target device and writes the program to the target device memory and, optionally, starts the program executing.</p> <h2>AUTHOR</h2>
<p>Keith Packard</p>
