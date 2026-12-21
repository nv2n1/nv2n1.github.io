---

title: "mkfifo(1)"
name: "mkfifo"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkfifo/"
description: "mkfifo – make FIFOs (named pipes)"
---

<p>mkfifo – make FIFOs (named pipes)</p> <h2>SYNOPSIS</h2>
<pre><code>mkfifo [OPTION]... NAME...</code></pre><h2>DESCRIPTION</h2>
<p>Create named pipes (FIFOs) with the given NAMEs.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-m, --mode=MODE</b></dt> 
<dd>set file permission bits to MODE, not a=rw - umask</dd> 
<dt><b>-Z</b></dt> 
<dd>set the SELinux security context to default type</dd> 
<dt><b>--context[=CTX]</b></dt> 
<dd>like <b>-Z</b>, or if CTX is specified then set the SELinux or SMACK security context to CTX</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by David MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mkfifo/">mkfifo</a></b>(3)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/mkfifo&gt; <br/> or available locally via: info '(coreutils) mkfifo invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
