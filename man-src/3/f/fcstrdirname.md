---
title: "fcstrdirname(3)"
name: "fcstrdirname"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcstrdirname/"
description: "FcStrDirname – directory part of filename"
---

<p>FcStrDirname – directory part of filename</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcChar8 * FcStrDirname (const FcChar8 *file);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the directory containing <i>file</i>. This is returned in newly allocated storage which should be freed when no longer needed.</p>
