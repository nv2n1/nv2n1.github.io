---
title: "X11::Protocol::Ext::Composite(3)"
name: "x11-protocol-ext-composite"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-ext-composite/"
description: "X11::Protocol::Ext::Composite – off-screen window contents"
---

<p>X11::Protocol::Ext::Composite – off-screen window contents</p> <h2>SYNOPSIS</h2>
<pre><code> use X11::Protocol;
 my $X = X11::Protocol-&gt;new;
 $X-&gt;init_extension('Composite')
   or print "Composite extension not available";
 $X-&gt;CompositeRedirectWindow ($mywindow, 'Automatic');</code></pre><h2>DESCRIPTION</h2>
<p>The Composite extension holds the full pixel contents of windows in off-screen storage, ready for things like CopyArea(). Normally the server only keeps the visible parts of a window, not areas overlapped or obscured.</p>
<p>In &quot;Automatic&quot; mode the visible parts of a window are displayed on screen as normal. The off-screen storage is then a little like the backing store feature, but just when one or more clients declare an interest in the full content.</p>
<p>In &quot;Manual&quot; mode the window contents are not drawn on screen, only kept off-screen. This mode is for use by special &quot;composite manager&quot; programs which might make a composite display (hence the name of the extension) of the overlapping windows with partial-transparency or shadowing effects.</p>
<p>There's nothing here to draw or combine to actually make a composite window result. When required that's done with the usual core protocol drawing or with drawing extensions such as RENDER (see X11::Protocol::Ext::RENDER).</p> <h2>REQUESTS</h2>
<p>The following requests are made available with an init_extension(), as per &quot;EXTENSIONS&quot; in X11::Protocol.</p>

<pre>    my $is_available = $X-&gt;init_extension('Composite');
</pre> <h3>Composite 0.1</h3>
<dl> 
<dt>&quot;($server_major, $server_minor) = $X-&gt;CompositeQueryVersion ($client_major, $client_minor)&quot;</dt> 
<dd>Negotiate a protocol version with the server. $client_major and $client_minor is what the client would like, the returned $server_major and $server_minor is what the server will do, which might be less than requested (but not more than). <p>Actually the X.org server circa 1.10 will return a higher minor version than the client requests.</p> <p>The current code supports up to 0.3 and the intention is to automatically negotiate in init_extension() if/when necessary.</p> </dd> 
<dt>&quot;$X-&gt;CompositeRedirectWindow ($window, $update)&quot;</dt> 
 
<dt>&quot;$X-&gt;CompositeRedirectSubwindows ($window, $update)&quot;</dt> 
 
<dt>&quot;$X-&gt;CompositeUnredirectWindow ($window, $update)&quot;</dt> 
 
<dt>&quot;$X-&gt;CompositeUnredirectSubwindows ($window, $update)&quot;</dt> 
<dd>Enable or disable a redirect of $window to off-screen storage. <p>Window() acts on just the given $window. Subwindows() acts on $window and also any subwindows it has now or in the future. The root window cannot be redirected.</p> <p>$update is string &quot;Automatic&quot; or &quot;Manual&quot;. Only one client at a time may use Manual mode on a given $window (normally a &quot;composite manager&quot; program).</p> <p>Redirection is a per-client setting and is automatically unredirected if the client disconnects. An unredirect when not redirected is a &quot;BadValue&quot; error. Off-screen storage remains in effect while at least one current client has requested it.</p> </dd> 
<dt>&quot;$X-&gt;CompositeCreateRegionFromBorderClip ($region, $window)&quot;</dt> 
<dd>Create $region (a new XID) as a server-side region object initialized to, umm, something about $window and its current border or visible parts or whatnot. <p>Region objects are from XFIXES 2.0 (X11::Protocol::Ext::XFIXES). CompositeCreateRegionFromBorderClip() can be used without init_extension() of XFIXES, but there's not much which can be done with a region except through XFIXES.</p> </dd>
</dl> <h3>Composite 0.2</h3>
<dl> 
<dt>&quot;$X-&gt;CompositeNameWindowPixmap ($window, $pixmap)&quot;</dt> 
<dd>Set $pixmap (a new XID) to refer to the off-screen storage of $window. $window must be viewable (mapped and all of its parents mapped) and must be redirected (by any client).  <pre>    my $pixmap = $X-&gt;new_rsrc;
    $X-&gt;CompositeNameWindowPixmap ($window, $pixmap);
    </pre> <p>$pixmap is released with FreePixmap() in the usual way. If $window or a parent is unmapped then $pixmap continues to exist, but it's association with $window is lost. If $window is mapped and redirected again later then it has a new off-screen storage and a new CompositeNameWindowPixmap() must be called to get a new pixmap for it.</p> </dd>
</dl> <h3>Composite 0.3</h3>
<dl> 
<dt>&quot;$overlay_window = $X-&gt;CompositeGetOverlayWindow ($window)&quot;</dt> 
<dd>Return the composite overlay window for the screen of $window. <p>This window covers the whole screen and is always above ordinary windows but below any screen saver, and doesn't appear in a QueryTree(). It's created when the first client asks for it, and shared by any further clients who ask.</p> </dd> 
<dt>&quot;$X-&gt;CompositeReleaseOverlayWindow ($window)&quot;</dt> 
<dd>Release the composite overlay window for the screen of $window. When all clients release it the overlay window is destroyed.</dd>
</dl> <h2>SEE ALSO</h2>
<p>X11::Protocol, X11::Protocol::Ext::XFIXES, X11::Protocol::Ext::DOUBLE_BUFFER</p>
<p>&quot;Composite Extension&quot;, Version 0.4, 2007-7-3, <i>/usr/share/doc/x11proto-composite-dev/compositeproto.txt.gz</i>, &quot;http://cgit.freedesktop.org/xorg/proto/compositeproto/plain/compositeproto.txt&quot;</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/x11-protocol-other/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2017 Kevin Ryde</p>
<p>X11-Protocol-Other is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>X11-Protocol-Other is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with X11-Protocol-Other. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
