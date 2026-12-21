---

title: "printf(1)"
name: "printf"
section: "1"
letter: "p"
url: "/docs/linux/man/1-printf/"
description: "printf – format and print data"
---

<p>printf – format and print data</p> <h2>SYNOPSIS</h2>
<pre><code>printf FORMAT [ARGUMENT]...
  
  printf OPTION</code></pre><h2>DESCRIPTION</h2>
<p>Print ARGUMENT(s) according to FORMAT, or execute according to OPTION:</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>FORMAT controls the output as in C printf. Interpreted sequences are:</p>
<dl> 
<dt>\&quot;</dt> 
<dd>double quote</dd> 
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
<dt>\NNN</dt> 
<dd>byte with octal value NNN (1 to 3 digits)</dd> 
<dt>\xHH</dt> 
<dd>byte with hexadecimal value HH (1 to 2 digits)</dd> 
<dt>\uHHHH</dt> 
<dd>Unicode (ISO/IEC 10646) character with hex value HHHH (4 digits)</dd> 
<dt>\UHHHHHHHH</dt> 
<dd>Unicode character with hex value HHHHHHHH (8 digits)</dd> 
<dt>%%</dt> 
<dd>a single %</dd> 
<dt>%b</dt> 
<dd>ARGUMENT as a string with '\' escapes interpreted, except that octal escapes should have a leading 0 like \0NNN</dd> 
<dt>%q</dt> 
<dd>ARGUMENT is printed in a format that can be reused as shell input, escaping non-printable characters with the POSIX $'' syntax</dd>
</dl>
<p>and all C format specifications ending with one of diouxXfeEgGcs, with ARGUMENTs converted to proper type first. Variable widths are handled.</p>
<p>Your shell may have its own version of printf, which usually supersedes the version described here. Please refer to your shell's documentation for details about the options it supports.</p> <h2>AUTHOR</h2>
<p>Written by David MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-printf/">printf</a></b>(3)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/printf&gt; <br/> or available locally via: info '(coreutils) printf invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
