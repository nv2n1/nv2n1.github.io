---
title: "FcStrBuildFilename(3)"
name: "fcstrbuildfilename"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcstrbuildfilename/"
description: "FcStrBuildFilename – Concatenate strings as a file path"
---

<p>FcStrBuildFilename – Concatenate strings as a file path</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcChar8 * FcStrBuildFilename (const FcChar8 *path, ...);</code></pre><h2>DESCRIPTION</h2>
<p>Creates a filename from the given elements of strings as file paths and concatenate them with the appropriate file separator. Arguments must be null-terminated. This returns a newly-allocated memory which should be freed when no longer needed.</p>
