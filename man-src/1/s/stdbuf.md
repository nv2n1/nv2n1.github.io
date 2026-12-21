---

title: "stdbuf(1)"
name: "stdbuf"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stdbuf/"
description: "stdbuf – Run COMMAND, with modified buffering operations for its standard streams."
---

<p>stdbuf – Run COMMAND, with modified buffering operations for its standard streams.</p> <h2>SYNOPSIS</h2>
<pre><code>stdbuf OPTION... COMMAND</code></pre><h2>DESCRIPTION</h2>
<p>Run COMMAND, with modified buffering operations for its standard streams.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-i, --input=MODE</b></dt> 
<dd>adjust standard input stream buffering</dd> 
<dt><b>-o, --output=MODE</b></dt> 
<dd>adjust standard output stream buffering</dd> 
<dt><b>-e, --error=MODE</b></dt> 
<dd>adjust standard error stream buffering</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>If MODE is 'L' the corresponding stream will be line buffered. This option is invalid with standard input.</p>
<p>If MODE is '0' the corresponding stream will be unbuffered.</p>
<p>Otherwise MODE is a number which may be followed by one of the following: KB 1000, K 1024, MB 1000*1000, M 1024*1024, and so on for G,T,P,E,Z,Y,R,Q. Binary prefixes can be used, too: KiB=K, MiB=M, and so on. In this case the corresponding stream will be fully buffered with the buffer size set to MODE bytes.</p>
<p>NOTE: If COMMAND adjusts the buffering of its standard streams ('tee' does for example) then that will override corresponding changes by 'stdbuf'. Also some filters (like 'dd' and 'cat' etc.) don't use streams for I/O, and are thus unaffected by 'stdbuf' settings.</p> <h3>Exit status:</h3>
<dl> 
<dt>125</dt> 
<dd>if the stdbuf command itself fails</dd> 
<dt>126</dt> 
<dd>if COMMAND is found but cannot be invoked</dd> 
<dt>127</dt> 
<dd>if COMMAND cannot be found</dd> 
<dt>-</dt> 
<dd>the exit status of COMMAND otherwise</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>tail -f access.log | stdbuf -oL cut -d ' ' -f1 | uniq</b> <br/> This will immediately display unique entries from access.log</p> <h2>BUGS</h2>
<p>On GLIBC platforms, specifying a buffer size, i.e., using fully buffered mode will result in undefined operation.</p> <h2>AUTHOR</h2>
<p>Written by Padraig Brady.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/stdbuf&gt; <br/> or available locally via: info '(coreutils) stdbuf invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
