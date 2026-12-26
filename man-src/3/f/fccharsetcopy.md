---
title: "fccharsetcopy(3)"
name: "fccharsetcopy"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fccharsetcopy/"
description: "FcCharSetCopy – Copy a charset"
---

<p>FcCharSetCopy – Copy a charset</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcCharSet * FcCharSetCopy (FcCharSet *src);</code></pre><h2>DESCRIPTION</h2>
<p>Makes a copy of <i>src</i>; note that this may not actually do anything more than increment the reference count on <i>src</i>.</p>
