---
title: "dv4l(1)"
name: "dv4l"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dv4l/"
description: "dv4l – make a dv1394 camcorder available for video4linux programs"
---

<p>dv4l – make a dv1394 camcorder available for video4linux programs</p>
 <h2>SYNOPSIS</h2>
<p>dv4l [options]</p><p>options (shortest form): [-cdrsvh]</p><h2>DESCRIPTION</h2>
<p><b>dv4l</b> enables programs using the video4linux API to access a dv1394 (Firewire) camcorder. It pushes the video stream to an input device provided by the <b>vloopback</b> kernel module.</p>
<p>Before starting <b>dv4l</b> , make sure that the <b>vloopback</b> module is present in the kernel.</p>
<p>See http://www.lavrsen.dk/twiki/bin/view/Motion/VideoFourLinuxLoopbackDevice (without the dash) for information about this kernel module.</p>
<p>Check your 1394 driver config by starting</p>
<p>  $ gst-launch-0.10 dv1394src \! dvdemux \! dvdec \! xvimagesink</p>
<p>from your shell. After turning on your camera, a video window should appear. If this works, dv4l should work as well.</p>
<p>Make sure that your camera is on before starting a video4linux program.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c, --color-correction</b></dt> 
<dd>Set this option if red objects look blue.</dd> 
<dt><b>-d, --device</b><i> device-name</i></dt> 
<dd>Use device-name as vloopback input device. If this option is omitted, <b>dv4l</b> will automatically look for an appropriate device.</dd> 
<dt><b>-r, --rgb-only</b></dt> 
<dd>Set this option to prevent V4L applications from choosing YUV palettes. Try this option if you get low frame rates.</dd> 
<dt><b>-s, --size</b><i> WxH</i></dt> 
<dd>Set capture size and use slower copy mode, only required for some V4L applications. When using this option, V4L applications can't change the capture size.</dd> 
<dt><b>-v, --verbose</b><i> level</i></dt> 
<dd>Set the amount of debugging messages. A level of 0 means no output at all, 1 is the default, 3 enables all messages.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>displays a help message  </dd>
</dl> <h2>EXAMPLES</h2>
<p>In most cases, <b>dv4l</b> can be started without any options. Kopete, however needs the --size option, with a resolution of 320x240:</p>
<p>  dv4l -s 320x240</p>
<p>Like kopete, gqcam needs the --size option, but supports arbitrary resolutions:</p>
<p>  dv4l -s 635x360</p>
<p><b>dv4l</b> will do the scaling.</p>
 <h2>LIMITATIONS</h2>
<p><b>dv4l</b> does not support adjustment of color, brightness and similar parameters.</p>
<p>It supports only RGB24 and YUV420P palettes. Some V4L programs may not work as they require different palettes.</p>
<p>It supports only a single dv1394 camera.</p>
<p>Skype v2.0beta seems to have problems with vloopback and does NOT work with dv4l. Try <i>dv4lstart</i> instead.</p>
 <h2>SEE ALSO</h2>
<p>dv4lstart(1)</p>
