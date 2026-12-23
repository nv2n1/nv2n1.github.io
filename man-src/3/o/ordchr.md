---
title: "ordchr(3)"
name: "ordchr"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ordchr/"
description: "ordchr – convert characters to strings and vice versa"
---

<p>ordchr – convert characters to strings and vice versa</p> <h2>SYNOPSIS</h2>
<p>@load "ordchr"</p><pre><code>number = ord("A")
  
  string = chr(65)</code></pre><h2>DESCRIPTION</h2>
<p>The <i>ordchr</i> extension adds two functions named <b>ord()</b>. and <b>chr()</b>, as follows.</p>
<dl> 
<dt><b>ord()</b></dt> 
<dd>This function takes a string argument, and returns the numeric value of the first character in the string.</dd> 
<dt><b>chr()</b></dt> 
<dd>This function takes a numeric argument and returns a string whose first character is that represented by the number.</dd>
</dl>
<p>These functions are inspired by the Pascal language functions of the same name.</p> <h2>EXAMPLE</h2>
<pre>@load &quot;ordchr&quot;
...
printf(&quot;The numeric value of 'A' is %d\n&quot;, ord(&quot;A&quot;))
printf(&quot;The string value of 65 is %s\n&quot;, chr(65))</pre> <h2>SEE ALSO</h2>
<p><i>GAWK: Effective AWK Programming</i>, <i>filefuncs</i>(3am), <i><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></i>(3am), <i>fork</i>(3am), <i>inplace</i>(3am), <i><a href="/docs/linux/man/3-readdir/">readdir</a></i>(3am), <i>readfile</i>(3am), <i>revoutput</i>(3am), <i>rwarray</i>(3am), <i><a href="/docs/linux/man/3-time/">time</a></i>(3am).</p> <h2>AUTHOR</h2>
<p>Arnold Robbins, <b>arnold@skeeve.com</b>.</p> <h2>COPYING PERMISSIONS</h2>
<p>Copyright © 2012, 2013, 2018, Free Software Foundation, Inc.</p>
<p>Permission is granted to make and distribute verbatim copies of this manual page provided the copyright notice and this permission notice are preserved on all copies.</p>
<p>Permission is granted to copy and distribute modified versions of this manual page under the conditions for verbatim copying, provided that the entire resulting derived work is distributed under the terms of a permission notice identical to this one.</p>
<p>Permission is granted to copy and distribute translations of this manual page into another language, under the above conditions for modified versions, except that this permission notice may be stated in a translation approved by the Foundation.</p>
