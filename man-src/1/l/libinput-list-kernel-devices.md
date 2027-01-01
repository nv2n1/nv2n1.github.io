---
title: "libinput-list-kernel-devices(1)"
name: "libinput-list-kernel-devices"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libinput-list-kernel-devices/"
description: "libinput-list-kernel-devices – list all kernel input devices"
---

<p>libinput-list-kernel-devices – list all kernel input devices</p> <h2>SYNOPSIS</h2>
<pre><code>libinput list-kernel-devices [--help]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libinput list-kernel-devices</b> tool iterates through the list of available kernel devices and prints their device node and device name. By default this tool lists evdev event nodes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print help</dd> 
<dt><b>--hid</b></dt> 
<dd>List HID devices instead of evdev device nodes</dd>
</dl> <h2>NOTES</h2>
<p>A device may be available but not recognized by libinput. This may indicate a bug with the udev configuration. See the <b>libinput list-devices</b> tools for the devices recognized by libinput.</p> <h2>LIBINPUT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-libinput/">libinput</a>(1)</b> suite</p>
