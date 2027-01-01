---
title: "typog-grep(1)"
name: "typog-grep"
section: "1"
letter: "t"
url: "/docs/linux/man/1-typog-grep/"
description: "typog-grep – specialized grep for typog-inspect elements in LaTeX log files"
---

<p>typog-grep – specialized grep for typog-inspect elements in LaTeX log files</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>typog-grep</b> -a|--all|--any [<i>OPTION</i>...] <i>LOG-FILE</i>...</dt> 
 
<dt><b>typog-grep</b> [<i>OPTION</i>...] <i>REGEXP</i> <i>LOG-FILE</i>...</dt> 

</dl><p>The first form, ``discovery mode'', shows all IDs of</p><pre><code>&lt;typog-inspect id="ID" ...&gt;</code></pre><p>elements in LOG-FILE.</p><p>The second form shows the contents, LOG-DATA, of the elements</p><pre><code>&lt;typog-inspect id="ID" ...&gt;
LOG-DATA
&lt;/typog-inspect&gt;</code></pre><p>whose IDs match REGEXP in LOG-FILE.</p><p>If no LOG-FILE is given read from stdin. The filename "-" is synonymous to stdin.</p><h2>DESCRIPTION</h2>
<p><b>typog-grep</b> is a tailored post-processor for LaTeX <i>log</i> files and the &quot;typoginspect&quot; environment as provided by the LaTeX package typog. It shares more with the venerable <b>sgrep</b> &lt;https://www.cs.helsinki.fi/u/jjaakkol/sgrep.html&gt; than with POSIX <b>grep</b> &lt;https://pubs.opengroup.org/onlinepubs/9699919799/utilities/grep.html&gt;.</p>
<p>In the LaTeX source file the user brackets her text or code in a &quot;typoginspect&quot; environment:</p> <pre>\begin{typoginspect}{<i>ID</i>}
<i>TEXT-OR-CODE-TO-INVESTIGATE</i>
\end{typoginspect}
</pre> <p>where <i>ID</i> is used to identify one or more bracketed snippets. <i>ID</i> does not have to be unique. The <i>REGEXP</i> mechanism makes it easy to select groups of related <i>ID</i>s if they are named accordingly.</p>
<p>In <i>LOG-FILE</i> the result of the environment shows up, packed with tracing information, as</p> <pre>&lt;typog-inspect id=&quot;<i>ID</i>&quot; job=&quot;<i>JOB-NAME</i>&quot; line=&quot;<i>LINE-NUMBER</i>&quot; page=&quot;<i>PAGE-NUMBER</i>&quot;&gt;
<i>LOG-DATA</i>
&lt;/typog-inspect&gt;
</pre> <p>where all the capital-letter sequences are meta-variables and in particular <i>JOB-NAME</i> is the expansion of &quot;\jobname&quot;, <i>LINE-NUMBER</i> is the LaTeX source file line number of the beginning of the &quot;typoginspect&quot; environment, and <i>PAGE-NUMBER</i> is the page where the output of &quot;TEXT-OR-CODE-TO-INVESTIGATE&quot; occurs.</p>
<p><b>typog-grep</b> reveals the contents of <i>LOG-FILE</i> between &quot;&lt;typog-inspect id=&quot;<i>ID</i>&quot; ...&gt;&quot; and &quot;&lt;/typog-inspect&gt;&quot; excluding the XML-tags themselves. Access the <i>JOB-NAME</i>, <i>LINE-NUMBER</i>, and <i>PAGE-NUMBER</i> with the commandline options <b>--job-name</b>, <b>--line-number</b>, and <b>--page-number</b>. Use <b>--id</b> to show the name of the IDs that matched <i>REGEXP</i>.</p>
<p>&quot;typoginspect&quot; environments can be nested. <b>typog-grep</b> respects the nesting, i.e., if the <i>ID</i> of the nested environment does not match <i>REGEXP</i> it will not be included in the program's output.</p> <h2>OPTIONS</h2>
<p>The list of options is sorted by the names of the long options.</p>
<dl> 
<dt><b>-a</b>, <b>--all</b>, <b>--any</b></dt> 
<dd>ID-discovery mode: Discover all &quot;typog-inspect&quot; elements independent of any matching patterns and print their <i>ID</i>s. The results are printed in their order of occurrence in the <i>LOG-FILE</i>s. Pipe the output into <b>sort</b> to get alphabetically ordered <i>ID</i>s. <p>Augment with options <b>--job-name</b>, <b>--line-number</b>, <b>--log-line-number</b>, or <b>--page-number</b> for more information.</p> </dd> 
<dt><b>--color</b>, <b>colour</b> <i>WHEN</i></dt> 
<dd>Colorize specific log contents for the matching <i>ID</i>s. The argument <i>WHEN</i> determines when to apply color: &quot;always&quot;, &quot;never&quot;, or &quot;auto&quot;. The setting &quot;auto&quot; checks whether standard output has been redirected. This is the default.</dd> 
<dt><b>-C</b>, <b>--config</b> <i>KEY</i>=<i>VALUE</i>[:<i>KEY</i>=<i>VALUE</i>[:...]]</dt> 
<dd>Set one or more configuration <i>KEY</i> to <i>VALUE</i> pairs. See section &quot;CONFIGURATION&quot; for a description of all available configuration items. Use option <b>--show-config</b> to display the default configuration.</dd> 
<dt><b>--debug</b></dt> 
<dd>Turn on debug output on <i>stderr</i>.</dd> 
<dt><b>-E</b>, <b>--encoding</b> <i>ENCODING</i></dt> 
<dd>Set the <i>ENCODING</i> of <i>LOG-FILE</i> for the translation to UTF-8. The default is unset. <p>Use this option to get rid of pesky &quot;&lt;<i>HEX-DIGITS</i>&gt;&quot; escapes on UTF-8 terminals. See option <b>--show-encodings</b> for the known encodings and Encode::Supported for a summary of all encodings. See also section &quot;Some Common Encodings&quot;.</p> <p>Apply <b>iconv</b> &lt;https://pubs.opengroup.org/onlinepubs/9699919799/utilities/iconv.html&gt; (POSIX) or <b>recode</b> &lt;https://github.com/rrthomas/recode/&gt; (GNU) on <i>LOG-FILE</i> before this tool to avoid having to use option <b>--encoding</b>.</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display brief help then exit.</dd> 
<dt><b>-i</b>, <b>--[no-]id</b></dt> 
<dd>Print the actual ID-name that matched <i>REGEXP</i>. Control the appearance of the matching <i>ID</i> with configuration item &quot;id-heading&quot;.</dd> 
<dt><b>-y</b>, <b>--[no-]ignore-case</b></dt> 
<dd>Match <i>ID</i>s while ignoring case distinctions in patterns and data.</dd> 
<dt><b>-j</b>, <b>--[no-]job-name</b></dt> 
<dd>Print the &quot;\jobname&quot; that <b>latex</b> associated with the input file.</dd> 
<dt><b>-n</b>, <b>--[no-]line-number</b></dt> 
<dd>Print the line number where the &quot;typoginspect&quot; environment was encountered in the LaTeX source file.</dd> 
<dt><b>-N</b>, <b>--[no-]log-line-number</b></dt> 
<dd>Print the line number of the <i>log</i>-file where the current line was encountered.</dd> 
<dt><b>-p</b>, <b>--[no-]page-number</b></dt> 
<dd>Print page number where the contents of the &quot;typoginspect&quot; environment starts in the typeset document.</dd> 
<dt><b>-P</b>, <b>--[no-]pager</b></dt> 
<dd>Redirect output from <i>stdout</i> to the configured pager.</dd> 
<dt><b>--show-config</b></dt> 
<dd>Show the default configuration and exit.</dd> 
<dt><b>--show-encodings</b></dt> 
<dd>Show all known encodings and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version information and exit.</dd> 
<dt><b>-w</b>, <b>--[no-]word-regexp</b></dt> 
<dd>Match only whole words.</dd>
</dl> <h2>CONFIGURATION</h2>
<dl> 
<dt>&quot;id-format&quot;=<i>FORMAT</i></dt> 
<dd>Control the <i>FORMAT</i> for printing matching ids in inline-mode, where <i>FORMAT</i> is passed to Perl's &quot;printf&quot;. Default: %s:.</dd> 
<dt>&quot;id-heading&quot;=0|1</dt> 
<dd>Choose between printing the matching <i>ID</i>s with option <b>--id</b>: Inline (0) or heading before the matching data (1). Default: 0.</dd> 
<dt>&quot;id-heading-format&quot;=<i>FORMAT</i></dt> 
<dd>Control the <i>FORMAT</i> for printing matching <i>ID</i>s in heading-mode, where <i>FORMAT</i> is passed to Perl's &quot;printf&quot;. Default: &quot;--&gt; %s &lt;--&quot;.</dd> 
<dt>&quot;id-indent&quot;=<i>INDENT</i></dt> 
<dd>Indentation of nested typog-inspect tags. Only used in ``discovery mode'' (first form), i.e., if <b>--all</b> is active. Default: 8.</dd> 
<dt>&quot;id-max-length&quot;=<i>MAXIMUM-LENGTH</i></dt> 
<dd>Set the maximum length of a matching <i>ID</i> for printing. It a matching <i>ID</i> exceeds this length it will be truncated and the last three characters (short of <i>MAXIMUM-LENGTH</i>) will be replaced by dots. Default: 40.</dd> 
<dt>&quot;line-number-format&quot;=<i>FORMAT</i></dt> 
<dd>Control the <i>FORMAT</i> for printing TeX source line numbers, where <i>FORMAT</i> is passed to Perl's &quot;printf&quot;. Default: %5d.</dd> 
<dt>&quot;log-line-number-format&quot;=<i>FORMAT</i></dt> 
<dd>Control the <i>FORMAT</i> for printing log line numbers, where <i>FORMAT</i> is passed to Perl's &quot;printf&quot;. Default: %6d.</dd> 
<dt>&quot;page-number-format&quot;=<i>FORMAT</i></dt> 
<dd>Control the <i>FORMAT</i> for printing page numbers, where <i>FORMAT</i> is passed to Perl's &quot;printf&quot;. Default: &quot;[%3d]&quot;.</dd> 
<dt>&quot;pager&quot;=<i>PAGER</i></dt> 
<dd>Name of pager application to pipe output into if run with option <b>--pager</b>. Default: &quot;less&quot;.</dd> 
<dt>&quot;pager-flags&quot;=<i>FLAGS</i></dt> 
<dd>Pass <i>FLAGS</i> to <i>PAGER</i>. Default: &quot;--quit-if-one-screen&quot;.</dd> 
<dt>Color Configuration</dt> 
<dd>For the syntax of the color specifications consult the manual page of Term::ANSIColor(pm).</dd>
</dl> <dl> 
<dt>&quot;file-header-color&quot;</dt> 
<dd>Color of the filename header.</dd> 
<dt>&quot;fill-state-color&quot;</dt> 
<dd>Color of the messages that report ``Underfull hbox'' or ``Overfull hbox''.</dd> 
<dt>&quot;first-vbox-color&quot;</dt> 
<dd>Color of the first vbox on a page.</dd> 
<dt>&quot;font-spec-color&quot;</dt> 
<dd>Color of font specifications.</dd> 
<dt>&quot;horizontal-break-candidate-color&quot;</dt> 
<dd>Color of lines with horizontal-breakpoint candidates &quot;@&quot;.</dd> 
<dt>&quot;horizontal-breakpoint-color&quot;</dt> 
<dd>Color of lines with horizontal breakpoints &quot;@@&quot;.</dd> 
<dt>&quot;id-color&quot;</dt> 
<dd>Color of matching <i>ID</i>s when printed inline.</dd> 
<dt>&quot;id-heading-color&quot;</dt> 
<dd>Color of matching <i>ID</i>s when printed in heading form.</dd> 
<dt>&quot;line-break-pass-color&quot;</dt> 
<dd>Color of the lines showing which pass (e.g., @firstpass) of the line-breaking algorithm is active.</dd> 
<dt>&quot;line-number-color&quot;</dt> 
<dd>Color of TeX-source-file line numbers.</dd> 
<dt>&quot;log-line-number-color&quot;</dt> 
<dd>Color of log-file line numbers.</dd> 
<dt>&quot;math-color&quot;</dt> 
<dd>Color used for math expressions including their font specs.</dd> 
<dt>&quot;page-number-color&quot;</dt> 
<dd>Color of page numbers of the final output.</dd> 
<dt>&quot;tightness-color&quot;</dt> 
<dd>Color of lines with Tight/Loose hbox reports.</dd> 
<dt>&quot;vertical-breakpoint-color&quot;</dt> 
<dd>Color of possible vertical breakpoints.</dd>
</dl>  <h3>Brief summary of colors and attributes</h3>
<dl> 
<dt>Foreground Color</dt> 
<dd>&quot;black&quot;, &quot;red&quot;, &quot;green&quot;, &quot;yellow&quot;, &quot;blue&quot;, &quot;magenta&quot;, &quot;cyan&quot;, &quot;white&quot;, <p>Prefix with &quot;bright_&quot; for high-intensity or bold foreground.</p> </dd> 
<dt>Foreground Grey</dt> 
<dd>&quot;grey0&quot;, ..., &quot;grey23&quot;</dd> 
<dt>Background Color</dt> 
<dd>&quot;on_black&quot;, &quot;on_red&quot;, &quot;on_green&quot;, &quot;on_yellow&quot;, &quot;on_blue&quot;, &quot;on_magenta&quot;, &quot;on_cyan&quot;, &quot;on_white&quot; <p>Replace &quot;on_&quot; with &quot;on_bright_&quot; for high-intensity or bold background.</p> </dd> 
<dt>Background Grey</dt> 
<dd>&quot;on_grey0&quot;, ..., &quot;on_grey23&quot;</dd> 
<dt>Text Attribute</dt> 
<dd>&quot;bold&quot;, &quot;dark&quot;, &quot;italic&quot;, &quot;underline&quot;, &quot;reverse&quot;</dd>
</dl> <h3>Some Common Encodings</h3>
<p>The following list shows some encodings that are suitable for option <b>--encoding</b>.</p>
<dl> 
<dt>Latin-1, Western European</dt> 
<dd>&quot;iso-8859-1&quot;, &quot;cp850&quot;, &quot;cp860&quot;, &quot;cp1252&quot;</dd> 
<dt>Latin-2, Central European</dt> 
<dd>&quot;iso-8859-2&quot;, &quot;cp852&quot;, &quot;cp1250&quot;</dd> 
<dt>Latin-3, South European (Esperanto, Maltese)</dt> 
<dd>&quot;iso-8859-3&quot;</dd> 
<dt>Latin-4, North European (Baltics)</dt> 
<dd>&quot;iso-8859-4&quot;</dd> 
<dt>Cyrillics</dt> 
<dd>&quot;iso-8859-5&quot;, &quot;cp855&quot;, &quot;cp866&quot; (Ukrainian), &quot;cp1251&quot;</dd> 
<dt>Arabic</dt> 
<dd>&quot;iso-8859-6&quot;, &quot;cp864&quot;, &quot;cp1006&quot; (Farsi), &quot;cp1256&quot;</dd> 
<dt>Greek</dt> 
<dd>&quot;iso-8859-7&quot;, &quot;cp737&quot;, &quot;cp1253&quot;</dd> 
<dt>Hebrew</dt> 
<dd>&quot;iso-8859-8&quot;, &quot;cp862&quot;, &quot;cp1255&quot;</dd> 
<dt>Turkish</dt> 
<dd>&quot;iso-8859-9&quot;, &quot;cp857&quot;, &quot;cp1254&quot;</dd> 
<dt>Nordic</dt> 
<dd>&quot;iso-8859-10&quot;, &quot;cp865&quot;, &quot;cp861&quot; (Icelandic)</dd> 
<dt>Thai</dt> 
<dd>&quot;iso-8859-11&quot;, &quot;cp874&quot;</dd> 
<dt>Baltic</dt> 
<dd>&quot;iso-8859-13&quot;, &quot;cp775&quot;, &quot;cp1257&quot;</dd> 
<dt>Celtic</dt> 
<dd>&quot;iso-8859-14&quot;</dd> 
<dt>Latin-9 (sometimes called Latin0)</dt> 
<dd>&quot;iso-8859-15&quot;</dd> 
<dt>Latin-10</dt> 
<dd>&quot;iso-8859-16&quot;</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status is 0 if at least one <i>ID</i> matched <i>REGEXP</i>, 1 if no <i>ID</i> matched <i>REGEXP</i>, and 2 if an error occurred.</p> <h2>CAVEATS</h2>
<p>The end tag &quot;&lt;/typog-inspect&gt;&quot; sometimes gets placed too early in the output and the trace <i>seems</i> truncated. However, LaTeX reliably logs the requested the trace information, but the write operations for trace data and the code which is used to print the end tag are not synchronized.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-grep/">grep</a></b>(1), <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3), <b>Encode::Supported</b>(pm), <b>Term::ANSIColor</b>(pm)</p>
