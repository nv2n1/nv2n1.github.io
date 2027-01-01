---
title: "function::strpos(3)"
name: "function-strpos"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-strpos/"
description: "function::strpos – Returns location of a substring within another string"
---

<p>function::strpos – Returns location of a substring within another string</p> <h2>SYNOPSIS</h2>
<pre><code>    strpos:long(s1:string,s2:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>s1</i></p>
<p>string to search in</p>
<p><i>s2</i></p>
<p>substring to find</p> <h2>DESCRIPTION</h2>
<p>This function returns location of the first occurence of string <i>s2</i> within <i>s1</i>, namely the return value is 0 in case <i>s2</i> is a prefix of <i>s1</i>. If <i>s2</i> is not a substring of <i>s1</i>, then the return value is -1.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::string</i>(3stap)</p>
