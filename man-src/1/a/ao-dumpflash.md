---
title: "ao-dumpflash(1)"
name: "ao-dumpflash"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ao-dumpflash/"
description: "ao-dumpflash – Fetch flash memory contents from AltOS device"
---

<p>ao-dumpflash – Fetch flash memory contents from AltOS device</p> <h2>SYNOPSIS</h2>
<pre><code>ao-dumpflash [--tty tty-device] [--device altos-device] [--output output-file] [--remote] [--frequency frequency] [--call callsign]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-T tty-device | --tty tty-device</dt> 
<dd>This selects which tty device ao-dumpflash uses to communicate with the target device.</dd> 
<dt>-D AltOS-device | --device AltOS-device</dt> 
<dd>Search for a connected device. This requires an argument of one of the following forms:</dd>
<dd>TeleMetrum:2 <br/> TeleMetrum <br/> 2</dd> 
 
<dd>Leaving out the product name will cause the tool to select a suitable product, leaving out the serial number will cause the tool to match one of the available devices.</dd></dl>
<dl> 
<dt>-o output-file | --output output-file</dt> 
<dd>Write flash contents to the specified file rather than stdout.</dd> 
<dt>-R | --remote</dt> 
<dd>This uses the command radio link to download the flash from TeleMetrum through a TeleDongle.</dd> 
<dt>-F frequency | --frequency frequency</dt> 
<dd>Specifies the radio frequency to use for remote communications in kHz. Default is 434550.</dd> 
<dt>-C callsign | --call callsign</dt> 
<dd>Specifies the callsign to use for remote communications. Default is N0CALL.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>ao-dumpflash</i> downloads the entire flash memory contents from a connected AltOS device and writes it to either stdout or the specified output file.</p> <h2>USAGE</h2>
<p><i>ao-dumpflash</i> connects to the specified target device and dumps the flash.</p> <h2>AUTHOR</h2>
<p>Keith Packard</p>
