---
title: "readfile(3)"
name: "readfile"
section: "3"
letter: "r"
url: "/docs/linux/man/3-readfile/"
description: "readfile – return the entire contents of a file as a string"
---

<p>readfile – return the entire contents of a file as a string</p> <h2>SYNOPSIS</h2>
<p>@load "readfile"</p><pre><code>result = readfile("/some/path")</code></pre><p>For making whole files be single records:</p><p>@load "readfile" BEGIN { PROCINFO["readfile"] = 1 }</p><h2>DESCRIPTION</h2>
<p>The <i>readfile</i> extension adds a single function named <b>readfile()</b>. The argument is the name of the file to read. The return value is a string containing the entire contents of the requested file.</p>
<p>Upon error, the function returns the empty string and sets <b>ERRNO</b>.</p>
<p>In addition, it adds an input parser that is activated if PROCINFO[&quot;readfile&quot;] exists. When activated, each input file is returned in its entirety as $0. RT is set to the null string.</p> <h2>EXAMPLE</h2>
<pre>@load &quot;readfile&quot;
...
contents = readfile(&quot;/path/to/file&quot;);
if (contents == &quot;&quot; &amp;&amp; ERRNO != &quot;&quot;) {
    print(&quot;problem reading file&quot;, ERRNO) &gt; &quot;/dev/stderr&quot;
    ...
}</pre> <h2>SEE ALSO</h2>
<p><i>GAWK: Effective AWK Programming</i>, <i>filefuncs</i>(3am), <i><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></i>(3am), <i>fork</i>(3am), <i>inplace</i>(3am), <i>ordchr</i>(3am), <i><a href="/docs/linux/man/3-readdir/">readdir</a></i>(3am), <i>revoutput</i>(3am), <i>rwarray</i>(3am), <i><a href="/docs/linux/man/3-time/">time</a></i>(3am).</p> <h2>AUTHOR</h2>
<p>Arnold Robbins, <b>arnold@skeeve.com</b>.</p> <h2>COPYING PERMISSIONS</h2>
<p>Copyright © 2012, 2013, 2014, 2018, Free Software Foundation, Inc.</p>
<p>Permission is granted to make and distribute verbatim copies of this manual page provided the copyright notice and this permission notice are preserved on all copies.</p>
<p>Permission is granted to copy and distribute modified versions of this manual page under the conditions for verbatim copying, provided that the entire resulting derived work is distributed under the terms of a permission notice identical to this one.</p>
<p>Permission is granted to copy and distribute translations of this manual page into another language, under the above conditions for modified versions, except that this permission notice may be stated in a translation approved by the Foundation.</p>
