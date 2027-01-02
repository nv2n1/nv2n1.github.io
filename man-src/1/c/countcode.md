---
title: "countcode(1)"
name: "countcode"
section: "1"
letter: "c"
url: "/docs/linux/man/1-countcode/"
description: "countcode – counts per known source file type the number of source lines"
---

<p>countcode – counts per known source file type the number of source lines</p> <h2>SYNOPSIS</h2>
<pre><code>countcode [-h] [-b] [-c] [-s] [-l] [-p PRINTLEVEL] [-d] [-t] [-v] [directory]</code></pre><h2>DESCRIPTION</h2>
<p><b>countcode</b> counts per known source file type the number of source lines in the files in the given directory and recursively in its subdirectories. It supports many file types. The type is recognized from the file name extension or the shebang script type. Use -s to see all supported types.</p>
<p>The following line types are counted:</p>
<p> <br/> code: pure code lines <br/> comment: pure comment lines <br/> blank: empty lines or lines containing whitespace only <br/> header: the copyright header (leading comment lines) <br/> other: all other lines</p>
<p>Unless <b>-b</b> is given, a pure code or comment line has to contain an alphanumeric character; e.g., a single } does not count as code line. It calculates the percentage of code and comment lines in the total number of lines or (if <b>-l</b> is given) in the sum of code and comment lines. Unless <b>-t</b> is given, files in test directories are counted separately. Normal output is written on stdout; verbose on stderr. Files with an unknown type are reported on stderr. Note that <b>-bt</b> should give about the same results as a tool like cloc.</p>
 <h3>positional arguments:</h3>
<dl> 
<dt>directory</dt> 
<dd>name of top directory to count source files (default is .)</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-b</b>, <b>--basic</b></dt> 
<dd>count copyright header and lines without an alphanumeric character as code/comment lines</dd> 
<dt><b>-c</b>, <b>--code</b></dt> 
<dd>only use source files containing code (e.g. no .parset)</dd> 
<dt><b>-s</b>, <b>--sum</b></dt> 
<dd>only calculate and print the sum of all file types</dd> 
<dt><b>-l</b>, <b>--limitperc</b></dt> 
<dd>limit to the nr of code and comment lines to determine percentages</dd> 
<dt><b>-p</b> PRINTLEVEL, <b>--printlevel</b> PRINTLEVEL</dt> 
<dd>first directory level to print (default 0 (=top))</dd> 
<dt><b>-d</b>, <b>--displaytypes</b></dt> 
<dd>display the currently recognized file types (full info with <b>-v</b>)</dd> 
<dt><b>-t</b>, <b>--testinclude</b></dt> 
<dd>do not count test directories separately</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print count for each source file  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written with the help of <b>help2man</b> by Benda Xu &lt;heroxbd@gentoo.org&gt;, for the Debian GNU/Linux system.</p>
