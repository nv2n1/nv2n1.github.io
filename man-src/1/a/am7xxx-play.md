---
title: "am7xxx-play(1)"
name: "am7xxx-play"
section: "1"
letter: "a"
url: "/docs/linux/man/1-am7xxx-play/"
description: "am7xxx-play – play stuff on an am7xxx device (e.g. Acer C110, PicoPix 1020)"
---

<p>am7xxx-play – play stuff on an am7xxx device (e.g. Acer C110, PicoPix 1020)</p> <h2>SYNOPSIS</h2>
<pre><code>am7xxx-play [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>am7xxx-play(1) uses libavdevice, libavformat, libavcodec and libswscale to decode the input, encode it to jpeg and display it with libam7xxx.</p> <h2>OPTIONS</h2>
<p><b>-d</b> <i>&lt;index&gt;</i></p>
<p>the device index (default is 0)</p>
<p><b>-f</b> <i>&lt;input format&gt;</i></p>
<p>the input device format</p>
<p><b>-i</b> <i>&lt;input path&gt;</i></p>
<p>the input path</p>
<p><b>-o</b> <i>&lt;options&gt;</i></p>
<p>a comma separated list of input format options</p><p>EXAMPLE:</p>
 <pre>-o draw_mouse=1,framerate=100,video_size=800x480</pre> <p><b>-s</b> <i>&lt;scaling method&gt;</i></p>
<p>the rescaling method (see swscale.h)</p>
<p><b>-u</b></p>
<p>upscale the image if smaller than the display dimensions</p>
<p><b>-F</b> <i>&lt;format&gt;</i></p>
<p>the image format to use (default is JPEG)</p><p><b>SUPPORTED FORMATS:</b></p>

<p>•1 - JPEG</p>

<p>•2 - NV12</p> <p><b>-q</b> <i>&lt;quality&gt;</i></p>
<p>quality of jpeg sent to the device, between 1 and 100</p>
<p><b>-l</b> <i>&lt;log level&gt;</i></p>
<p>the verbosity level of libam7xxx output (0-5)</p>
<p><b>-p</b> <i>&lt;power mode&gt;</i></p>
<p>the power mode of device, between 0 (off) and 4 (turbo)</p><p>WARNING: Level 2 and greater require the master AND the slave connector to be plugged in.</p> <p><b>-z</b> <i>&lt;zoom mode&gt;</i></p>
<p>the display zoom mode, between 0 (original) and 4 (tele)</p>
<p><b>-h</b></p>
<p>show the help message</p> <h2>EXAMPLES OF USE</h2> <pre>am7xxx-play -f x11grab -i :0.0 -o video_size=800x480
am7xxx-play -f fbdev -i /dev/fb0
am7xxx-play -f video4linux2 -i /dev/video0 -o video_size=320x240,frame_rate=100 -u -q 90
am7xxx-play -i http://download.blender.org/peach/bigbuckbunny_movies/BigBuckBunny_640x360.m4v</pre> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success</p>
<p><b>!0</b></p>
<p>Failure (libam7xxx error; libav error)</p> <h2>AUTHORS</h2>
<p>Antonio Ospite and Reto Schneider</p> <h2>RESOURCES</h2>
<p>Main web site: http://git.ao2.it/libam7xxx.git</p> <h2>COPYING</h2>
<p>Copyright (C) 2012-2014 Antonio Ospite &lt;ao2@ao2.it&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
