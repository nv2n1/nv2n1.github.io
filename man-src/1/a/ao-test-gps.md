---
title: "ao-test-gps(1)"
name: "ao-test-gps"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ao-test-gps/"
description: "ao-test-baro – test AltOS tracker GPS receiver"
---

<p>ao-test-baro – test AltOS tracker GPS receiver</p> <h2>SYNOPSIS</h2>
<pre><code>ao-test-gps [-T tty-device] [--tty tty-device] [-D altos-device] [--device altos-device] gps-name...</code></pre><h2>DESCRIPTION</h2>
<p><i>ao-test-gps</i> Waits for the GPS receiver to report lock.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-T tty-device | --tty tty-device</dt> 
<dd>This selects which tty device the debugger uses to communicate with the target device.</dd> 
<dt>-D AltOS-device | --device AltOS-device</dt> 
<dd>Search for a connected device. This requires an argument of one of the following forms:</dd>
<dd>TeleMega:2 <br/> TeleMega <br/> 2</dd> 
 
<dd>Leaving out the product name will cause the tool to select a suitable product, leaving out the serial number will cause the tool to match one of the available devices.</dd></dl> <h2>USAGE</h2>
<p><i>ao-test-gps</i> opens the target device and waits for it to report GPS lock.</p> <h2>AUTHOR</h2>
<p>Keith Packard</p>
