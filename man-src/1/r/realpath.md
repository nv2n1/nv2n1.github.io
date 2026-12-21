---

title: "realpath(1)"
name: "realpath"
section: "1"
letter: "r"
url: "/docs/linux/man/1-realpath/"
description: "realpath – print the resolved path"
---

<p>realpath – print the resolved path</p> <h2>SYNOPSIS</h2>
<pre><code>realpath [OPTION]... FILE...</code></pre><h2>DESCRIPTION</h2>
<p>Print the resolved absolute file name.</p>
<dl> 
<dt><b>-E, --canonicalize</b></dt> 
<dd>all but the last component must exist (default)</dd> 
<dt><b>-e, --canonicalize-existing</b></dt> 
<dd>all components of the path must exist</dd> 
<dt><b>-m, --canonicalize-missing</b></dt> 
<dd>no path components need exist or be a directory</dd> 
<dt><b>-L, --logical</b></dt> 
<dd>resolve '..' components before symlinks</dd> 
<dt><b>-P, --physical</b></dt> 
<dd>resolve symlinks as encountered (default)</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>suppress most error messages</dd> 
<dt><b>--relative-to=DIR</b></dt> 
<dd>print the resolved path relative to DIR</dd> 
<dt><b>--relative-base=DIR</b></dt> 
<dd>print absolute paths unless paths below DIR</dd> 
<dt><b>-s, --strip, --no-symlinks</b></dt> 
<dd>don't expand symlinks</dd> 
<dt><b>-z, --zero</b></dt> 
<dd>end each output line with NUL, not newline</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Padraig Brady.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-readlink/">readlink</a></b>(1), <b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2), <b><a href="/docs/linux/man/3-realpath/">realpath</a></b>(3)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/realpath&gt; <br/> or available locally via: info '(coreutils) realpath invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
