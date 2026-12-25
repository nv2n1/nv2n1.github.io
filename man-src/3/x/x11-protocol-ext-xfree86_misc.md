---
title: "X11::Protocol::Ext::XFree86_Misc(3)"
name: "x11-protocol-ext-xfree86_misc"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-ext-xfree86_misc/"
description: "X11::Protocol::Ext::XFree86_Misc.pm – Perl module for the XFree86 Misc Extension"
---

<p>X11::Protocol::Ext::XFree86_Misc.pm – Perl module for the XFree86 Misc Extension</p> <h2>SYNOPSIS</h2>
<pre><code>  use X11::Protocol;
  $x = X11::Protocol-&gt;new();
  $x-&gt;init_extension('XFree86-Misc');</code></pre><h2>DESCRIPTION</h2>
<p>This module is used to access miscellaneous features of XFree86 servers</p> <h2>SYMBOLIC CONSTANTS</h2>
<p>This extension adds the MouseTypes, KeyboardTypes and MouseFlags constants, with values as defined in the XFree86 3.3.3 source code.</p> <h2>REQUESTS</h2>
<p>This extension adds several requests, called as shown below:</p>

<pre>  $x-&gt;XF86MiscQueryVersion =&gt; ($major, $minor)
  $x-&gt;XF86MiscGetSaver($screen) =&gt; ($suspendtime, $offtime)
  $x-&gt;XF86MiscSetSaver($screen, $suspendtime, $offtime)
  $x-&gt;XF86MiscGetMouseSettings =&gt; (%settings)
  $x-&gt;XF86MiscSetMouseSettings(%settings)
  $x-&gt;XF86MiscGetKbdSettings =&gt; ($type, $rate, $delay, $servnumlock)
  $x-&gt;XF86MiscSetKbdSettings($type, $rate, $delay, $servnumlock)
</pre> <h2>AUTHOR</h2>
<p>Jay Kominek &lt;jay.kominek@colorado.edu&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), X11::Protocol</p>
