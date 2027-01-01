---
title: "function::user_string_quoted_utf32(3)"
name: "function-user_string_quoted_utf32"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-user_string_quoted_utf32/"
description: "function::user_string_quoted_utf32 – Quote given user UTF-32 string."
---

<p>function::user_string_quoted_utf32 – Quote given user UTF-32 string.</p> <h2>SYNOPSIS</h2>
<pre><code>    user_string_quoted_utf32:string(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>The user address to retrieve the string from</p> <h2>DESCRIPTION</h2>
<p>This function combines quoting as per <i>string_quoted</i> and UTF-32 decoding as per <i>user_string_utf32</i>.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::uconversions</i>(3stap)</p>
