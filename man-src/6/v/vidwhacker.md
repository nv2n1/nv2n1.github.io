---
title: "vidwhacker(6)"
name: "vidwhacker"
section: "6"
letter: "v"
url: "/docs/linux/man/6-vidwhacker/"
description: "vidwhacker – grab images and apply random filters to them"
---

<p>vidwhacker – grab images and apply random filters to them</p> <h2>SYNOPSIS</h2>
<pre><code>vidwhacker [--display host:display.screen] [--root] [--window-id number][--verbose] [--stdin] [--stdout] [--delay seconds] [-directory directory] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Distorts an image using a random series of filters: edge detection, subtracting the image from a rotated version of itself, etc.</p>
<p>Selection of random image files is done by running the <b>xscreensaver-getimage-file</b>(6x) program. Capture of video frames (if requested) is done by running the <b>xscreensaver-getimage-video</b>(6x) program.</p> <h2>OPTIONS</h2>
<p><i>vidwhacker</i> accepts the following options:</p>
<dl> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window. This is the default.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Print diagnostics.</dd> 
<dt><b>--stdin</b></dt> 
<dd>Instead of grabbing an image from disk or video, read an image to manipulate from stdin. This image must be in <b><a href="/docs/linux/man/5-ppm/">ppm</a></b>(5) format. The program will still perform repeated random image transformations, but it will always use this one image as its starting point.</dd> 
<dt><b>--delay <i>seconds</i></b></dt> 
<dd>How long to sleep between images. Default 5 seconds (the actual elapsed time is significantly longer, due to processing time.)</dd> 
<dt><b>--stdout</b></dt> 
<dd>Instead of displaying the image on a window or on the root, write the new image on stdout, and exit.</dd> 
<dt><b>--directory <i>directory</i></b></dt> 
<dd>Use this directory instead of the <b>imageDirectory</b> specified in the <i>~/.xscreensaver</i> file.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate and CPU load.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>BUGS</h2>
<p>It is poorly named; originally it worked only on grabbed video frames, before being expanded to work on any image.</p>
<p>It requires the various PBM tools, e.g., <b><a href="/docs/linux/man/1-ppmrelief/">ppmrelief</a></b>(1). Though still available, the &quot;pbmplus&quot; suite has largely fallen out of favor these days, so it would be nice if someone were to port this script to make use of ImageMagick's <b><a href="/docs/linux/man/1-convert/">convert</a></b>(1) instead. That would also probably make it faster.</p> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b>xscreensaver-getimage</b>(6x), <b>xscreensaver-getimage-file</b>(6x), <b>xscreensaver-getimage-video</b>(6x), <b><a href="/docs/linux/man/1-ppmtogif/">ppmtogif</a></b>(1), <b><a href="/docs/linux/man/1-convert/">convert</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1998-2001 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;, 18-Jan-98.</p>
