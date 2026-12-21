---

title: "diff(1)"
name: "diff"
section: "1"
letter: "d"
url: "/docs/linux/man/1-diff/"
description: "diff – compare files line by line"
---

<p>diff – compare files line by line</p> <h2>SYNOPSIS</h2>
<pre><code>diff [OPTION]... FILES</code></pre><h2>DESCRIPTION</h2>
<p>Compare FILES line by line.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>--normal</b></dt> 
<dd>output a normal diff (the default)</dd> 
<dt><b>-q</b>, <b>--brief</b></dt> 
<dd>report only when files differ</dd> 
<dt><b>-s</b>, <b>--report-identical-files</b></dt> 
<dd>report when two files are the same</dd> 
<dt><b>-c</b>, <b>-C</b> NUM, <b>--context</b>[=<i>NUM</i>]</dt> 
<dd>output NUM (default 3) lines of copied context</dd> 
<dt><b>-u</b>, <b>-U</b> NUM, <b>--unified</b>[=<i>NUM</i>]</dt> 
<dd>output NUM (default 3) lines of unified context</dd> 
<dt><b>-e</b>, <b>--ed</b></dt> 
<dd>output an ed script</dd> 
<dt><b>-n</b>, <b>--rcs</b></dt> 
<dd>output an RCS format diff</dd> 
<dt><b>-y</b>, <b>--side-by-side</b></dt> 
<dd>output in two columns</dd> 
<dt><b>-W</b>, <b>--width</b>=<i>NUM</i></dt> 
<dd>output at most NUM (default 130) print columns</dd> 
<dt><b>--left-column</b></dt> 
<dd>output only the left column of common lines</dd> 
<dt><b>--suppress-common-lines</b></dt> 
<dd>do not output common lines</dd> 
<dt><b>-p</b>, <b>--show-c-function</b></dt> 
<dd>show which C function each change is in</dd> 
<dt><b>-F</b>, <b>--show-function-line</b>=<i>RE</i></dt> 
<dd>show the most recent line matching RE</dd> 
<dt><b>--label</b> LABEL</dt> 
<dd>use LABEL instead of file name and timestamp (can be repeated)</dd> 
<dt><b>-t</b>, <b>--expand-tabs</b></dt> 
<dd>expand tabs to spaces in output</dd> 
<dt><b>-T</b>, <b>--initial-tab</b></dt> 
<dd>make tabs line up by prepending a tab</dd> 
<dt><b>--tabsize</b>=<i>NUM</i></dt> 
<dd>tab stops every NUM (default 8) print columns</dd> 
<dt><b>--suppress-blank-empty</b></dt> 
<dd>suppress space or tab before empty output lines</dd> 
<dt><b>-l</b>, <b>--paginate</b></dt> 
<dd>pass output through 'pr' to paginate it</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>recursively compare any subdirectories found</dd> 
<dt><b>--no-dereference</b></dt> 
<dd>don't follow symbolic links</dd> 
<dt><b>-N</b>, <b>--new-file</b></dt> 
<dd>treat absent files as empty</dd> 
<dt><b>--unidirectional-new-file</b></dt> 
<dd>treat absent first files as empty</dd> 
<dt><b>--ignore-file-name-case</b></dt> 
<dd>ignore case when comparing file names</dd> 
<dt><b>--no-ignore-file-name-case</b></dt> 
<dd>consider case when comparing file names</dd> 
<dt><b>-x</b>, <b>--exclude</b>=<i>PAT</i></dt> 
<dd>exclude files that match PAT</dd> 
<dt><b>-X</b>, <b>--exclude-from</b>=<i>FILE</i></dt> 
<dd>exclude files that match any pattern in FILE</dd> 
<dt><b>-S</b>, <b>--starting-file</b>=<i>FILE</i></dt> 
<dd>start with FILE when comparing directories</dd> 
<dt><b>--from-file</b>=<i>FILE1</i></dt> 
<dd>compare FILE1 to all operands; FILE1 can be a directory</dd> 
<dt><b>--to-file</b>=<i>FILE2</i></dt> 
<dd>compare all operands to FILE2; FILE2 can be a directory</dd> 
<dt><b>-i</b>, <b>--ignore-case</b></dt> 
<dd>ignore case differences in file contents</dd> 
<dt><b>-E</b>, <b>--ignore-tab-expansion</b></dt> 
<dd>ignore changes due to tab expansion</dd> 
<dt><b>-Z</b>, <b>--ignore-trailing-space</b></dt> 
<dd>ignore white space at line end</dd> 
<dt><b>-b</b>, <b>--ignore-space-change</b></dt> 
<dd>ignore changes in the amount of white space</dd> 
<dt><b>-w</b>, <b>--ignore-all-space</b></dt> 
<dd>ignore all white space</dd> 
<dt><b>-B</b>, <b>--ignore-blank-lines</b></dt> 
<dd>ignore changes where lines are all blank</dd> 
<dt><b>-I</b>, <b>--ignore-matching-lines</b>=<i>RE</i></dt> 
<dd>ignore changes where all lines match RE</dd> 
<dt><b>-a</b>, <b>--text</b></dt> 
<dd>treat all files as text</dd> 
<dt><b>--strip-trailing-cr</b></dt> 
<dd>strip trailing carriage return on input</dd> 
<dt><b>-D</b>, <b>--ifdef</b>=<i>NAME</i></dt> 
<dd>output merged file with '#ifdef NAME' diffs</dd> 
<dt><b>--GTYPE-group-format</b>=<i>GFMT</i></dt> 
<dd>format GTYPE input groups with GFMT</dd> 
<dt><b>--line-format</b>=<i>LFMT</i></dt> 
<dd>format all input lines with LFMT</dd> 
<dt><b>--LTYPE-line-format</b>=<i>LFMT</i></dt> 
<dd>format LTYPE input lines with LFMT</dd>
<dd>These format options provide fine-grained control over the output</dd> 
 
