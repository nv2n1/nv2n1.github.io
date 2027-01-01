---
title: "function::kernel_string_quoted_utf32(3)"
name: "function-kernel_string_quoted_utf32"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-kernel_string_quoted_utf32/"
description: "function::kernel_string_quoted_utf32 – Quote given UTF-32 kernel string."
---

<p>function::kernel_string_quoted_utf32 – Quote given UTF-32 kernel string.</p> <h2>SYNOPSIS</h2>
<pre><code>    kernel_string_quoted_utf32:string(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>The kernel address to retrieve the string from</p> <h2>DESCRIPTION</h2>
<p>This function combines quoting as per <i>string_quoted</i> and UTF-32 decoding as per <i>kernel_string_utf32</i>.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::conversions</i>(3stap)</p>
