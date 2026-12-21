---

title: "dirname(1)"
name: "dirname"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dirname/"
description: "dirname – strip last component from file name"
---

<p>dirname – strip last component from file name</p> <h2>SYNOPSIS</h2>
<pre><code>dirname [OPTION] NAME...</code></pre><h2>DESCRIPTION</h2>
<p>Output each NAME with its last non-slash component and trailing slashes removed; if NAME contains no /'s, output '.' (meaning the current directory).</p>
<dl> 
<dt><b>-z, --zero</b></dt> 
<dd>end each output line with NUL, not newline</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>dirname /usr/bin/</dt> 
<dd>-&gt; &quot;/usr&quot;</dd> 
<dt>dirname dir1/str dir2/str</dt> 
<dd>-&gt; &quot;dir1&quot; followed by &quot;dir2&quot;</dd> 
<dt>dirname stdio.h</dt> 
<dd>-&gt; &quot;.&quot;</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by David MacKenzie and Jim Meyering.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-basename/">basename</a></b>(1), <b><a href="/docs/linux/man/1-readlink/">readlink</a></b>(1)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/dirname&gt; <br/> or available locally via: info '(coreutils) dirname invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
