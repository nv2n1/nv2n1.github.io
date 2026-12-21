---
title: "chroot(8)"
name: "chroot"
section: "8"
letter: "c"
url: "/docs/linux/man/8-chroot/"
description: "chroot – run command or interactive shell with special root directory"
---

<p>chroot – run command or interactive shell with special root directory</p> <h2>SYNOPSIS</h2>
<pre><code>chroot [OPTION]... NEWROOT [COMMAND
    [ARG]...]</code></pre><h2>DESCRIPTION</h2>
<p>Run COMMAND with root directory set to NEWROOT.</p>
<dl> 
<dt><b>--groups=G_LIST</b></dt> 
<dd>specify supplementary groups as g1,g2,..,gN</dd> 
<dt><b>--userspec=USER:GROUP</b></dt> 
<dd>specify user and group (ID or name) to use</dd> 
<dt><b>--skip-chdir</b></dt> 
<dd>do not change working directory to '/'</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>If no command is given, run '&quot;$SHELL&quot; <b>-i</b>' (default: '/bin/sh <b>-i</b>').</p> <h3>Exit status:</h3>
<dl> 
<dt>125</dt> 
<dd>if the chroot command itself fails</dd> 
<dt>126</dt> 
<dd>if COMMAND is found but cannot be invoked</dd> 
<dt>127</dt> 
<dd>if COMMAND cannot be found</dd> 
<dt>-</dt> 
<dd>the exit status of COMMAND otherwise</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Roland McGrath.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/chroot&gt; <br/> or available locally via: info '(coreutils) chroot invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
