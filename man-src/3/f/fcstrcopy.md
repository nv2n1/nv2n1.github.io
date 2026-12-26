---
title: "fcstrcopy(3)"
name: "fcstrcopy"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcstrcopy/"
description: "FcStrCopy – duplicate a string"
---

<p>FcStrCopy – duplicate a string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcChar8 * FcStrCopy (const FcChar8 *s);</code></pre><h2>DESCRIPTION</h2>
<p>Allocates memory, copies <i>s</i> and returns the resulting buffer. Yes, this is <b>strdup</b>, but that function isn't available on every platform.</p>
