---

title: "id(1)"
name: "id"
section: "1"
letter: "i"
url: "/docs/linux/man/1-id/"
description: "id – print real and effective user and group IDs"
---

<p>id – print real and effective user and group IDs</p> <h2>SYNOPSIS</h2>
<pre><code>id [OPTION]... [USER]...</code></pre><h2>DESCRIPTION</h2>
<p>Print user and group information for each specified USER, or (when USER omitted) for the current process.</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>ignore, for compatibility with other versions</dd> 
<dt><b>-Z, --context</b></dt> 
<dd>print only the security context of the process</dd> 
<dt><b>-g, --group</b></dt> 
<dd>print only the effective group ID</dd> 
<dt><b>-G, --groups</b></dt> 
<dd>print all group IDs</dd> 
<dt><b>-n, --name</b></dt> 
<dd>print a name instead of a number, for <b>-u</b>,-g,-G</dd> 
<dt><b>-r, --real</b></dt> 
<dd>print the real ID instead of the effective ID, with <b>-u</b>,-g,-G</dd> 
<dt><b>-u, --user</b></dt> 
<dd>print only the effective user ID</dd> 
<dt><b>-z, --zero</b></dt> 
<dd>delimit entries with NUL characters, not whitespace; not permitted in default format</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>Without any OPTION, print some useful set of identified information.</p> <h2>AUTHOR</h2>
<p>Written by Arnold Robbins and David MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/id&gt; <br/> or available locally via: info '(coreutils) id invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
