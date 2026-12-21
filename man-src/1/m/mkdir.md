---

title: "mkdir(1)"
name: "mkdir"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkdir/"
description: "mkdir – make directories"
---

<p>mkdir – make directories</p> <h2>SYNOPSIS</h2>
<pre><code>mkdir [OPTION]... DIRECTORY...</code></pre><h2>DESCRIPTION</h2>
<p>Create the DIRECTORY(ies), if they do not already exist.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-m, --mode=MODE</b></dt> 
<dd>set file mode (as in chmod), not a=rwx - umask</dd> 
<dt><b>-p, --parents</b></dt> 
<dd>no error if existing, make parent directories as needed, with their file modes unaffected by any <b>-m</b> option</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>print a message for each created directory</dd> 
<dt><b>-Z</b></dt> 
<dd>set SELinux security context of each created directory to the default type</dd> 
<dt><b>--context[=CTX]</b></dt> 
<dd>like <b>-Z</b>, or if CTX is specified then set the SELinux or SMACK security context to CTX</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by David MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-mkdir/">mkdir</a></b>(2)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/mkdir&gt; <br/> or available locally via: info '(coreutils) mkdir invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
