---
title: "fcstrcopyfilename(3)"
name: "fcstrcopyfilename"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcstrcopyfilename/"
description: "FcStrCopyFilename – create a complete path from a filename"
---

<p>FcStrCopyFilename – create a complete path from a filename</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcChar8 * FcStrCopyFilename (const FcChar8 *s);</code></pre><h2>DESCRIPTION</h2>
<p><b>FcStrCopyFilename</b> constructs an absolute pathname from <i>s</i>. It converts any leading '~' characters in to the value of the HOME environment variable, and any relative paths are converted to absolute paths using the current working directory. Sequences of '/' characters are converted to a single '/', and names containing the current directory '.' or parent directory '..' are correctly reconstructed. Returns NULL if '~' is the leading character and HOME is unset or disabled (see <b>FcConfigEnableHome</b>).</p>
