---
title: "strgsub(3)"
name: "strgsub"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strgsub/"
description: "strgsub – substitute all occurrences of pattern with another string"
---

<p>/* Part of publib.</p><p> <br/> Copyright (c) 1994-2006 Lars Wirzenius. All rights reserved.</p>
<p> <br/> Redistribution and use in source and binary forms, with or without <br/> modification, are permitted provided that the following conditions <br/> are met:</p>
<p> <br/> 1. Redistributions of source code must retain the above copyright <br/> notice, this list of conditions and the following disclaimer.</p>
<p> <br/> 2. Redistributions in binary form must reproduce the above <br/> copyright notice, this list of conditions and the following <br/> disclaimer in the documentation and/or other materials provided <br/> with the distribution.</p>
<p> <br/> THIS SOFTWARE IS PROVIDED BY THE AUTHOR ``AS IS'' AND ANY EXPRESS <br/> OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED <br/> WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE <br/> ARE DISCLAIMED. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY <br/> DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL <br/> DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE <br/> GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS <br/> INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, <br/> WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING <br/> NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS <br/> SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE. */</p> <h2>NAME</h2>
<p>strgsub - substitute all occurrences of pattern with another string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
int strgsub(char *str, const char *pat, const char *sub, size_t max);</code></pre><h2>DESCRIPTION</h2>
<p><i>strgsub</i> finds all occurrences of the pattern <i>pat</i> in the string <i>str</i> (using a method similar to <i><a href="/docs/linux/man/3-strstr/">strstr</a></i>(3) to find the occurrences, i.e., no regular expressions), and replaces each with <i>sub</i>. If <i>pat</i> does not occur in <i>str</i>, no substitution is made. The size (including the terminating '\0') of the string after the substitutions may be at most <i>max</i> chars. If it would be larger, no substitutions are made.</p>
<p>Of course, if <i>sub</i> is an empty string, the occurrences of the pattern are deleted from the string.</p> <h2>RETURN VALUE</h2>
<p><i>strgsub</i> returns the number of substitutions made, or -1 if the result would not have fit into <i>max</i> chars.</p> <h2>EXAMPLE</h2>
<p>To substitute every &quot;foo&quot; with &quot;bar&quot; in a line, one might do the following.</p>

<pre>strgsub(line, &quot;foo&quot;, &quot;bar&quot;, strlen(line)+1);
</pre> <h2>SEE ALSO</h2>
<p>publib(3), <a href="/docs/linux/man/3-strstr/">strstr</a>(3), strsub(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
