---

title: "mknod(1)"
name: "mknod"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mknod/"
description: "mknod – make block or character special files"
---

<p>mknod – make block or character special files</p> <h2>SYNOPSIS</h2>
<pre><code>mknod [OPTION]... NAME TYPE [MAJOR
    MINOR]</code></pre><h2>DESCRIPTION</h2>
<p>Create the special file NAME of the given TYPE.</p>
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
</dl>
<p>Both MAJOR and MINOR must be specified when TYPE is b, c, or u, and they must be omitted when TYPE is p. If MAJOR or MINOR begins with 0x or 0X, it is interpreted as hexadecimal; otherwise, if it begins with 0, as octal; otherwise, as decimal. TYPE may be:</p>
<dl> 
<dt>b</dt> 
<dd>create a block (buffered) special file</dd> 
<dt>c, u</dt> 
<dd>create a character (unbuffered) special file</dd> 
<dt>p</dt> 
<dd>create a FIFO</dd>
</dl>
<p>Your shell may have its own version of mknod, which usually supersedes the version described here. Please refer to your shell's documentation for details about the options it supports.</p> <h2>AUTHOR</h2>
<p>Written by David MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-mknod/">mknod</a></b>(2)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/mknod&gt; <br/> or available locally via: info '(coreutils) mknod invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
