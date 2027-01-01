---
title: "X11::Protocol::Ext::XINERAMA(3)"
name: "x11-protocol-ext-xinerama"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-ext-xinerama/"
description: "X11::Protocol::Ext::XINERAMA – multi-monitor display information"
---

<p>X11::Protocol::Ext::XINERAMA – multi-monitor display information</p> <h2>SYNOPSIS</h2>
<pre><code> use X11::Protocol;
 my $X = X11::Protocol-&gt;new;
 $X-&gt;init_extension('XINERAMA')
   or print "XINERAMA extension not available";</code></pre><h2>DESCRIPTION</h2>
<p>Xinerama puts together two or more physical monitors to make a single large screen. The XINERAMA extension allows clients to enquire about the setup.</p>
<p>The 1.0 &quot;PanoramiX&quot; requests take a $window parameter apparently to allow for more than one X screen made up of multiple physical monitors, but in practice the servers have only made one screen this way and the 1.1 &quot;Xinerama&quot; requests don't have that.</p>
<p>See <i>examples/xinerama-info.pl</i> for a sample program dumping the Xinerama state information.</p> <h2>REQUESTS</h2>
<p>The following requests are made available with an init_extension() per &quot;EXTENSIONS&quot; in X11::Protocol.</p>

<pre>    my $bool = $X-&gt;init_extension('XINERAMA');
</pre> <h3>Xinerama 1.0</h3>
<dl> 
<dt>&quot;($server_major, $server_minor) = $X-&gt;PanoramiXQueryVersion ($client_major, $client_minor)&quot;</dt> 
<dd>Negotiate a protocol version with the server. $client_major and $client_minor is what the client would like, the returned $server_major and $server_minor is what the server will do, which might be less than requested (but not more). <p>The current code in this module supports up to 1.1. The intention would be to automatically negotiate within init_extension() if/when necessary,</p> </dd> 
<dt>&quot;$flag = $X-&gt;PanoramiXGetState ($window)&quot;</dt> 
<dd>Return non-zero if Xinerama is active on the screen of $window (an XID).</dd> 
<dt>&quot;$count = $X-&gt;PanoramiXGetScreenCount ($window)&quot;</dt> 
<dd>Return the number of physical monitors on the screen of $window (an XID).</dd> 
<dt>&quot;($width, $height) = $X-&gt;PanoramiXGetScreenSize ($window, $monitor)&quot;</dt> 
<dd>Return the size in pixels of physical monitor number $monitor (integer, 0 for the first monitor) on the screen of $window (an XID).</dd>
</dl> <h3>Xinerama 1.1</h3>
<dl> 
<dt>&quot;$bool = $X-&gt;XineramaIsActive ()&quot;</dt> 
<dd>Return non-zero if Xinerama is active on the $X server.</dd> 
<dt>&quot;@rectangles = $X-&gt;XineramaQueryScreens ()&quot;</dt> 
<dd>Return the rectangular areas made up by the physical monitors. The return is a list of arrayrefs,  <pre>    [ $x,$y, $width,$height ]
    </pre> <p>$x,$y is the top-left corner of the monitor in the combined screen.</p> </dd>
</dl> <h2>BUGS</h2> <h3>&quot;Xsun&quot;</h3>
<p>Rumour has it the &quot;Xsun&quot; server with Xinerama 1.0 had a different request number 4 than the &quot;XineramaIsActive&quot; of Xinerama 1.1 above.</p>

<p>&lt;http://blogs.sun.com/alanc/entry/xinerama_protocol_clashes_on_solaris&gt;</p>
<p>There's no attempt to do anything about this here, as yet. If PanoramiXQueryVersion() reports 1.0 then you shouldn't use XineramaIsActive() anyway, so no clash. If you do and it's the &quot;Xsun&quot; server then expect either a Length error reply, or the server to adapt itself to the request length and behave as &quot;XineramaIsActive&quot;.</p> <h3>PanoramiXGetScreenSize() Buffer Overrun</h3>
<p>Early server code such as X11R6.4 might not range check the monitor number in PanoramiXGetScreenSize(). Did big values read out fragments of arbitrary memory, or cause a segfault? Don't do that.</p>

<p>X.org some time post 1.5.x, &quot;Prevent buffer overrun in ProcPanoramiXGetScreenSize&quot;, &lt;http://cgit.freedesktop.org/xorg/xserver/commit/?id=2b266eda6e23d16116f8a8e258192df353970279&gt;</p> <h2>OTHER NOTES</h2>
<p>To simulate some Xinerama for testing the &quot;Xdmx&quot; server can multiplex together two or more other servers to present one big screen. Those sub-servers can even be &quot;Xnest&quot; or &quot;Xephyr&quot; windows on an existing X display. For example running up &quot;Xdmx&quot; as display &quot;:102&quot;,</p>

<pre>    Xephyr :5 -screen 200x100 &amp;
    Xephyr :6 -screen 190x110 &amp;
    sleep 1
    Xdmx -display :5 -display :6 +xinerama -input :5 -input :6 :102
</pre>
<p>&quot;Xephyr&quot; implements some extensions natively, whereas &quot;Xnest&quot; relies on the target server capabilities. Or to run up without bothering to look at anything &quot;Xvfb&quot; in memory or a disk file.</p> <h2>SEE ALSO</h2>
<p>X11::Protocol</p>
<p>Initial technical details &quot;http://www.kernel.org/doc/als1999/Conference/IMcCartney/xinerama.html&quot;</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/x11-protocol-other/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2017 Kevin Ryde</p>
<p>X11-Protocol-Other is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>X11-Protocol-Other is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with X11-Protocol-Other. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
