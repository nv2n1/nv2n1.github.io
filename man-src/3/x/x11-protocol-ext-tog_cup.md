---
title: "X11::Protocol::Ext::TOG_CUP(3)"
name: "x11-protocol-ext-tog_cup"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-ext-tog_cup/"
description: "X11::Protocol::Ext::TOG_CUP – colormap utilization policy extension"
---

<p>X11::Protocol::Ext::TOG_CUP – colormap utilization policy extension</p> <h2>SYNOPSIS</h2>
<pre><code> use X11::Protocol;
 my $X = X11::Protocol-&gt;new;
 $X-&gt;init_extension('TOG-CUP')
   or print "TOG-CUP extension not available";</code></pre><h2>DESCRIPTION</h2>
<p>The TOG-CUP extension helps applications with private colormaps use the same pixel for the same color in different colormaps.</p>
<p>Using common pixel values, were possible, means that when a private colormap is in use (&quot;$x-&gt;InstallColormap()&quot;, usually done by the window manager) some of the colours in other windows will still appear correctly.</p>
<p>Note that this extension makes a subtle change to the core &quot;$X-&gt;AllocColor()&quot; and &quot;$X-&gt;AllocNamedColor()&quot; requests. Normally they allocate the first available pixel, but with TOG-CUP if there's a matching colour in the default colormap and that same pixel in the target colormap is free then that pixel is allocated, thus making that colour the same in the two colormaps.</p> <h2>REQUESTS</h2>
<p>The following are made available with an init_extension() per &quot;EXTENSIONS&quot; in X11::Protocol.</p>

<pre>    my $bool = $X-&gt;init_extension('TOG-CUP');
</pre>
<dl> 
<dt>&quot;($server_major, $server_minor) = $X-&gt;CupQueryVersion ($client_major, $client_minor)&quot;</dt> 
<dd>Negotiate a protocol version with the server. $client_major and $client_minor is what the client would like, the returned $server_major and $server_minor is what the server will do, which might be different. <p>The current code supports up to 1.0. The intention would be to automatically negotiate in init_extension() if necessary, which it's currently not.</p> </dd> 
<dt>&quot;@colors = $X-&gt;CupGetReservedColormapEntries ($screen)&quot;</dt> 
<dd>Return a list of reserved colormap entries in the default colormap of screen number $screen (an integer 0 upwards). Each returned element is an arrayref  <pre>    [ $pixel, $red16, $blue16, $green16, $alloc_flags ]
    </pre> <p>$red16, $blue16 and $green16 are RGB colour components in the range 0 to 65535. $alloc_flags is currently unused.</p> <p>Reserved colours are pre-allocated and unchanging. The core protocol specifies &quot;$X-&gt;{'black_pixel'}&quot; and &quot;$X-&gt;{'white_pixel'}&quot; and they're included in the result, plus any further colours which might be reserved.</p> <p>For example under the MS-DOS graphical overlay manager there's a certain set of &quot;desktop&quot; colours which a server on that system might treat as reserved.</p> </dd> 
<dt>&quot;@colors = $X-&gt;CupStoreColors ($colormap, [$pixel,$red16,$green16,$blue16],...)&quot;</dt> 
<dd>Allocate read-only colours in $colormap at particular pixels. <p>Each argument is an arrayref of desired pixel and RGB colour. (A $do_mask parameter can be present at the end too but is unused and can be omitted.)</p>  <pre>    [ $pixel, $red16, $blue16, $green16 ]
    </pre> <p>The desired colour is allocated shareable read-only (like &quot;$X-&gt;AllocColor()&quot;) at the given $pixel if possible, or another if necessary. The return is a similar list of arrayref elements, one for each argument</p>  <pre>    [ $pixel, $red16, $blue16, $green16, $alloc_flags ]
    </pre> <p>The returned $pixel might differ from what was requested. If the requested $pixel is already allocated, and it has a different colour, then another pixel value is chosen.</p> <p>The returned RGB components are the actual colour shade allocated. This might differ if the visual has limited colour resolution (which is likely).</p> <p>The returned $alloc_flags has bit 0x08 set if the pixel was successfully allocated, or clear if not. Other bits in $alloc_flags are currently unused.</p> <p>For example</p>  <pre>    my @ret = $X-&gt;CupStoreColors
                ($colormap,
                 [ 2,  65535,0,0],           # red   
                 [ 3,  0,65535,0],           # green
                 [ 4,  16383,16383,16383]);  # grey
    foreach my $elem (@ret) {
      my ($pixel, $red,$green,$blue, $alloc_ok) = @$elem;
      my $ok = ($alloc_ok &amp; 8 ? &quot;allocated&quot; : &quot;oops, not allocated&quot;);
      print &quot;at $pixel actual $red,$green,$blue  $ok\n&quot;;
    }
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>X11::Protocol</p>
<p>Colormap Utilization Policy and Extension, Version 1.0 http://www.xfree86.org/current/tog-cup.html</p>
<p><i>/usr/share/doc/x11proto-xext-dev/tog-cup.txt.gz</i>, <i>/usr/share/X11/doc/hardcopy/Xext/tog-cup.PS.gz</i></p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/x11-protocol-other/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2017 Kevin Ryde</p>
<p>X11-Protocol-Other is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>X11-Protocol-Other is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with X11-Protocol-Other. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
