---
title: "X11::Protocol::Ext::MIT_SUNDRY_NONSTANDARD(3)"
name: "x11-protocol-ext-mit_sundry_nonstandard"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-ext-mit_sundry_nonstandard/"
description: "X11::Protocol::Ext::MIT_SUNDRY_NONSTANDARD – X11R2/R3 compatibility mode"
---

<p>X11::Protocol::Ext::MIT_SUNDRY_NONSTANDARD – X11R2/R3 compatibility mode</p> <h2>SYNOPSIS</h2>
<pre><code> use X11::Protocol;
 my $X = X11::Protocol-&gt;new;
 $X-&gt;init_extension('MIT-SUNDRY-NONSTANDARD')
   or print "MIT-SUNDRY-NONSTANDARD extension not available";</code></pre><h2>DESCRIPTION</h2>
<p>The MIT-SUNDRY-NONSTANDARD extension controls a &quot;bug mode&quot; setting in the server which helps some X11R2 and X11R3 client programs, including &quot;xterm&quot; from those releases.</p>
<p>Bug mode means: relaxing event mask checking in grab pointer and button requests and window do-not-propagate attributes (to ignore mask bits which are not applicable); something for non-overlapping sibling window stacking order; and keeping maximum keycode below 255 to avoid an Xt toolkit segfault. Unless working with old client programs then these things are unlikely to be of interest.</p> <h2>REQUESTS</h2>
<p>The following are made available with an init_extension() per &quot;EXTENSIONS&quot; in X11::Protocol.</p>

<pre>    my $bool = $X-&gt;init_extension('MIT-SUNDRY-NONSTANDARD');
</pre>
<dl> 
<dt>&quot;$X-&gt;MitSundryNonstandardSetBugMode ($flag)&quot;</dt> 
 
<dt>&quot;$flag = $X-&gt;MitSundryNonstandardGetBugMode ()&quot;</dt> 
<dd>Get or set the bug mode flag. 1 means compatibility mode is on, 0 means off.</dd>
</dl> <h2>SEE ALSO</h2>
<p>X11::Protocol</p>
<p><b><a href="/docs/linux/man/1-xset/">xset</a></b>(1) &quot;bc&quot; option to control the bug flag from the command line.</p>
<p><b><a href="/docs/linux/man/1-xserver/">Xserver</a></b>(1) &quot;bc&quot; command-line option to set the flag at server startup.</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/x11-protocol-other/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2017 Kevin Ryde</p>
<p>X11-Protocol-Other is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>X11-Protocol-Other is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with X11-Protocol-Other. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
