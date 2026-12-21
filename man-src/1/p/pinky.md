---

title: "pinky(1)"
name: "pinky"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pinky/"
description: "pinky – lightweight finger"
---

<p>pinky – lightweight finger</p> <h2>SYNOPSIS</h2>
<pre><code>pinky [OPTION]... [USER]...</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>-l</b></dt> 
<dd>produce long format output for the specified USERs</dd> 
<dt><b>-b</b></dt> 
<dd>omit the user's home directory and shell in long format</dd> 
<dt><b>-h</b></dt> 
<dd>omit the user's project file in long format</dd> 
<dt><b>-p</b></dt> 
<dd>omit the user's plan file in long format</dd> 
<dt><b>-s</b></dt> 
<dd>do short format output, this is the default</dd> 
<dt><b>-f</b></dt> 
<dd>omit the line of column headings in short format</dd> 
<dt><b>-w</b></dt> 
<dd>omit the user's full name in short format</dd> 
<dt><b>-i</b></dt> 
<dd>omit the user's full name and remote host in short format</dd> 
<dt><b>-q</b></dt> 
<dd>omit the user's full name, remote host and idle time in short format</dd> 
<dt><b>--lookup</b></dt> 
<dd>attempt to canonicalize hostnames via DNS</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>A lightweight 'finger' program; print user information. The utmp file will be <i>/var/run/utmp</i>.</p> <h2>AUTHOR</h2>
<p>Written by Joseph Arceneaux, David MacKenzie, and Kaveh Ghazi.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/pinky&gt; <br/> or available locally via: info '(coreutils) pinky invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
