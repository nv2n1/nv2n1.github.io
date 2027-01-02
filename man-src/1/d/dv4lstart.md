---
title: "dv4lstart(1)"
name: "dv4lstart"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dv4lstart/"
description: "dv4lstart – redirect V4L API to access a camcorder from a V4L program"
---

<p>dv4lstart – redirect V4L API to access a camcorder from a V4L program</p>
 <h2>SYNOPSIS</h2>
<pre><code>dvlstart [options] command [argument ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dv4lstart</b> enables <i>command</i> to access a dv1394 (Firewire) camcorder by using the video4linux (V4L) API. <b>dv4lstart</b> uses the LD_PRELOAD facility to intercept calls to the V4L API and make the camcorder's videostream available.</p>
<p>Check that LD_PRELOAD works in your environment by starting</p>
<p>  $ dv4lstart ls -l /dev/video0</p>
<p>The resulting output should look like</p>
<p>crw-rw---- 0 root video 81, 0 Jan 1 1970 /dev/video0</p>
<p>Check your 1394 driver config by starting</p>
<p>  $ gst-launch-0.10 dv1394src \! dvdemux \! dvdec \! xvimagesink</p>
<p>from your shell. After turning on your camera, a video window should appear. If this works, dv4lstart should work as well.</p>
<p>Inside <i>command,</i> use /dev/video0. Any existing, real V4L device named /dev/video0 can not be accessed from an application started with <b>dv4lstart</b> (applications started normally can access the real /dev/video0)</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c, --color-correction</b></dt> 
<dd>Set this option if red objects look blue.</dd> 
<dt><b>-n, --new-dev</b></dt> 
<dd>Tell dv4lstart to simulate a new video device rather than overriding /dev/video0. Set this option if your application needs to access other video devices.</dd> 
<dt><b>-r, --rgb-only</b></dt> 
<dd>Set this option to prevent V4L applications from choosing YUV palettes. Try this option if you get low frame rates.</dd> 
<dt><b>-v, --verbose</b><i> level</i></dt> 
<dd>Set the amount of debugging messages. A level of 0 means no output at all, 1 is the default, 3 enables all messages.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>displays a help message  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The command</p>
<p>  $ dv4lstart v4l-info</p>
<p>outputs some information about the simulated V4L device.</p>
<p>  $ dv4lstart -c gqcam -v /dev/video0</p>
<p>starts the <i>gqcam</i> webcam viewer, swapping red and blue colors.</p>
 <h2>LIMITATIONS</h2>
<p>Programs using exotic ways to access the V4L API will not work.</p>
<p>Some environments don't allow the use of LD_PRELOAD for security reasons. <b>dv4lstart</b> will not work there.</p>
<p>If <b>dv4lstart</b> does not work, try <i>dv4l</i> instead.</p>
 <h2>SEE ALSO</h2>
<p>dv4l(1)</p>
