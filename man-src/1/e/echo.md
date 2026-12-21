---

title: "echo(1)"
name: "echo"
section: "1"
letter: "e"
url: "/docs/linux/man/1-echo/"
description: "echo – display a line of text"
---

<p>echo – display a line of text</p> <h2>SYNOPSIS</h2>
<pre><code>echo [SHORT-OPTION]... [STRING]...
  
  echo LONG-OPTION</code></pre><h2>DESCRIPTION</h2>
<p>Echo the STRING(s) to standard output.</p>
<dl> 
<dt><b>-n</b></dt> 
<dd>do not output the trailing newline</dd> 
<dt><b>-e</b></dt> 
<dd>enable interpretation of backslash escapes</dd> 
<dt><b>-E</b></dt> 
<dd>disable interpretation of backslash escapes (default)</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>If <b>-e</b> is in effect, the following sequences are recognized:</p>
<dl> 
<dt>\\</dt> 
<dd>backslash</dd> 
<dt>\a</dt> 
<dd>alert (BEL)</dd> 
<dt>\b</dt> 
<dd>backspace</dd> 
<dt>\c</dt> 
<dd>produce no further output</dd> 
<dt>\e</dt> 
<dd>escape</dd> 
<dt>\f</dt> 
<dd>form feed</dd> 
<dt>\n</dt> 
<dd>new line</dd> 
<dt>\r</dt> 
<dd>carriage return</dd> 
<dt>\t</dt> 
<dd>horizontal tab</dd> 
<dt>\v</dt> 
<dd>vertical tab</dd> 
<dt>\0NNN</dt> 
<dd>byte with octal value NNN (1 to 3 digits)</dd> 
<dt>\xHH</dt> 
<dd>byte with hexadecimal value HH (1 to 2 digits)</dd>
</dl>
<p>Your shell may have its own version of echo, which usually supersedes the version described here. Please refer to your shell's documentation for details about the options it supports.</p>
<p>Consider using the <b><a href="/docs/linux/man/1-printf/">printf</a></b>(1) command instead, as it avoids problems when outputting option-like strings.</p> <h2>AUTHOR</h2>
<p>Written by Brian Fox and Chet Ramey.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-printf/">printf</a></b>(1)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/echo&gt; <br/> or available locally via: info '(coreutils) echo invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
