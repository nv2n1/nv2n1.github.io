---

title: "makeinfo(1)"
name: "makeinfo"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makeinfo/"
description: "texi2any – translate Texinfo documents"
---

<p>texi2any – translate Texinfo documents</p> <h2>SYNOPSIS</h2>
<pre><code>makeinfo [OPTION]... TEXINFO-FILE...</code></pre><h2>DESCRIPTION</h2>
<p>Translate Texinfo source documentation to various other formats, by default Info files suitable for reading online with Emacs or standalone GNU Info.</p>
<p>This program is commonly installed as both `makeinfo' and `texi2any'; the behavior is identical, and does not depend on the installed name.</p> <h3>General options:</h3>
<dl> 
<dt><b>--document-language</b>=<i>STR</i> locale to use in translating Texinfo keywords</dt> 
<dd>for the output document (default C)</dd> 
<dt><b>--error-limit</b>=<i>NUM</i></dt> 
<dd>quit after NUM errors (default 100)</dd> 
<dt><b>--force</b></dt> 
<dd>preserve output even if errors</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--no-validate</b></dt> 
<dd>suppress node cross-reference validation</dd> 
<dt><b>--no-warn</b></dt> 
<dd>suppress warnings (but not errors)</dd> 
<dt><b>--conf-dir</b>=<i>DIR</i></dt> 
<dd>search also for initialization files in DIR</dd> 
<dt><b>--init-file</b>=<i>FILE</i></dt> 
<dd>load FILE to modify the default behavior</dd> 
<dt><b>-c</b>, <b>--set-customization-variable</b> VAR=VAL</dt> 
<dd>set customization variable VAR to value VAL</dd> 
<dt><b>--trace-includes</b></dt> 
<dd>print names of included files</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>explain what is being done</dd> 
<dt><b>--version</b></dt> 
<dd>display version information and exit</dd>
</dl> <h3>Output format selection (default is to produce Info):</h3>
<dl> 
<dt><b>--docbook</b></dt> 
<dd>output Docbook XML</dd> 
<dt><b>--html</b></dt> 
<dd>output HTML</dd> 
<dt><b>--epub3</b></dt> 
<dd>output EPUB 3</dd> 
<dt><b>--latex</b></dt> 
<dd>output LaTeX</dd> 
<dt><b>--plaintext</b></dt> 
<dd>output plain text rather than Info</dd> 
<dt><b>--xml</b></dt> 
<dd>output Texinfo XML</dd> 
<dt><b>--dvi</b>, <b>--dvipdf</b>, <b>--ps</b>, <b>--pdf</b></dt> 
<dd>call texi2dvi to generate given output, after checking validity of TEXINFO-FILE</dd>
</dl> <h3>General output options:</h3>
<dl> 
<dt><b>-E</b>, <b>--macro-expand</b>=<i>FILE</i></dt> 
<dd>output macro-expanded source to FILE, ignoring any @setfilename</dd> 
<dt><b>--no-headers</b></dt> 
<dd>suppress node separators, Node: lines, and menus from Info output (thus producing plain text) or from HTML (thus producing shorter output). Also, if producing Info, write to standard output by default.</dd> 
<dt><b>--no-split</b></dt> 
<dd>suppress any splitting of the output; generate only one output file</dd> 
<dt><b>--[no-]number-sections</b></dt> 
<dd>output chapter and sectioning numbers; default is on</dd> 
<dt><b>--[no-]number-footnotes</b></dt> 
<dd>number footnotes sequentially; default is on</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>DEST</i></dt> 
<dd>output to DEST. With split output, create DEST as a directory and put the output files there. With non-split output, if DEST is already a directory or ends with a /, put the output file there. Otherwise, DEST names the output file.</dd> 
<dt><b>--disable-encoding</b></dt> 
<dd>do not output accented and special characters in Info and plain text output based on document encoding</dd> 
<dt><b>--enable-encoding</b></dt> 
<dd>override <b>--disable-encoding</b> (default)</dd>
</dl> <h3>Options for Info and plain text:</h3>
<dl> 
<dt><b>--fill-column</b>=<i>NUM</i></dt> 
<dd>break Info lines at NUM columns (default 72)</dd> 
<dt><b>--footnote-style</b>=<i>STYLE</i></dt> 
<dd>output footnotes in Info according to STYLE: `separate' to put them in their own node; `end' to put them at the end of the node, in which they are defined (this is the default)</dd> 
<dt><b>--paragraph-indent</b>=<i>VAL</i></dt> 
<dd>indent Info paragraphs by VAL spaces (default 3). If VAL is `none', do not indent; if VAL is `asis', preserve existing indentation.</dd> 
<dt><b>--split-size</b>=<i>NUM</i></dt> 
<dd>split Info files at size NUM (default 300000)</dd>
</dl> <h3>Options for HTML:</h3>
<dl> 
<dt><b>--css-include</b>=<i>FILE</i></dt> 
<dd>include FILE in HTML &lt;style&gt; output; read stdin if FILE is -</dd> 
<dt><b>--css-ref</b>=<i>URL</i></dt> 
<dd>generate CSS reference to URL</dd> 
<dt><b>--internal-links</b>=<i>FILE</i></dt> 
<dd>produce list of internal links in FILE</dd> 
<dt><b>--split</b>=<i>SPLIT</i></dt> 
<dd>split at SPLIT, where SPLIT may be `chapter', `section' or `node'</dd> 
<dt><b>--transliterate-file-names</b></dt> 
<dd>use file names in ASCII transliteration</dd> 
<dt><b>--node-files</b></dt> 
<dd>produce redirection files for nodes and anchors; default is set only if split</dd>
</dl> <h3>Options for DVI/PS/PDF:</h3>
<dl> 
<dt><b>--Xopt</b>=<i>OPT</i></dt> 
<dd>pass OPT to texi2dvi; can be repeated</dd>
</dl> <h3>Input file options:</h3>
<dl> 
<dt><b>-D</b> VAR</dt> 
<dd>define the variable VAR, as with @set</dd> 
<dt><b>-D</b> 'VAR VAL'</dt> 
<dd>define VAR to VAL (one shell argument)</dd> 
<dt><b>-I</b> DIR</dt> 
<dd>append DIR to the @include search path</dd> 
<dt><b>-P</b> DIR</dt> 
<dd>prepend DIR to the @include search path</dd> 
<dt><b>-U</b> VAR</dt> 
<dd>undefine the variable VAR, as with @clear</dd>
</dl> <h3>Conditional processing in input:</h3>
<dl> 
<dt><b>--ifdocbook</b></dt> 
<dd>process @ifdocbook and @docbook</dd> 
<dt><b>--ifhtml</b></dt> 
<dd>process @ifhtml and @html</dd> 
<dt><b>--ifinfo</b></dt> 
<dd>process @ifinfo</dd> 
<dt><b>--iflatex</b></dt> 
<dd>process @iflatex and @latex</dd> 
<dt><b>--ifplaintext</b></dt> 
<dd>process @ifplaintext</dd> 
<dt><b>--iftex</b></dt> 
<dd>process @iftex and @tex</dd> 
<dt><b>--ifxml</b></dt> 
<dd>process @ifxml and @xml</dd>
<dd>By default, an <b>--ifFORMAT</b> setting is on only when the output format is FORMAT; for example, <b>--ifhtml</b> is on when outputting HTML. Also, when <b>--ifFORMAT</b> is on, @ifnotFORMAT text is not processed.</dd> 
 
