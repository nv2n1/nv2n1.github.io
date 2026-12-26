---
title: "fcstrbasename(3)"
name: "fcstrbasename"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcstrbasename/"
description: "FcStrBasename – last component of filename"
---

<p>FcStrBasename – last component of filename</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcChar8 * FcStrBasename (const FcChar8 *file);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the filename of <i>file</i> stripped of any leading directory names. This is returned in newly allocated storage which should be freed when no longer needed.</p>
