---
title: "ao-cal-freq(1)"
name: "ao-cal-freq"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ao-cal-freq/"
description: "ao-cal-freq – Calibrate AltOS flight computer frequency"
---

<p>ao-cal-freq – Calibrate AltOS flight computer frequency</p> <h2>SYNOPSIS</h2>
<pre><code>ao-cal-freq [-T tty-device] [--tty tty-device] [-D altos-device] [--device altos-device] [-v] [--verbose] [-n] [--nosave] [-o cal-value-output-file] [--output cal-value-output-file]</code></pre><h2>DESCRIPTION</h2>
<p><i>ao-cal-freq</i> drives the frequency calibration process and saves the result.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-T tty-device | --tty tty-device</dt> 
<dd>This selects which tty device the debugger uses to communicate with the target device. The special name 'BITBANG' directs ao-dbg to use the cp2103 connection, otherwise this should be a usb serial port connected to a suitable cc1111 debug node.</dd> 
<dt>-D AltOS-device | --device AltOS-device</dt> 
<dd>Search for a connected device. This requires an argument of one of the following forms:</dd>
<dd>TeleMega:2 <br/> TeleMega <br/> 2</dd> 
 
<dd>Leaving out the product name will cause the tool to select a suitable product, leaving out the serial number will cause the tool to match one of the available devices.</dd></dl>
<dl> 
<dt>-o cal-value-output-file | --output cal-value-output-file</dt> 
<dd>Writes the resulting calibration value to the specified file.</dd> 
<dt>-n | --nosave</dt> 
<dd>Inhibits saving the calibration value on the device. Necessary for devices which don't have on-board configuration storage.</dd> 
<dt>-v | --verbose</dt> 
<dd>Makes <i>ao-cal-freq</i> chatty about communication with the target device.</dd>
</dl> <h2>USAGE</h2>
<p><i>ao-cal-freq</i> opens the target device, interactively calibrates the frequency, then shows the resulting calibration values and (optionally) saves them to configuration memory and/or a file.</p> <h2>AUTHOR</h2>
<p>Keith Packard</p>
