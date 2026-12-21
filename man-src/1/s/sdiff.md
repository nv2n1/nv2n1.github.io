---

title: "sdiff(1)"
name: "sdiff"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdiff/"
description: "sdiff – side-by-side merge of file differences"
---

<p>sdiff – side-by-side merge of file differences</p> <h2>SYNOPSIS</h2>
<pre><code>sdiff [OPTION]... FILE1 FILE2</code></pre><h2>DESCRIPTION</h2>
<p>Side-by-side merge of differences between FILE1 and FILE2.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>operate interactively, sending output to FILE</dd> 
<dt><b>-i</b>, <b>--ignore-case</b></dt> 
<dd>consider upper- and lower-case to be the same</dd> 
<dt><b>-E</b>, <b>--ignore-tab-expansion</b></dt> 
<dd>ignore changes due to tab expansion</dd> 
<dt><b>-Z</b>, <b>--ignore-trailing-space</b></dt> 
<dd>ignore white space at line end</dd> 
<dt><b>-b</b>, <b>--ignore-space-change</b></dt> 
<dd>ignore changes in the amount of white space</dd> 
<dt><b>-W</b>, <b>--ignore-all-space</b></dt> 
<dd>ignore all white space</dd> 
<dt><b>-B</b>, <b>--ignore-blank-lines</b></dt> 
<dd>ignore changes whose lines are all blank</dd> 
<dt><b>-I</b>, <b>--ignore-matching-lines</b>=<i>RE</i></dt> 
<dd>ignore changes all whose lines match RE</dd> 
<dt><b>--strip-trailing-cr</b></dt> 
<dd>strip trailing carriage return on input</dd> 
<dt><b>-a</b>, <b>--text</b></dt> 
<dd>treat all files as text</dd> 
<dt><b>-w</b>, <b>--width</b>=<i>NUM</i></dt> 
<dd>output at most NUM (default 130) print columns</dd> 
<dt><b>-l</b>, <b>--left-column</b></dt> 
<dd>output only the left column of common lines</dd> 
<dt><b>-s</b>, <b>--suppress-common-lines</b></dt> 
<dd>do not output common lines</dd> 
<dt><b>-t</b>, <b>--expand-tabs</b></dt> 
<dd>expand tabs to spaces in output</dd> 
<dt><b>--tabsize</b>=<i>NUM</i></dt> 
<dd>tab stops at every NUM (default 8) print columns</dd> 
<dt><b>-d</b>, <b>--minimal</b></dt> 
<dd>try hard to find a smaller set of changes</dd> 
<dt><b>-H</b>, <b>--speed-large-files</b></dt> 
<dd>assume large files, many scattered small changes</dd> 
<dt><b>--diff-program</b>=<i>PROGRAM</i></dt> 
<dd>use PROGRAM to compare files</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>If a FILE is '-', read standard input. Exit status is 0 if inputs are the same, 1 if different, 2 if trouble.</p> <h2>AUTHOR</h2>
<p>Written by Thomas Lord.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-diffutils@gnu.org <br/> GNU diffutils home page: &lt;https://www.gnu.org/software/diffutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2025 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cmp/">cmp</a></b>(1), <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1), <b><a href="/docs/linux/man/1-diff3/">diff3</a></b>(1)</p>
<p>The full documentation for <b>sdiff</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>sdiff</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info sdiff</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
