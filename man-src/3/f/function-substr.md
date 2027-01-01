---
title: "function::substr(3)"
name: "function-substr"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-substr/"
description: "function::substr – Returns a substring"
---

<p>function::substr – Returns a substring</p> <h2>SYNOPSIS</h2>
<pre><code>    substr:string(str:string,start:long,length:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>str</i></p>
<p>the string to take a substring from</p>
<p><i>start</i></p>
<p>starting position of the extracted string (first character is 0)</p>
<p><i>length</i></p>
<p>length of string to return</p> <h2>DESCRIPTION</h2>
<p>Returns the substring of the given string at the given start position with the given length (or smaller if the length of the original string is less than start + length, or length is bigger than MAXSTRINGLEN).</p> <h2>SEE ALSO0</h2>
<p><i>tapset::string</i>(3stap)</p>
