---
title: "X11::Protocol::Ext::XC_MISC(3)"
name: "x11-protocol-ext-xc_misc"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-ext-xc_misc/"
description: "X11::Protocol::Ext::XC_MISC – Perl module for the X11 Protocol XC-MISC Extension"
---

<p>X11::Protocol::Ext::XC_MISC – Perl module for the X11 Protocol XC-MISC Extension</p> <h2>SYNOPSIS</h2>
<pre><code>  use X11::Protocol;
  $x = X11::Protocol-&gt;new();
  $x-&gt;init_extension('XC-MISC');</code></pre><h2>DESCRIPTION</h2>
<p>This module is used by the programmer to pre-acquire large numbers of X resource IDs to be used with the X11::Protocol module.</p>
<p>If supported by the server, X11::Protocol will load this module automatically when additional resource IDs are needed via the standard <b>new_rsrc()</b> interface. However, if you anticipate that a program will run for a long time and allocate many resources, it would be a good idea to initialize the extension at startup to verify its existence.</p> <h2>REQUESTS</h2>
<p>This extension adds three requests, called as shown below:</p>

<pre>  $x-&gt;XCMiscGetVersion =&gt; ($major, $minor)
  $x-&gt;XCMiscGetXIDRange =&gt; ($start_id, $count)
  $x-&gt;XCMiscGetXIDList($count) =&gt; ($count, @ids)
</pre> <h2>AUTHOR</h2>
<p>Jay Kominek &lt;jay.kominek@colorado.edu&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), X11::Protocol, <i>XC-MISC Extension (X Consortium Standard)</i>.</p>
