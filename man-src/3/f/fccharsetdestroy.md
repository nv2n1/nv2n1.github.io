---
title: "fccharsetdestroy(3)"
name: "fccharsetdestroy"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fccharsetdestroy/"
description: "FcCharSetDestroy – Destroy a character set"
---

<p>FcCharSetDestroy – Destroy a character set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
void FcCharSetDestroy (FcCharSet *fcs);</code></pre><h2>DESCRIPTION</h2>
<p><b>FcCharSetDestroy</b> decrements the reference count <i>fcs</i>. If the reference count becomes zero, all memory referenced is freed.</p>
