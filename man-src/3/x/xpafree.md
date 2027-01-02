---
title: "xpafree(3)"
name: "xpafree"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpafree/"
description: "XPAFree – remove an XPA public access point"
---

<p><b>XPAFree - remove an XPA public access point</b></p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;xpa.h&gt;
  int XPAFree(XPA xpa);</code></pre><h2>DESCRIPTION</h2>
<p>Remove the specified XPA public access point from the name server and free all associated storage. Note that removal from the name server happens automatically when the process terminates, so this call is not generally needed. It is used when public access points are being defined temporarily and then destroyed when no longer needed. For example, ds9 temporarily creates a public access point when it loads a new image for display and destroys it when the image is unloaded.</p> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>
