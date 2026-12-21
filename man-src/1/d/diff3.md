---

title: "diff3(1)"
name: "diff3"
section: "1"
letter: "d"
url: "/docs/linux/man/1-diff3/"
description: "diff3 – compare three files line by line"
---

<p>diff3 – compare three files line by line</p> <h2>SYNOPSIS</h2>
<pre><code>diff3 [OPTION]... MYFILE OLDFILE YOURFILE</code></pre><h2>DESCRIPTION</h2>
<p>Compare three files line by line.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-A</b>, <b>--show-all</b></dt> 
<dd>output all changes, bracketing conflicts</dd> 
<dt><b>-e</b>, <b>--ed</b></dt> 
<dd>output ed script incorporating changes from OLDFILE to YOURFILE into MYFILE</dd> 
<dt><b>-E</b>, <b>--show-overlap</b></dt> 
<dd>like <b>-e</b>, but bracket conflicts</dd> 
<dt><b>-3</b>, <b>--easy-only</b></dt> 
<dd>like <b>-e</b>, but incorporate only nonoverlapping changes</dd> 
<dt><b>-x</b>, <b>--overlap-only</b></dt> 
<dd>like <b>-e</b>, but incorporate only overlapping changes</dd> 
<dt><b>-X</b></dt> 
<dd>like <b>-x</b>, but bracket conflicts</dd> 
<dt><b>-i</b></dt> 
<dd>append 'w' and 'q' commands to ed scripts</dd> 
<dt><b>-m</b>, <b>--merge</b></dt> 
<dd>output actual merged file, according to <b>-A</b> if no other options are given</dd> 
<dt><b>-a</b>, <b>--text</b></dt> 
<dd>treat all files as text</dd> 
<dt><b>--strip-trailing-cr</b></dt> 
<dd>strip trailing carriage return on input</dd> 
<dt><b>-T</b>, <b>--initial-tab</b></dt> 
<dd>make tabs line up by prepending a tab</dd> 
<dt><b>--diff-program</b>=<i>PROGRAM</i></dt> 
<dd>use PROGRAM to compare files</dd> 
<dt><b>-L</b>, <b>--label</b>=<i>LABEL</i></dt> 
<dd>use LABEL instead of file name (can be repeated up to three times)</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>The default output format is a somewhat human-readable representation of the changes.</p>
<p>The <b>-e</b>, <b>-E</b>, <b>-x</b>, <b>-X</b> (and corresponding long) options cause an ed script to be output instead of the default.</p>
<p>Finally, the <b>-m</b> (<b>--merge</b>) option causes diff3 to do the merge internally and output the actual merged file. For unusual input, this is more robust than using ed.</p>
<p>If a FILE is '-', read standard input. Exit status is 0 if successful, 1 if conflicts, 2 if trouble.</p> <h2>AUTHOR</h2>
<p>Written by Randy Smith.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-diffutils@gnu.org <br/> GNU diffutils home page: &lt;https://www.gnu.org/software/diffutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2025 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cmp/">cmp</a></b>(1), <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1), <b><a href="/docs/linux/man/1-sdiff/">sdiff</a></b>(1)</p>
<p>The full documentation for <b>diff3</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>diff3</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info diff3</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
