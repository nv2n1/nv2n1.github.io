---
title: "ao-dump-up(1)"
name: "ao-dump-up"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ao-dump-up/"
description: "ao-dump-up – Dump flight log from MicroPeak flight computer"
---

<p>ao-dump-up – Dump flight log from MicroPeak flight computer</p> <h2>SYNOPSIS</h2>
<pre><code>ao-dump-up [-T tty-device] [--tty tty-device] [-D altos-device] [--device altos-device] [--wait]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-T tty-device | --tty tty-device</dt> 
<dd>This selects which tty device ao-dump-up uses to communicate with the target device.</dd> 
<dt>-D AltOS-device | --device AltOS-device</dt> 
<dd>Search for a connected device. This forces the program to look for a specific USB device name.</dd> 
<dt>--wait</dt> 
<dd>Wait for a device to appear instead of exiting when no device is found.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>ao-dump-up</i> downloads a MicroPeak flight log from a connected MicroPeak USB adapter.</p> <h2>USAGE</h2>
<p><i>ao-dump-up</i> connects to the specified target device and dumps the stored flight log.</p> <h2>AUTHOR</h2>
<p>Keith Packard</p>
