---
title: "fccharsethaschar(3)"
name: "fccharsethaschar"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fccharsethaschar/"
description: "FcCharSetHasChar – Check a charset for a char"
---

<p>FcCharSetHasChar – Check a charset for a char</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcCharSetHasChar (const FcCharSet *fcs, FcChar32 ucs4);</code></pre><h2>DESCRIPTION</h2>
<p>Returns whether <i>fcs</i> contains the char <i>ucs4</i>.</p>
