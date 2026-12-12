---

title: "msggrep(1)"
name: "msggrep"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msggrep/"
description: "msggrep – pattern matching on message catalog"
---

<p> msggrep &#8211; pattern matching on message catalog </p>
<h2>SYNOPSIS</h2>
<p> <code>msggrep</code> [<i>OPTION</i>] [<i>INPUTFILE</i>]</p>
<h2>DESCRIPTION</h2>
<p> Extracts all messages of a translation catalog that match a given pattern or belong to some given source files. </p>
<p> Mandatory arguments to long options are mandatory for short options too.</p>
<h3>Input file location:</h3>
<dl>
<dt>INPUTFILE</dt>
<dd> input PO file</dd>
<dt><code>-D</code>, <code>--directory</code>=<i>DIRECTORY</i></dt>
<dd> add DIRECTORY to list for input files search</dd></dl>
<p> If no input file is given or if it is -, standard input is read.</p>
<h3>Output file location:</h3>
<dl>
<dt><code>-o</code>, <code>--output-file</code>=<i>FILE</i></dt>
<dd> write output to specified file</dd></dl>
<p> The results are written to standard output if no output file is specified or if it is -.</p>
<h3>Message selection:</h3>
<dl>
<dd> [-N SOURCEFILE]&#8230; [-M DOMAINNAME]&#8230; [-J MSGCTXT-PATTERN] [-K MSGID-PATTERN] [-T MSGSTR-PATTERN] [-C COMMENT-PATTERN] [-X EXTRACTED-COMMENT-PATTERN]</dd></dl>
<p> A message is selected if it comes from one of the specified source files, or if it comes from one of the specified domains, or if <code>-J</code> is given and its context (msgctxt) matches MSGCTXT-PATTERN, or if <code>-K</code> is given and its key (msgid or msgid_plural) matches MSGID-PATTERN, or if <code>-T</code> is given and its translation (msgstr) matches MSGSTR-PATTERN, or if <code>-C</code> is given and the translator&#8217;s comment matches COMMENT-PATTERN, or if <code>-X</code> is given and the extracted comment matches EXTRACTED-COMMENT-PATTERN. </p>
<p> When more than one selection criterion is specified, the set of selected messages is the union of the selected messages of each criterion. </p>
<p> MSGCTXT-PATTERN or MSGID-PATTERN or MSGSTR-PATTERN or COMMENT-PATTERN or EXTRACTED-COMMENT-PATTERN syntax:</p>
<dl>
<dd> [-E | <code>-F]</code> [-e PATTERN | <code>-f</code> FILE]&#8230;</dd></dl>
<p> PATTERNs are basic regular expressions by default, or extended regular expressions if <code>-E</code> is given, or fixed strings if <code>-F</code> is given.</p>
<dl>
<dt><code>-N</code>, <code>--location</code>=<i>SOURCEFILE</i></dt>
<dd> select messages extracted from SOURCEFILE</dd>
<dt><code>-M</code>, <code>--domain</code>=<i>DOMAINNAME</i></dt>
<dd> select messages belonging to domain DOMAINNAME</dd>
<dt><code>-J</code>, <code>--msgctxt</code></dt>
<dd> start of patterns for the msgctxt</dd>
<dt><code>-K</code>, <code>--msgid</code></dt>
<dd> start of patterns for the msgid</dd>
<dt><code>-T</code>, <code>--msgstr</code></dt>
<dd> start of patterns for the msgstr</dd>
<dt><code>-C</code>, <code>--comment</code></dt>
<dd> start of patterns for the translator&#8217;s comment</dd>
<dt><code>-X</code>, <code>--extracted-comment</code></dt>
<dd> start of patterns for the extracted comment</dd>
<dt><code>-E</code>, <code>--extended-regexp</code></dt>
<dd> PATTERN is an extended regular expression</dd>
<dt><code>-F</code>, <code>--fixed-strings</code></dt>
<dd> PATTERN is a set of newline-separated strings</dd>
<dt><code>-e</code>, <code>--regexp</code>=<i>PATTERN</i></dt>
<dd> use PATTERN as a regular expression</dd>
<dt><code>-f</code>, <code>--file</code>=<i>FILE</i></dt>
<dd> obtain PATTERN from FILE</dd>
<dt><code>-i</code>, <code>--ignore-case</code></dt>
<dd> ignore case distinctions</dd>
<dt><code>-v</code>, <code>--invert-match</code></dt>
<dd> output only the messages that do not match any selection criterion</dd></dl>
<h3>Input file syntax:</h3>
<dl>
<dt><code>-P</code>, <code>--properties-input</code></dt>
<dd> input file is in Java .properties syntax</dd>
<dt><code>--stringtable-input</code></dt>
<dd> input file is in NeXTstep/GNUstep .strings syntax</dd></dl>
<h3>Output details:</h3>
<dl>
<dt><code>--color</code></dt>
<dd> use colors and other text attributes always</dd>
<dt><code>--color</code>=<i>WHEN</i></dt>
<dd> use colors and other text attributes if WHEN. WHEN may be &#8216;always&#8217;, &#8216;never&#8217;, &#8216;auto&#8217;, or &#8216;html&#8217;.</dd>
<dt><code>--style</code>=<i>STYLEFILE</i></dt>
<dd> specify CSS style rule file for <code>--color</code></dd>
<dt><code>--no-escape</code></dt>
<dd> do not use C escapes in output (default)</dd>
<dt><code>--escape</code></dt>
<dd> use C escapes in output, no extended chars</dd>
<dt><code>--force-po</code></dt>
<dd> write PO file even if empty</dd>
<dt><code>--indent</code></dt>
<dd> indented output style</dd>
<dt><code>--no-location</code></dt>
<dd> suppress &#8216;#: filename:line&#8217; lines</dd>
<dt><code>-n</code>, <code>--add-location</code></dt>
<dd> preserve &#8216;#: filename:line&#8217; lines (default)</dd>
<dt><code>--strict</code></dt>
<dd> strict Uniforum output style</dd>
<dt><code>-p</code>, <code>--properties-output</code></dt>
<dd> write out a Java .properties file</dd>
<dt><code>--stringtable-output</code></dt>
<dd> write out a NeXTstep/GNUstep .strings file</dd>
<dt><code>-w</code>, <code>--width</code>=<i>NUMBER</i></dt>
<dd> set output page width</dd>
<dt><code>--no-wrap</code></dt>
<dd> do not break long message lines, longer than the output page width, into several lines</dd>
<dt><code>--sort-output</code></dt>
<dd> generate sorted output</dd>
<dt><code>--sort-by-file</code></dt>
<dd> sort output by file location</dd></dl>
<h3>Informative output:</h3>
<dl>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> display this help and exit</dd>
<dt><code>-V</code>, <code>--version</code></dt>
<dd> output version information and exit</dd></dl>
<h2>AUTHOR</h2>
<p> Written by Bruno Haible.</p>
<h2>REPORTING BUGS</h2>
<p> Report bugs to &lt;bug-gnu-gettext [at] gnu.org&gt;.</p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2001-2016 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;<a rel="nofollow" href="http://gnu.org/licenses/gpl.html">http://gnu.org/licenses/gpl.html</a>&gt;<br/>
 This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
<h2>SEE ALSO</h2>
<p> The full documentation for <code>msggrep</code> is maintained as a Texinfo manual. If the <code>info</code> and <code>msggrep</code> programs are properly installed at your site, the command</p>
<dl>
<dd> <code>info msggrep</code></dd></dl>
<p> should give you access to the complete manual. </p>
