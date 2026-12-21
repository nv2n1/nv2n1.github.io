---

title: "tr(1)"
name: "tr"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tr/"
description: "tr – translate or delete characters"
---

<p>tr – translate or delete characters</p> <h2>SYNOPSIS</h2>
<pre><code>tr [OPTION]... STRING1 [STRING2]</code></pre><h2>DESCRIPTION</h2>
<p>Translate, squeeze, and/or delete characters from standard input, writing to standard output. STRING1 and STRING2 specify arrays of characters ARRAY1 and ARRAY2 that control the action.</p>
<dl> 
<dt><b>-c, -C, --complement</b></dt> 
<dd>use the complement of ARRAY1</dd> 
<dt><b>-d, --delete</b></dt> 
<dd>delete characters in ARRAY1, do not translate</dd> 
<dt><b>-s, --squeeze-repeats</b></dt> 
<dd>replace each sequence of a repeated character that is listed in the last specified ARRAY, with a single occurrence of that character</dd> 
<dt><b>-t, --truncate-set1</b></dt> 
<dd>first truncate ARRAY1 to length of ARRAY2</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>ARRAYs are specified as strings of characters. Most represent themselves. Interpreted sequences are:</p>
<dl> 
<dt>\NNN</dt> 
<dd>character with octal value NNN (1 to 3 octal digits)</dd> 
<dt>\\</dt> 
<dd>backslash</dd> 
<dt>\a</dt> 
<dd>audible BEL</dd> 
<dt>\b</dt> 
<dd>backspace</dd> 
<dt>\f</dt> 
<dd>form feed</dd> 
<dt>\n</dt> 
<dd>new line</dd> 
<dt>\r</dt> 
<dd>return</dd> 
<dt>\t</dt> 
<dd>horizontal tab</dd> 
<dt>\v</dt> 
<dd>vertical tab</dd> 
<dt>CHAR1-CHAR2</dt> 
<dd>all characters from CHAR1 to CHAR2 in ascending order</dd> 
<dt>[CHAR*]</dt> 
<dd>in ARRAY2, copies of CHAR until length of ARRAY1</dd> 
<dt>[CHAR*REPEAT]</dt> 
<dd>REPEAT copies of CHAR, REPEAT octal if starting with 0</dd> 
<dt>[:alnum:]</dt> 
<dd>all letters and digits</dd> 
<dt>[:alpha:]</dt> 
<dd>all letters</dd> 
<dt>[:blank:]</dt> 
<dd>all horizontal whitespace</dd> 
<dt>[:cntrl:]</dt> 
<dd>all control characters</dd> 
<dt>[:digit:]</dt> 
<dd>all digits</dd> 
<dt>[:graph:]</dt> 
<dd>all printable characters, not including space</dd> 
<dt>[:lower:]</dt> 
<dd>all lower case letters</dd> 
<dt>[:print:]</dt> 
<dd>all printable characters, including space</dd> 
<dt>[:punct:]</dt> 
<dd>all punctuation characters</dd> 
<dt>[:space:]</dt> 
<dd>all horizontal or vertical whitespace</dd> 
<dt>[:upper:]</dt> 
<dd>all upper case letters</dd> 
<dt>[:xdigit:]</dt> 
<dd>all hexadecimal digits</dd> 
<dt>[=CHAR=]</dt> 
<dd>all characters which are equivalent to CHAR</dd>
</dl>
<p>Translation occurs if <b>-d</b> is not given and both STRING1 and STRING2 appear. <b>-t</b> is only significant when translating. ARRAY2 is extended to length of ARRAY1 by repeating its last character as necessary. Excess characters of ARRAY2 are ignored. Character classes expand in unspecified order; while translating, '[:lower:]' and '[:upper:]' may be used in pairs to specify case conversion. Squeezing occurs after translation or deletion. Arguments like '[...]' should be quoted, to avoid potential shell globbing.</p> <h2>BUGS</h2>
<p>Full support is available only for safe single-byte locales, in which every possible input byte represents a single character. The C locale is safe in GNU systems, so you can avoid this issue in the shell by running <b>LC_ALL=C tr</b> instead of plain <b>tr</b>.</p> <h2>AUTHOR</h2>
<p>Written by Jim Meyering.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/tr&gt; <br/> or available locally via: info '(coreutils) tr invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
