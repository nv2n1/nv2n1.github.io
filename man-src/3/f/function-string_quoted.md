---
title: "function::string_quoted(3)"
name: "function-string_quoted"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-string_quoted/"
description: "function::string_quoted – Quotes a given string"
---

<p>function::string_quoted – Quotes a given string</p> <h2>SYNOPSIS</h2>
<pre><code>    string_quoted:string(str:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>str</i></p>
<p>The kernel address to retrieve the string from</p> <h2>DESCRIPTION</h2>
<p>Returns the quoted string version of the given string, with characters where any ASCII characters that are not printable are replaced by the corresponding escape sequence in the returned string. Note that the string will be surrounded by double quotes.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::string</i>(3stap)</p>
