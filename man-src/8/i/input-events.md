---
title: "input-events(8)"
name: "input-events"
section: "8"
letter: "i"
url: "/docs/linux/man/8-input-events/"
description: "input-events – print input events"
---

<p>input-events – print input events</p>
 <h2>SYNOPSIS</h2>
<pre><code>input-events [-t sec] [-g] devnr</code></pre><h2>DESCRIPTION</h2>
<p><b>input-events</b> listens for events on kernel input device <i>devnr</i> and prints them.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>devnr</i></dt> 
<dd>The index of the input device to use (0 for /dev/input/event0 and so on).  </dd> 
<dt><b>-g</b></dt> 
<dd>Grab device using EVIOCGRAB, i.e., get exclusive access to the device.  </dd> 
<dt><b>-t</b> <i>sec</i></dt> 
<dd>Set the timeout. The program will quit after <i>sec</i> seconds without activity.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>lsinput(8)</p>
 <h2>AUTHOR</h2>
<p>Gerd Hoffmann &lt;kraxel@redhat.com&gt;</p>
