---

title: "pwd(1)"
name: "pwd"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pwd/"
description: "pwd – print name of current/working directory"
---

<p>pwd – print name of current/working directory</p> <h2>SYNOPSIS</h2>
<pre><code>pwd [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>Print the full filename of the current working directory.</p>
<dl> 
<dt><b>-L, --logical</b></dt> 
<dd>use PWD from environment, even if it contains symlinks</dd> 
<dt><b>-P, --physical</b></dt> 
<dd>resolve all symlinks</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>If no option is specified, <b>-P</b> is assumed.</p>
<p>Your shell may have its own version of pwd, which usually supersedes the version described here. Please refer to your shell's documentation for details about the options it supports.</p> <h2>AUTHOR</h2>
<p>Written by Jim Meyering.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getcwd/">getcwd</a></b>(3)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/pwd&gt; <br/> or available locally via: info '(coreutils) pwd invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
