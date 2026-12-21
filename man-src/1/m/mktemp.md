---

title: "mktemp(1)"
name: "mktemp"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mktemp/"
description: "mktemp – create a temporary file or directory"
---

<p>mktemp – create a temporary file or directory</p> <h2>SYNOPSIS</h2>
<pre><code>mktemp [OPTION]... [TEMPLATE]</code></pre><h2>DESCRIPTION</h2>
<p>Create a temporary file or directory, safely, and print its name. TEMPLATE must contain at least 3 consecutive 'X's in last component. If TEMPLATE is not specified, use tmp.XXXXXXXXXX, and <b>--tmpdir</b> is implied. Files are created u+rw, and directories u+rwx, minus umask restrictions.</p>
<dl> 
<dt><b>-d, --directory</b></dt> 
<dd>create a directory, not a file</dd> 
<dt><b>-u, --dry-run</b></dt> 
<dd>do not create anything; merely print a name (unsafe)</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>suppress diagnostics about file/dir-creation failure</dd> 
<dt><b>--suffix=SUFF</b></dt> 
<dd>append SUFF to TEMPLATE; SUFF must not contain a slash. This option is implied if TEMPLATE does not end in X</dd> 
<dt><b>-p DIR, --tmpdir[=DIR]</b></dt> 
<dd>interpret TEMPLATE relative to DIR; if DIR is not specified, use $TMPDIR if set, else <i>/tmp</i>. With this option, TEMPLATE must not be an absolute name; unlike with <b>-t</b>, TEMPLATE may contain slashes, but mktemp creates only the final component</dd> 
<dt><b>-t</b></dt> 
<dd>interpret TEMPLATE as a single file name component, relative to a directory: $TMPDIR, if set; else the directory specified via <b>-p</b>; else <i>/tmp</i> [deprecated]</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Jim Meyering and Eric Blake.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mkstemp/">mkstemp</a></b>(3), <b><a href="/docs/linux/man/3-mkdtemp/">mkdtemp</a></b>(3), <b><a href="/docs/linux/man/3-mktemp/">mktemp</a></b>(3)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/mktemp&gt; <br/> or available locally via: info '(coreutils) mktemp invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
