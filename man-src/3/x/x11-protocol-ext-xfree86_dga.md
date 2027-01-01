---
title: "X11::Protocol::Ext::XFree86_DGA(3)"
name: "x11-protocol-ext-xfree86_dga"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-ext-xfree86_dga/"
description: "X11::Protocol::Ext::XFree86_DGA – direct video memory access"
---

<p>X11::Protocol::Ext::XFree86_DGA – direct video memory access</p> <h2>SYNOPSIS</h2>
<pre><code> use X11::Protocol;
 my $X = X11::Protocol-&gt;new;
 $X-&gt;init_extension('XFree86-DGA')
   or print "XFree86-DGA extension not available";</code></pre><h2>DESCRIPTION</h2>
<p>The XFree86-DGA extension provides direct access to the video RAM of the server display. A client program running on the same machine can use this to read or write directly instead of going through the X protocol.</p>
<p>Accessing video memory will require some system-dependent trickery. Under the Linux kernel for example video RAM is part of the <i>/dev/mem</i> physical address space and can be brought into program address space with an mmap() or accessed with sysread() and syswrite(). This normally requires root permissions.</p>
<p>The requests offered here are only XFree86-DGA version 1.0 as yet and they don't say anything about the pixel layout etc in the memory -- that has to be divined separately. (Version 2.0 has more for that.)</p> <h2>REQUESTS</h2>
<p>The following requests are made available with an init_extension(), as per &quot;EXTENSIONS&quot; in X11::Protocol.</p>

<pre>    my $ext_available = $X-&gt;init_extension('XFree86-DGA');
</pre> <h3>XFree86-DGA 1.0</h3>
<dl> 
<dt>&quot;($server_major, $server_minor) = $X-&gt;XF86DGAQueryVersion()&quot;</dt> 
<dd>Return the DGA protocol version implemented by the server.</dd> 
<dt>&quot;$flags = $X-&gt;XF86DGAQueryDirectVideo ($screen_num)&quot;</dt> 
<dd>Get flags describing direct video access on $screen_num (integer 0 upwards). The only flag bit is  <pre>    0x0001   direct video available
    </pre> <p>It's possible to have the extension available but no direct video on a particular screen, or even on no screens at all. When no direct video the requests below give protocol error &quot;XF86DGANoDirectVideoMode&quot;.</p> </dd> 
<dt>&quot;($address, $width, $bank_size_bytes, $ram_size_kbytes) = $X-&gt;XF86DGAGetVideoLL ($screen_num)&quot;</dt> 
<dd>Return the location and size of the video memory for $screen_num (integer 0 upwards). <p>$address is a raw physical 32-bit address as an integer. $width is in pixels.</p> <p>$bank_size_bytes is the size in bytes accessible at a given time. $ram_size_kbytes is the total memory in 1024 byte blocks. If &quot;$ram_size_kbytes*1024&quot; is bigger than $bank_size_bytes then &quot;$X-&gt;XF86DGASetVidPage()&quot; below must be used to switch among the banks to access all the RAM.</p> </dd> 
<dt>&quot;$X-&gt;XF86DGADirectVideo ($screen_num, $flags)&quot;</dt> 
<dd>Enable or disable direct video access on $screen_num (integer 0 upwards). $flags is bits  <pre>    0x0002    enable direct video graphics
    0x0004    enable mouse pointer reporting as relative
    0x0008    enable direct keyboard event reporting
    </pre> <p>When direct video graphics is enabled (bit 0x0002) the server gives up control to the client program.</p> <p>If the graphics card doesn't have a direct video mode then an &quot;XF86DGANoDirectVideoMode&quot; error results, or if the screen is not active (eg. switched away to a different virtual terminal) then &quot;XF86DGAScreenNotActive&quot;.</p> </dd> 
<dt>&quot;($width, $height) = $X-&gt;XF86DGAGetViewPortSize ($screen_num)&quot;</dt> 
<dd>Get the size of the viewport on $screen_num (integer 0 upwards). This is the part of the video memory actually visible on the monitor. The memory might be bigger than the monitor.</dd> 
<dt>&quot;$X-&gt;XF86DGASetViewPort ($screen_num, $x, $y)&quot;</dt> 
<dd>Set the coordinates of the top-left corner of the visible part of the video memory on $screen_num (integer 0 upwards). <p>This can be used when the video memory is bigger than the monitor to pan around that bigger area. It can also be used for some double-buffering to display one part of memory while drawing to another.</p> </dd> 
<dt>&quot;$vidpage = $X-&gt;XF86DGAGetVidPage ($screen_num)&quot;</dt> 
 
<dt>&quot;$X-&gt;XF86DGASetVidPage ($screen_num, $vidpage)&quot;</dt> 
<dd>Get or set the video page (bank) on $screen_num (integer 0 upwards). $vidpage is an integer 0 upwards. <p>This is used to access all the RAM when when the bank size is less than the total memory size (per XF86DGAGetVideoLL() above).</p> </dd> 
<dt>&quot;$vidpage = $X-&gt;XF86DGAInstallColormap ($screen_num, $colormap)&quot;</dt> 
<dd>Set the colormap on $screen_num to $colormap (integer XID). <p>This can only be used while direct video is enabled (per XF86DGADirectVideo() above) or an error &quot;XF86DGAScreenNotActive&quot; or &quot;XF86DGADirectNotActivated&quot; results.</p> </dd> 
<dt>&quot;$bool = $X-&gt;XF86DGAViewPortChanged ($screen_num, $num_pages)&quot;</dt> 
<dd>Check whether a previous XF86DGASetViewPort() on $screen_num (integer 0 upwards) has completed, meaning a vertical retrace has occurred since that viewport location was set. <p>This is used for double-buffering (or N-multi-buffering) to check a viewport change has become visible. $num_pages should be 2 for double-buffering and can be higher for multi-buffering.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>X11::Protocol</p>
<p><i>/usr/share/doc/xserver-xfree86/README.DGA.gz</i></p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/x11-protocol-other/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2017 Kevin Ryde</p>
<p>X11-Protocol-Other is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>X11-Protocol-Other is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with X11-Protocol-Other. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
