---
title: "ao-test-pressure(1)"
name: "ao-test-pressure"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ao-test-pressure/"
description: "ao-test-baro – test AltOS motor testing pressure sensor"
---

<p>ao-test-baro – test AltOS motor testing pressure sensor</p> <h2>SYNOPSIS</h2>
<pre><code>ao-test-pressure [-T tty-device] [--tty tty-device] [-D altos-device] [--device altos-device] pressure-name...</code></pre><h2>DESCRIPTION</h2>
<p><i>ao-test-pressure</i> makes sure the pressure sensor input is near mid-band when driven by a 2:1 resistive divider across the sensor power rail.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-T tty-device | --tty tty-device</dt> 
<dd>This selects which tty device the debugger uses to communicate with the target device.</dd> 
<dt>-D AltOS-device | --device AltOS-device</dt> 
<dd>Search for a connected device. This requires an argument of one of the following forms:</dd>
<dd>TeleMega:2 <br/> TeleMega <br/> 2</dd> 
 
<dd>Leaving out the product name will cause the tool to select a suitable product, leaving out the serial number will cause the tool to match one of the available devices.</dd></dl> <h2>USAGE</h2>
<p><i>ao-test-pressure</i> opens the target device and queries the current pressure sensor input data</p> <h2>AUTHOR</h2>
<p>Bdale Garbee</p>
