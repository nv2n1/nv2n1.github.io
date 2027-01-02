---
title: "lsinput(8)"
name: "lsinput"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lsinput/"
description: "lsinput – list input devices"
---

<p>lsinput – list input devices</p>
 <h2>SYNOPSIS</h2>
<pre><code>lsinput lsinput [-v] [-s devnr]</code></pre><h2>DESCRIPTION</h2>
<p><b>lsinput</b> displays a list of all input devices of the kernel, along with some information about each device.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Be verbose, print more details on the input devices. Default is to use a compact format with one line per device.  </dd> 
<dt><b>-s</b> <i>devnr</i></dt> 
<dd>Specify the device to print. Default is to print all devices.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>input-events(8)</p>
 <h2>AUTHOR</h2>
<p>Gerd Hoffmann &lt;kraxel@redhat.com&gt;</p>
