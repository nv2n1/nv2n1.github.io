---
title: "fccharsetdelchar(3)"
name: "fccharsetdelchar"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fccharsetdelchar/"
description: "FcCharSetDelChar – Delete a character from a charset"
---

<p>FcCharSetDelChar – Delete a character from a charset</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcCharSetDelChar (FcCharSet *fcs, FcChar32 ucs4);</code></pre><h2>DESCRIPTION</h2>
<p><b>FcCharSetDelChar</b> deletes a single Unicode char from the set, returning FcFalse on failure, either as a result of a constant set or from running out of memory.</p> <h2>SINCE</h2>
<p>version 2.9.0</p>
