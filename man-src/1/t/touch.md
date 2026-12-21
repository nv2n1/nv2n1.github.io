---

title: "touch(1)"
name: "touch"
section: "1"
letter: "t"
url: "/docs/linux/man/1-touch/"
description: "touch – create file, or change file timestamps"
---

<p>touch – create file, or change file timestamps</p> <h2>SYNOPSIS</h2>
<pre><code>touch [OPTION]... FILE...</code></pre><h2>DESCRIPTION</h2>
<p>Update the access and modification times of each FILE to the current time.</p>
<p>A FILE argument that does not exist is created empty, unless <b>-c</b> or <b>-h</b> is supplied.</p>
<p>A FILE argument string of - is handled specially and causes touch to change the times of the file associated with standard output.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>change only the access time</dd> 
<dt><b>-c, --no-create</b></dt> 
<dd>do not create any files</dd> 
<dt><b>-d, --date=STRING</b></dt> 
<dd>parse STRING and use it instead of current time</dd> 
<dt><b>-f</b></dt> 
<dd>(ignored)</dd> 
<dt><b>-h, --no-dereference</b></dt> 
<dd>affect each symbolic link instead of any referenced file; useful only on systems that can change the timestamps of a symlink</dd> 
<dt><b>-m</b></dt> 
<dd>change only the modification time</dd> 
<dt><b>-r, --reference=FILE</b></dt> 
<dd>use this file's times instead of current time</dd> 
<dt><b>-t [[CC]YY]MMDDhhmm[.ss]</b></dt> 
<dd>use specified time instead of current time, with a date-time format that differs from <b>-d</b>'s</dd> 
<dt><b>--time=WORD</b></dt> 
<dd>specify which time to change: access time (<b>-a</b>): 'access', 'atime', 'use'; modification time (<b>-m</b>): 'modify', 'mtime'</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>DATE STRING</h2>
<p>The --date=STRING is a mostly free format human readable date string such as &quot;Sun, 29 Feb 2004 16:21:42 -0800&quot; or &quot;2004-02-29 16:21:42&quot; or even &quot;next Thursday&quot;. A date string may contain items indicating calendar date, time of day, time zone, day of week, relative time, relative date, and numbers. An empty string indicates the beginning of the day. The date string format is more complex than is easily documented here but is fully described in the info documentation.</p> <h2>AUTHOR</h2>
<p>Written by Paul Rubin, Arnold Robbins, Jim Kingdon, David MacKenzie, and Randy Smith.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/touch&gt; <br/> or available locally via: info '(coreutils) touch invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
