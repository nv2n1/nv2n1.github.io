---

title: "msggrep(1)"
name: "msggrep"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msggrep/"
description: "msggrep – pattern matching on message catalog"
---

<p>msggrep – pattern matching on message catalog</p> <h2>SYNOPSIS</h2>
<pre><code>msggrep [OPTION] [INPUTFILE]</code></pre><h2>DESCRIPTION</h2>
<p>Extracts all messages of a translation catalog that match a given pattern or belong to some given source files.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p> <h3>Input file location:</h3>
<dl> 
<dt>INPUTFILE</dt> 
<dd>input PO file</dd> 
<dt><b>-D</b>, <b>--directory</b>=<i>DIRECTORY</i></dt> 
<dd>add DIRECTORY to list for input files search</dd>
</dl>
<p>If no input file is given or if it is -, standard input is read.</p> <h3>Output file location:</h3>
<dl> 
<dt><b>-o</b>, <b>--output-file</b>=<i>FILE</i></dt> 
<dd>write output to specified file</dd>
</dl>
<p>The results are written to standard output if no output file is specified or if it is -.</p> <h3>Message selection:</h3>
<dl> 
 
<dd>[-N SOURCEFILE]... [-M DOMAINNAME]... [-J MSGCTXT-PATTERN] [-K MSGID-PATTERN] [-T MSGSTR-PATTERN] [-C COMMENT-PATTERN] [-X EXTRACTED-COMMENT-PATTERN] [-W WORKFLOW-FLAG] [-S STICKY-FLAG]</dd>
</dl>
<p>A message is selected if it comes from one of the specified source files, or if it comes from one of the specified domains, or if <b>-J</b> is given and its context (msgctxt) matches MSGCTXT-PATTERN, or if <b>-K</b> is given and its key (msgid or msgid_plural) matches MSGID-PATTERN, or if <b>-T</b> is given and its translation (msgstr) matches MSGSTR-PATTERN, or if <b>-C</b> is given and the translator's comment matches COMMENT-PATTERN, or if <b>-X</b> is given and the extracted comment matches EXTRACTED-COMMENT-PATTERN, or if <b>-W</b> is given and its flags contain WORKFLOW-FLAG, or if <b>-S</b> is given and its flags contain STICKY-FLAG.</p>
<p>When more than one selection criterion is specified, the set of selected messages is the union of the selected messages of each criterion.</p>
<p>MSGCTXT-PATTERN or MSGID-PATTERN or MSGSTR-PATTERN or COMMENT-PATTERN or EXTRACTED-COMMENT-PATTERN syntax:</p>
<dl> 
 
<dd>[-E | <b>-F]</b> [-e PATTERN | <b>-f</b> FILE]...</dd>
</dl>
<p>PATTERNs are basic regular expressions by default, or extended regular expressions if <b>-E</b> is given, or fixed strings if <b>-F</b> is given.</p>
<dl> 
<dt><b>-N</b>, <b>--location</b>=<i>SOURCEFILE</i></dt> 
<dd>select messages extracted from SOURCEFILE</dd> 
<dt><b>-M</b>, <b>--domain</b>=<i>DOMAINNAME</i></dt> 
<dd>select messages belonging to domain DOMAINNAME</dd> 
<dt><b>-J</b>, <b>--msgctxt</b></dt> 
<dd>start of patterns for the msgctxt</dd> 
<dt><b>-K</b>, <b>--msgid</b></dt> 
<dd>start of patterns for the msgid</dd> 
<dt><b>-T</b>, <b>--msgstr</b></dt> 
<dd>start of patterns for the msgstr</dd> 
<dt><b>-C</b>, <b>--comment</b></dt> 
<dd>start of patterns for the translator's comment</dd> 
<dt><b>-X</b>, <b>--extracted-comment</b></dt> 
<dd>start of patterns for the extracted comment</dd> 
<dt><b>-E</b>, <b>--extended-regexp</b></dt> 
<dd>PATTERN is an extended regular expression</dd> 
<dt><b>-F</b>, <b>--fixed-strings</b></dt> 
<dd>PATTERN is a set of newline-separated strings</dd> 
<dt><b>-e</b>, <b>--regexp</b>=<i>PATTERN</i></dt> 
<dd>use PATTERN as a regular expression</dd> 
<dt><b>-f</b>, <b>--file</b>=<i>FILE</i></dt> 
<dd>obtain PATTERN from FILE</dd> 
<dt><b>-i</b>, <b>--ignore-case</b></dt> 
<dd>ignore case distinctions</dd> 
<dt><b>-W</b>, <b>--workflow-flag</b>=<i>FLAG</i></dt> 
<dd>select messages with FLAG</dd> 
<dt><b>-S</b>, <b>--sticky-flag</b>=<i>FLAG</i></dt> 
<dd>select messages with FLAG</dd> 
<dt><b>-v</b>, <b>--invert-match</b></dt> 
<dd>output only the messages that do not match any selection criterion</dd>
</dl> <h3>Input file syntax:</h3>
<dl> 
<dt><b>-P</b>, <b>--properties-input</b></dt> 
<dd>input file is in Java .properties syntax</dd> 
<dt><b>--stringtable-input</b></dt> 
<dd>input file is in NeXTstep/GNUstep .strings syntax</dd>
</dl> <h3>Output details:</h3>
<dl> 
<dt><b>--color</b></dt> 
<dd>use colors and other text attributes always</dd> 
<dt><b>--color</b>=<i>WHEN</i></dt> 
<dd>use colors and other text attributes if WHEN. WHEN may be 'always', 'never', 'auto', or 'html'.</dd> 
<dt><b>--style</b>=<i>STYLEFILE</i></dt> 
<dd>specify CSS style rule file for <b>--color</b></dd> 
<dt><b>--no-escape</b></dt> 
<dd>do not use C escapes in output (default)</dd> 
<dt><b>--escape</b></dt> 
<dd>use C escapes in output, no extended chars</dd> 
<dt><b>--force-po</b></dt> 
<dd>write PO file even if empty</dd> 
<dt><b>--indent</b></dt> 
<dd>indented output style</dd> 
<dt><b>--no-location</b></dt> 
<dd>suppress '#: filename:line' lines</dd> 
<dt><b>-n</b>, <b>--add-location</b></dt> 
<dd>preserve '#: filename:line' lines (default)</dd> 
<dt><b>--strict</b></dt> 
<dd>strict Uniforum output style</dd> 
<dt><b>-p</b>, <b>--properties-output</b></dt> 
<dd>write out a Java .properties file</dd> 
<dt><b>--stringtable-output</b></dt> 
<dd>write out a NeXTstep/GNUstep .strings file</dd> 
<dt><b>-w</b>, <b>--width</b>=<i>NUMBER</i></dt> 
<dd>set output page width</dd> 
<dt><b>--no-wrap</b></dt> 
<dd>do not break long message lines, longer than the output page width, into several lines</dd> 
<dt><b>--sort-output</b></dt> 
<dd>generate sorted output</dd> 
<dt><b>--sort-by-file</b></dt> 
<dd>sort output by file location</dd>
</dl> <h3>Informative output:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Bruno Haible.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs in the bug tracker at &lt;https://savannah.gnu.org/projects/gettext&gt; or by email to &lt;bug-gettext@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>msggrep</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>msggrep</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info msggrep</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