<dd>Each <b>--ifFORMAT</b> option may be prefixed with `--no-' to negate it; for example, <b>--no-ifhtml</b> means not to process @ifhtml or @html text, and to process @ifnothtml text.</dd></dl> <h2>EXAMPLES</h2>
<dl> 
<dt>makeinfo foo.texi</dt> 
<dd>write Info</dd> 
<dt>makeinfo --html foo.texi</dt> 
<dd>write HTML</dd> 
<dt>makeinfo --xml foo.texi</dt> 
<dd>write Texinfo XML</dd> 
<dt>makeinfo --docbook foo.texi</dt> 
<dd>write Docbook XML</dd> 
<dt>makeinfo --plaintext foo.texi</dt> 
<dd>write plain text to standard output</dd> 
<dt>makeinfo --pdf foo.texi</dt> 
<dd>write PDF using texi2dvi</dd> 
<dt>makeinfo --html --no-headers foo.texi</dt> 
<dd>write html without node lines, menus</dd> 
<dt>makeinfo --number-sections foo.texi</dt> 
<dd>write Info with numbered sections</dd> 
<dt>makeinfo --no-split foo.texi</dt> 
<dd>write one Info file however big</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Email bug reports to bug-texinfo@gnu.org, general questions and discussion to help-texinfo@gnu.org. <br/> Texinfo home page: https://www.gnu.org/software/texinfo/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2026 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>texi2any</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>texi2any</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info texi2any</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
