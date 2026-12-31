---
title: "v4l-conf(8)"
name: "v4l-conf"
section: "8"
letter: "v"
url: "/docs/linux/man/8-v4l-conf/"
description: "v4l-conf – configure a video4linux driver"
---

<p>v4l-conf – configure a video4linux driver</p> <h2>SYNOPSIS</h2>
<pre><code>v4l-conf [ options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>v4l-conf</b> is a small helper tool. It figures out the video mode and framebuffer base address of the graphics board and configures a video4linux driver like bttv. This is needed for drivers which can DMA the video over PCI directly into the video memory.</p>
<p>Usually it is not required to use v4l-conf manually, <a href="/docs/linux/man/1-xawtv/">xawtv</a>(1) and <a href="/docs/linux/man/1-fbtv/">fbtv</a>(1) run it automatically at startup. It might be useful for trouble-shooting. <b>v4l-conf</b> must be installed suid-root.</p>
<p><b>v4l-conf</b> knows three ways to get the information:</p>
<dl> 
<dt> <br/> *</dt> 
<dd>Query the X-Server using the XF86 DGA extension. This is the default if the DISPLAY environment variable is set.</dd> 
<dt> <br/> *</dt> 
<dd>Query the framebuffer driver. This is the default if DISPLAY is not set.</dd> 
<dt> <br/> *</dt> 
<dd>Query the console driver. This is used on mklinux only.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print a short description of all command line options.</dd> 
<dt><b>-q</b></dt> 
<dd>Be quiet.</dd> 
<dt><b>-d</b> dpy</dt> 
<dd>Use the X11 display <b>dpy</b> to get the parameters.</dd> 
<dt><b>-f</b></dt> 
<dd>Use the framebuffer driver to get the parameters.</dd> 
<dt><b>-c</b> device</dt> 
<dd>Set the video4linux device.</dd> 
<dt><b>-b</b> n</dt> 
<dd>enforce <b>n</b> bpp color depth. Works for switching between 15/16 and 24/32 bpp.</dd> 
<dt><b>-s</b> n</dt> 
<dd>Shift the video display by <b>n</b> bytes.</dd> 
<dt><b>-a</b> adr</dt> 
<dd>Set framebuffer address to <b>adr</b>. The value should be specified in hex. This option is allowed for root only. You can't overwrite the autodetected value, this switch is only useful if autodetect doesn't work because the X-Server lacks DGA support. You can put this into /etc/conf.modules, as &quot;post-install bttv ...&quot; for example.</dd> 
<dt><b>-p</b> pitch</dt> 
<dd>Set framebuffer pitch to <b>pitch</b> bytes. The value should be specified in decimal. Allowed for root only.</dd>
</dl> <h2>BUGS</h2>
<p>Hope I haven't any security flaws in there. If you find one, drop me a note. Mails with patches are preferred :-)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-xawtv/">xawtv</a>(1), <a href="/docs/linux/man/1-fbtv/">fbtv</a>(1)</p> <h2>AUTHOR</h2>
<p>Gerd Knorr &lt;kraxel@goldbach.in-berlin.de&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997-99 Gerd Knorr &lt;kraxel@goldbach.in-berlin.de&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
