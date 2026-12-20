---
title: "basename(1)"
name: "basename"
section: "1"
letter: "b"
url: "/docs/linux/man/1-basename/"
description: "basename – strip directory and suffix from filenames"
---

<p>basename – strip directory and suffix from filenames</p> <h2>SYNOPSIS</h2>
<pre><code>basename NAME [SUFFIX]
  
  basename OPTION... NAME...</code></pre><h2>DESCRIPTION</h2>
<p>Print NAME with any leading directory components removed. If specified, also remove a trailing SUFFIX.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-a, --multiple</b></dt> 
<dd>support multiple arguments and treat each as a NAME</dd> 
<dt><b>-s, --suffix=SUFFIX</b></dt> 
<dd>remove a trailing SUFFIX; implies <b>-a</b></dd> 
<dt><b>-z, --zero</b></dt> 
<dd>end each output line with NUL, not newline</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>basename /usr/bin/sort</dt> 
<dd>-&gt; &quot;sort&quot;</dd> 
<dt>basename include/stdio.h .h</dt> 
<dd>-&gt; &quot;stdio&quot;</dd> 
<dt>basename -s .h include/stdio.h</dt> 
<dd>-&gt; &quot;stdio&quot;</dd> 
<dt>basename -a any/str1 any/str2</dt> 
<dd>-&gt; &quot;str1&quot; followed by &quot;str2&quot;</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by David MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dirname/">dirname</a></b>(1), <b><a href="/docs/linux/man/1-readlink/">readlink</a></b>(1)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/basename&gt; <br/> or available locally via: info '(coreutils) basename invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
