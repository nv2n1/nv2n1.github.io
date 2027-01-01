---
title: "function::stringat(3)"
name: "function-stringat"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-stringat/"
description: "function::stringat – Returns the char at a given position in the string"
---

<p>function::stringat – Returns the char at a given position in the string</p> <h2>SYNOPSIS</h2>
<pre><code>    stringat:long(str:string,pos:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>str</i></p>
<p>the string to fetch the character from</p>
<p><i>pos</i></p>
<p>the position to get the character from (first character is 0)</p> <h2>DESCRIPTION</h2>
<p>This function returns the character at a given position in the string or zero if the string doesn't have as many characters. Reports an error if pos is out of bounds.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::string</i>(3stap)</p>
