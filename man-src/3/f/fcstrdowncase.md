---
title: "fcstrdowncase(3)"
name: "fcstrdowncase"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcstrdowncase/"
description: "FcStrDowncase – create a lower case translation of a string"
---

<p>FcStrDowncase – create a lower case translation of a string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcChar8 * FcStrDowncase (const FcChar8 *s);</code></pre><h2>DESCRIPTION</h2>
<p>Allocates memory, copies <i>s</i>, converting upper case letters to lower case and returns the allocated buffer.</p>