<dd>of diff, generalizing <b>-D</b>/--ifdef.</dd></dl>
<dl> 
<dt>LTYPE is 'old', 'new', or 'unchanged'.</dt> 
<dd>GTYPE is LTYPE or 'changed'.</dd>
<dd>GFMT (only) may contain:</dd></dl>
<dl> 
<dt>%&lt;</dt> 
<dd>lines from FILE1</dd> 
<dt>%&gt;</dt> 
<dd>lines from FILE2</dd> 
<dt>%=</dt> 
<dd>lines common to FILE1 and FILE2</dd> 
<dt>%[-][WIDTH][.[PREC]]{doxX}LETTER</dt> 
<dd>printf-style spec for LETTER</dd>
<dd>LETTERs are as follows for new group, lower case for old group:</dd></dl>
<dl> 
<dt>F</dt> 
<dd>first line number</dd> 
<dt>L</dt> 
<dd>last line number</dd> 
<dt>N</dt> 
<dd>number of lines = L-F+1</dd> 
<dt>E</dt> 
<dd>F-1</dd> 
<dt>M</dt> 
<dd>L+1</dd> 
<dt>%(A=B?T:E)</dt> 
<dd>if A equals B then T else E</dd>
<dd>LFMT (only) may contain:</dd></dl>
<dl> 
<dt>%L</dt> 
<dd>contents of line</dd> 
<dt>%l</dt> 
<dd>contents of line, excluding any trailing newline</dd> 
<dt>%[-][WIDTH][.[PREC]]{doxX}n</dt> 
<dd>printf-style spec for input line number</dd>
<dd>Both GFMT and LFMT may contain:</dd></dl>
<dl> 
<dt>%%</dt> 
<dd>%</dd> 
<dt>%c'C'</dt> 
<dd>the single character C</dd> 
<dt>%c'\OOO'</dt> 
<dd>the character with octal code OOO</dd> 
<dt>C</dt> 
<dd>the character C (other characters represent themselves)</dd> 
<dt><b>-d</b>, <b>--minimal</b></dt> 
<dd>try hard to find a smaller set of changes</dd> 
<dt><b>--horizon-lines</b>=<i>NUM</i></dt> 
<dd>keep NUM lines of the common prefix and suffix</dd> 
<dt><b>--speed-large-files</b></dt> 
<dd>assume large files and many scattered small changes</dd> 
<dt><b>--color</b>[=<i>WHEN</i>]</dt> 
<dd>color output; WHEN is 'never', 'always', or 'auto'; plain <b>--color</b> means <b>--color=</b>'auto'</dd> 
<dt><b>--palette</b>=<i>PALETTE</i></dt> 
<dd>the colors to use when <b>--color</b> is active; PALETTE is a colon-separated list of terminfo capabilities</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>FILES are 'FILE1 FILE2' or 'DIR1 DIR2' or 'DIR FILE' or 'FILE DIR'. If <b>--from-file</b> or <b>--to-file</b> is given, there are no restrictions on FILE(s). If a FILE is '-', read standard input. Exit status is 0 if inputs are the same, 1 if different, 2 if trouble.</p> <h2>AUTHOR</h2>
<p>Written by Paul Eggert, Mike Haertel, David Hayes, Richard Stallman, and Len Tower.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-diffutils@gnu.org <br/> GNU diffutils home page: &lt;https://www.gnu.org/software/diffutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2025 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wdiff/">wdiff</a></b>(1), <b><a href="/docs/linux/man/1-cmp/">cmp</a></b>(1), <b><a href="/docs/linux/man/1-diff3/">diff3</a></b>(1), <b><a href="/docs/linux/man/1-sdiff/">sdiff</a></b>(1), <b><a href="/docs/linux/man/1-patch/">patch</a></b>(1)</p>
<p>The full documentation for <b>diff</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>diff</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info diff</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
