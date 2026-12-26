---
title: "fccharsetaddchar(3)"
name: "fccharsetaddchar"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fccharsetaddchar/"
description: "FcCharSetAddChar – Add a character to a charset"
---

<p>FcCharSetAddChar – Add a character to a charset</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcCharSetAddChar (FcCharSet *fcs, FcChar32 ucs4);</code></pre><h2>DESCRIPTION</h2>
<p><b>FcCharSetAddChar</b> adds a single Unicode char to the set, returning FcFalse on failure, either as a result of a constant set or from running out of memory.</p>
