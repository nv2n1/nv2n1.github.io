---
title: "xpaclose(3)"
name: "xpaclose"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpaclose/"
description: "XPAClose – close a persistent XPA client handle"
---

<p><b>XPAClose - close a persistent XPA client handle</b></p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;xpa.h&gt;
  void XPAClose(XPA xpa);</code></pre><h2>DESCRIPTION</h2>
<p>XPAClose closes the persistent connections associated with this XPA struct and frees all allocated space. It also closes the open sockets connections to all XPA servers that were opened using this handle.</p>
<p><b>Example:</b></p>

<pre>  #include &lt;xpa.h&gt;
  XPA xpa;
  XPAClose(xpa);
</pre> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>
