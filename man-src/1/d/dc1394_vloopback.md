---

title: "dc1394_vloopback(1)"
name: "dc1394_vloopback"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dc1394_vloopback/"
description: "dc1394_vloopback – send format0 video to V4L vloopback device"
---

<p>dc1394_vloopback – send format0 video to V4L vloopback device</p> <h2>SYNOPSIS</h2>
<pre><code>dc1394_vloopback [--daemon] [--pipe] [--guid=camera-euid] [--video1394=/dev/video1394/x] [--vloopback=/dev/video0] [--palette=yuv422|rgb24] [--width=n] [--height=n]</code></pre><h2>DESCRIPTION</h2>
<p>Sends format0 640x480 RGB to the vloopback input device so that it can be consumed by V4L applications on the vloopback output device.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--daemon</b></dt> 
<dd>run as a daemon, detached from console (optional).</dd> 
<dt><b>--pipe</b></dt> 
<dd>write images to vloopback device instead of using zero-copy mmap mode (optional).</dd> 
<dt><b>--guid</b></dt> 
<dd>select camera to use (optional). default is first camera on any port.</dd> 
<dt><b>--video1394</b></dt> 
<dd>specifies video1394 device to use (optional). default is /dev/video1394/&lt;port#&gt;.</dd> 
<dt><b>--vloopback</b></dt> 
<dd>specifies video4linux device to use (optional). default is to determine this automatically.</dd> 
<dt><b>--palette</b></dt> 
<dd>specify the video palette to use (optional). yuv422 (default) or rgb24.</dd> 
<dt><b>--width</b></dt> 
<dd>set the initial width (default=640)</dd> 
<dt><b>--height</b></dt> 
<dd>set the initial height (default=480)</dd> 
<dt><b>--help</b></dt> 
<dd>print help message</dd>
</dl> <h2>BUGS</h2>
<p>This program is maintained by the DC1394 Package Mainteners' team &lt;libdc1394-packaging@lists.sourceforge.net&gt;.</p>
<p>The bugs related to libdc1394 and current packaging can be submitted here:</p>
<p>http://bugs.launchpad.net/~libdc1394-dev/</p>
<p>For bugs related to library implementation, please submit to libdc1394 developers: &lt;libdc1394-dev@lists.sourceforge.net&gt;.</p> <h2>AUTHOR</h2>
<p>This manual page was originally written by Peter De Schrijver &lt;p2@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>This manual page is maintained by the DC1394 Package Mainteners' team. The team members and other information can be found online at: http://launchpad.net/~libdc1394-dev</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Lesser General Public License, Version 2 or any later version published by the Free Software Foundation.</p>
<p>On Debian systems (like Ubuntu), the complete text of the GNU Lesser General Public License can be found in /usr/share/common-licenses/LGPL-2.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dc1394_reset_bus/">dc1394_reset_bus</a></b>(1)</p>
