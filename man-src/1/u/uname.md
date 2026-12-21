---

title: "uname(1)"
name: "uname"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uname/"
description: "uname – print system information"
---

<p>uname – print system information</p> <h2>SYNOPSIS</h2>
<pre><code>uname [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>Print certain system information. With no OPTION, same as <b>-s</b>.</p>
<dl> 
<dt><b>-a, --all</b></dt> 
<dd>print all information, in the following order, except omit <b>-p</b> and <b>-i</b> if unknown</dd> 
<dt><b>-s, --kernel-name</b></dt> 
<dd>print the kernel name</dd> 
<dt><b>-n, --nodename</b></dt> 
<dd>print the network node hostname</dd> 
<dt><b>-r, --kernel-release</b></dt> 
<dd>print the kernel release</dd> 
<dt><b>-v, --kernel-version</b></dt> 
<dd>print the kernel version</dd> 
<dt><b>-m, --machine</b></dt> 
<dd>print the machine hardware name</dd> 
<dt><b>-p, --processor</b></dt> 
<dd>print the processor type (non-portable)</dd> 
<dt><b>-i, --hardware-platform</b></dt> 
<dd>print the hardware platform (non-portable)</dd> 
<dt><b>-o, --operating-system</b></dt> 
<dd>print the operating system</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by David MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-arch/">arch</a></b>(1), <b><a href="/docs/linux/man/2-uname/">uname</a></b>(2)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/uname&gt; <br/> or available locally via: info '(coreutils) uname invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
