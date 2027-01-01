---
title: "function::text_strn(3)"
name: "function-text_strn"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-text_strn/"
description: "function::text_strn – Escape any non-printable chars in a string"
---

<p>function::text_strn – Escape any non-printable chars in a string</p> <h2>SYNOPSIS</h2>
<pre><code>    text_strn:string(input:string,len:long,quoted:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>input</i></p>
<p>the string to escape</p>
<p><i>len</i></p>
<p>maximum length of string to return (0 implies MAXSTRINGLEN)</p>
<p><i>quoted</i></p>
<p>put double quotes around the string. If input string is truncated it will have “...” after the second quote</p> <h2>DESCRIPTION</h2>
<p>This function accepts a string of designated length, and any ASCII characters that are not printable are replaced by the corresponding escape sequence in the returned string.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::string</i>(3stap)</p>
