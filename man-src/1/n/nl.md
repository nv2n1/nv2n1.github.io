---

title: "nl(1)"
name: "nl"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nl/"
description: "nl – number lines of files"
---

<p>nl – number lines of files</p> <h2>SYNOPSIS</h2>
<pre><code>nl [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Write each FILE to standard output, with line numbers added.</p>
<p>With no FILE, or when FILE is -, read standard input.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-b, --body-numbering=STYLE</b></dt> 
<dd>use STYLE for numbering body lines</dd> 
<dt><b>-d, --section-delimiter=CC</b></dt> 
<dd>use CC for logical page delimiters</dd> 
<dt><b>-f, --footer-numbering=STYLE</b></dt> 
<dd>use STYLE for numbering footer lines</dd> 
<dt><b>-h, --header-numbering=STYLE</b></dt> 
<dd>use STYLE for numbering header lines</dd> 
<dt><b>-i, --line-increment=NUMBER</b></dt> 
<dd>line number increment at each line</dd> 
<dt><b>-l, --join-blank-lines=NUMBER</b></dt> 
<dd>group of NUMBER empty lines counted as one</dd> 
<dt><b>-n, --number-format=FORMAT</b></dt> 
<dd>insert line numbers according to FORMAT</dd> 
<dt><b>-p, --no-renumber</b></dt> 
<dd>do not reset line numbers for each section</dd> 
<dt><b>-s, --number-separator=STRING</b></dt> 
<dd>add STRING after (possible) line number</dd> 
<dt><b>-v, --starting-line-number=NUMBER</b></dt> 
<dd>first line number for each section</dd> 
<dt><b>-w, --number-width=NUMBER</b></dt> 
<dd>use NUMBER columns for line numbers</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>Default options are: <b>-bt</b> <b>-d</b>'\:' <b>-fn</b> <b>-hn</b> <b>-i1</b> <b>-l1</b> <b>-n</b>'rn' <b>-s</b>&lt;TAB&gt; <b>-v1</b> <b>-w6</b></p>
<p>CC are two delimiter characters used to construct logical page delimiters; a missing second character implies ':'. As a GNU extension one can specify more than two characters, and also specifying the empty string (<b>-d</b> '') disables section matching.</p>
<p>STYLE is one of:</p>
<dl> 
<dt>a</dt> 
<dd>number all lines</dd> 
<dt>t</dt> 
<dd>number only nonempty lines</dd> 
<dt>n</dt> 
<dd>number no lines</dd> 
<dt>pBRE</dt> 
<dd>number only lines that contain a match for the basic regular expression, BRE</dd>
</dl>
<p>FORMAT is one of:</p>
<dl> 
<dt>ln</dt> 
<dd>left justified, no leading zeros</dd> 
<dt>rn</dt> 
<dd>right justified, no leading zeros</dd> 
<dt>rz</dt> 
<dd>right justified, leading zeros</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Scott Bartram and David MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/nl&gt; <br/> or available locally via: info '(coreutils) nl invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
