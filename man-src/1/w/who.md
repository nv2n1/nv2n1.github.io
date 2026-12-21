---

title: "who(1)"
name: "who"
section: "1"
letter: "w"
url: "/docs/linux/man/1-who/"
description: "who – show who is logged on"
---

<p>who – show who is logged on</p> <h2>SYNOPSIS</h2>
<pre><code>who [OPTION]... [ FILE | ARG1 ARG2 ]</code></pre><h2>DESCRIPTION</h2>
<p>Print information about users who are currently logged in.</p>
<dl> 
<dt><b>-a, --all</b></dt> 
<dd>same as <b>-b</b> <b>-d</b> <b>--login</b> <b>-p</b> <b>-r</b> <b>-t</b> <b>-T</b> <b>-u</b></dd> 
<dt><b>-b, --boot</b></dt> 
<dd>time of last system boot</dd> 
<dt><b>-d, --dead</b></dt> 
<dd>print dead processes</dd> 
<dt><b>-H, --heading</b></dt> 
<dd>print line of column headings</dd> 
<dt><b>-l, --login</b></dt> 
<dd>print system login processes</dd> 
<dt><b>--lookup</b></dt> 
<dd>attempt to canonicalize hostnames via DNS</dd> 
<dt><b>-m</b></dt> 
<dd>only hostname and user associated with standard input</dd> 
<dt><b>-p, --process</b></dt> 
<dd>print active processes spawned by init</dd> 
<dt><b>-q, --count</b></dt> 
<dd>all login names and number of users logged on</dd> 
<dt><b>-r, --runlevel</b></dt> 
<dd>print current runlevel</dd> 
<dt><b>-s, --short</b></dt> 
<dd>print only name, line, and time (default)</dd> 
<dt><b>-t, --time</b></dt> 
<dd>print last system clock change</dd> 
<dt><b>-T, -w, --mesg</b></dt> 
<dd>add user's message status as +, - or ?</dd> 
<dt><b>-u, --users</b></dt> 
<dd>list users logged in, including idle time</dd> 
<dt><b>--message</b></dt> 
<dd>same as <b>-T</b></dd> 
<dt><b>--writable</b></dt> 
<dd>same as <b>-T</b></dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>If FILE is not specified, use <i>/var/run/utmp</i>. <i>/var/log/wtmp</i> as FILE is common. If ARG1 ARG2 given, <b>-m</b> presumed: 'am i' or 'mom likes' are usual.</p> <h2>AUTHOR</h2>
<p>Written by Joseph Arceneaux, David MacKenzie, and Michael Stone.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/who&gt; <br/> or available locally via: info '(coreutils) who invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
