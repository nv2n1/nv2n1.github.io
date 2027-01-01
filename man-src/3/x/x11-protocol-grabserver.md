---
title: "X11::Protocol::GrabServer(3)"
name: "x11-protocol-grabserver"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-grabserver/"
description: "X11::Protocol::GrabServer – object-oriented server grabbing"
---

<p>X11::Protocol::GrabServer -- object-oriented server grabbing</p> <h2>SYNOPSIS</h2>
<pre><code> use X11::Protocol::GrabServer;
 {
   my $grab = X11::Protocol::GrabServer-&gt;new ($X); 
   do_some_things();
   # UngrabServer when $grab destroyed
 }</code></pre><h2>DESCRIPTION</h2>
<p>This is an object-oriented approach to GrabServer / UngrabServer on an &quot;X11::Protocol&quot; connection. A grab object represents a desired server grab and destroying it ungrabs.</p>
<p>The first grab object on a connection does a GrabServer() and the last destroyed does an UngrabServer(). The idea is that it's easier to manage the lifespan of a grabbing object in a block etc than to be sure of catching all exits.</p>
<p>Multiple grab objects can overlap or nest. A single GrabServer() is done and it remains until the last object is destroyed. This is good in a library or sub-function where an UngrabServer() should wait until the end of outermost desired grab.</p>
<p>A server grab is usually to make a few operations atomic, for instance something global like root window properties. A block-based temporary object like the synopsis above is typical. It's also possible to hold a grab object for an extended time, perhaps for some state driven interaction with the server.</p>
<p>Care must be taken not to grab for too long since other client programs are locked out. Also if a grabbing program hangs then the server will be unusable until the program is killed, or its TCP etc server connection is broken.</p> <h3>Weak $X</h3>
<p>If Perl weak references are available (which means Perl 5.6 and up and &quot;Scalar::Util&quot; with its usual XS code), then a grab object holds only a weak reference to the target $X connection. This means the grab doesn't keep the connection alive once nothing else is interested. When a connection is destroyed the server ungrabs automatically and so there's no need for an explicit UngrabServer() in that case.</p>
<p>The main effect of the weakening is that $X can be garbage collected anywhere within a grabbing block, the same as if there was no grab. Without the weakening it would wait until the end of the block. In practice this only rarely makes a difference.</p>
<p>In the future if an &quot;X11::Protocol&quot; connection gets a notion of an explicit close then the intention would be to skip any UngrabServer() in that case too, ie. treat a closed connection the same as a weakened away connection.</p>
<p>Currently no attention is paid to whether the server has disconnected the link. A UngrabServer() is done on destroy in the usual way. If the server has disconnected then a &quot;SIGPIPE&quot; or &quot;EPIPE&quot; occurs the same as for any other request sent to the $X.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>&quot;$g = X11::Protocol::GrabServer-&gt;new ($X)&quot;</dt> 
<dd>$X is an &quot;X11::Protocol&quot; object. Create and return a $g object representing a grab of the $X server. <p>If this new $g is the first new grab on $X then an &quot;$X-&gt;GrabServer&quot; is done.</p> </dd> 
<dt>&quot;$g-&gt;ungrab ()&quot;</dt> 
<dd>Ungrab the $g object explicitly. An ungrab is done automatically when $g is destroyed, but &quot;$g-&gt;ungrab()&quot; can do it sooner. <p>If $g is already ungrabbed then do nothing.</p> </dd> 
<dt>&quot;$g-&gt;grab ()&quot;</dt> 
<dd>Re-grab with the $g object. This can be used after a &quot;$g-&gt;ungrab()&quot; to grab again with the same object, the same as if newly created. <p>If $g is already grabbing then do nothing.</p> </dd> 
<dt>&quot;$bool = $g-&gt;is_grabbed ()&quot;</dt> 
<dd>Return true if $g is grabbing. This is true when first created, or false after a &quot;$g-&gt;ungrab()&quot;. <p>This function is only the state of $g. There might be other &quot;GrabServer&quot; objects which grabbing the server.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>X11::Protocol, X11::Protocol::Other</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/x11-protocol-other/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2010, 2011, 2012, 2013, 2014, 2017 Kevin Ryde</p>
<p>X11-Protocol-Other is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>X11-Protocol-Other is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with X11-Protocol-Other. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
