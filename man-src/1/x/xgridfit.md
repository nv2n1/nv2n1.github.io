---

title: "xgridfit(1)"
name: "xgridfit"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xgridfit/"
description: "xgridfit – a program for gridfitting, or \"hinting,\" TrueType fonts"
---

<p><b>xgridfit</b> - a program for gridfitting, or &quot;hinting,&quot; TrueType fonts</p> <h2>SYNOPSIS</h2>
<pre><code>xgridfit [options] file.{xgf or xml}...</code></pre><h2>DESCRIPTION</h2>
<p><b>Xgridfit</b> is a simple program that implements an XML-based language for gridfitting, or &quot;hinting,&quot; TrueType fonts. It compiles an XML source file into tables and instructions that relate to the gridfitting of glyphs. <b>Xgridfit</b> does not insert these elements into a font itself, but rather relies on FontForge, the Open Source font editor, to do this.</p>
<p>For each input file specified on the command line, the <b>xgridfit</b> command generates a script named <i>file.py.</i> You may run this script in <i>FontForge</i> thus:</p>
<p> <br/> $ fontforge -script file.py</p>
<p>Alternatively, you can skip generation of a script file and execute the script (the FontForge Python bindings are required for this):</p>
<p> <br/> $ xgridfit --execute file.xgf</p>
<p>For more information about <b>Xgridfit,</b> point your browser to <i>file:///usr/share/doc/xgridfit/html/index.html</i> or <i>http://xgridfit.sourceforge.net</i></p> <h2>OPTIONS</h2>
<p>Note that many of these options can also be specified by &quot;default&quot; elements in the program file. However, command-line options always override these defaults.</p>
<dl> 
<dt>-a value, --max-stack=value</dt> 
<dd>Size of TrueType stack (default is 256)</dd> 
<dt>-A, --auto-instr</dt> 
<dd>Auto-instruct all glyphs in the font before installing Xgridfit programming. This option has no effect except in merge-mode (option -m).</dd> 
<dt>-b value, --delta-break=value</dt> 
<dd>Delta Break value: formerly the maximum number of delta pairs that could be placed on the stack with a single push instruction. As of version 1.11 it approximates that behavior by setting -p option to twice the specified value. This option has no effect in Python mode (option -l py).</dd> 
<dt>-c yes|no, --compile-globals=yes|no</dt> 
<dd>Compile functions, control values, pre-program and maxp entries (default is &quot;yes&quot;)</dd> 
<dt>-C gray|grey|black|white, --color=gray|grey|black|white</dt> 
<dd>Use this color for rounded distances except where specified otherwise (default is &quot;gray&quot;).</dd> 
<dt>--config=file</dt> 
<dd>Read this configuration file instead of the default.</dd> 
<dt>-d, --debug-mode</dt> 
<dd>Run in debug mode. Output is <i>file.debug</i> rather than <i>file.py</i></dd> 
<dt>-D, --delete-all</dt> 
<dd>Delete all instruction-related programming and data before installing Xgridfit programming. This option has no effect except in merge-mode (option -m). Otherwise, when the output language is Python, TrueType data is deleted except when --compile-globals=no.</dd> 
<dt>-e</dt> 
<dd>Display diagnostic messages (mainly for debugging Xgridfit).</dd> 
<dt>-E, --elapsed-time</dt> 
<dd>Report the time (in seconds) used to run Xgridfit.</dd> 
<dt>-f, --execute</dt> 
<dd>Execute the generated script, and do not save it in a file. This option overrides -O, and it is incompatible with -d, -S and -z.</dd> 
<dt>-F file, --data-file=file</dt> 
<dd>In merge-mode, Xgridfit stores and reads information about the font's state. By default, this is stored in FontForge's font.persistent object, which can be stored only in an .sfd file. Use this option to store font information in a file instead.</dd> 
<dt>-g glyph+list, --glyph-select=glyph+list</dt> 
<dd>Compile only the specified glyphs, ignoring all others. The argument is a list of one or more glyph names, delimited by plus signs (&quot;+&quot;). The list must contain no spaces.</dd> 
<dt>-G yes|no, --init-graphics=yes|no</dt> 
<dd>Include or omit at the beginning of each glyph program a function call that initializes variables used to track the graphics state. The default is &quot;yes.&quot; This option can be overridden with the init-graphics attribute on any glyph element.</dd> 
<dt>-h, --help</dt> 
<dd>Display a help message and exit.</dd> 
<dt>-H yes|no, --auto-hint=yes|no</dt> 
<dd>Auto-hint all glyphs in the font before auto-instructing. This option has no effect except when auto-instructing is requested (option -A).</dd> 
<dt>-i file, --infile=file</dt> 
<dd>File to be input by generated script. Must have extension <i>.sfd</i> or <i>.ttf</i></dd> 
<dt>-l py|ff, --language=py|ff</dt> 
<dd>Whether the output of Xgridfit should be a Python script or one in the native FontForge scripting language. The default is <i>py.</i> Alternatively, set the environment variable XGRIDFIT_OUTPUT_LANG to &quot;ff&quot; or &quot;py&quot;.</dd> 
<dt>-m, --merge-mode</dt> 
<dd>Run in merge-mode. Xgridfit produces a Python script that merges Xgridfit programming with TrueType programming already present in the font.</dd> 
<dt>-o file, --outfile=file</dt> 
<dd>File to be output by generated script. Must have extension <i>.sfd</i> or <i>.ttf</i></dd> 
<dt>-O file, --output-script=file</dt> 
<dd>Name of script file to be output by Xgridfit, rather than the default, which replaces <i>.xgf</i> in the input file with <i>.py</i></dd> 
<dt>-p value, --push-break=value</dt> 
<dd>The number of values that can be pushed with a single PUSHB or PUSHW instruction. The default is 255, except when the output language is ff (-l ff); then the default is 20.</dd> 
<dt>-P yes|no, --combine-prep=yes|no</dt> 
<dd>Combine the Xgridfit pre-program with the prep table already present in the font (merge-mode only; default is yes).</dd> 
<dt>--processor=libxslt|lxml|xsltproc|saxon-6|saxon-9|xalan-j|xalan-c|4xslt</dt> 
<dd>Select a preferred XSLT processsor. Xgridfit will use this one if possible.</dd> 
<dt>-q, --quiet</dt> 
<dd>Run in quiet mode. Routine messages are suppressed.</dd> 
<dt>-s value, --max-storage=value</dt> 
<dd>Maximum places in TrueType storage area. This area is used to store variables, and also Xgridfit's own run-time data. The number must always be 24 or greater</dd> 
<dt>-S name, --output-base=name</dt> 
<dd>Save script for each glyph in a separate file named <i>name_glyph-name.py</i> - or <i>.pe</i> or <i>.debug</i></dd> 
<dt>--skip-validation</dt> 
<dd>Do not validate the Xgridfit program before compiling.</dd> 
<dt>-t value, --max-twilight=value</dt> 
<dd>Maximum number of points in Twilight zone. The default is 25, but few fonts require so many</dd> 
<dt>-T file, --temp-file=file</dt> 
<dd>Name of a temporary file in which to store result of XInclude processing: the compiler and/or validator is run against this file. If this option is used, the file is not deleted after processing; if it is not used, the file (named by Xgridfit) is deleted. This option is ignored when a temporary file is not needed.</dd> 
<dt>-v, --version</dt> 
<dd>Print version number and exit</dd> 
<dt>-V</dt> 
<dd>Validate the Xgridfit program against a schema before compiling. Compilation is performed only if validation suceeds. By default xmllint is used for validation; run xgfconfig to choose another validator.</dd> 
<dt>--validator=libxml2|lxml|jing|msv|rnv</dt> 
<dd>Select a preferred Relax NG validator. Xgridfit will use this validator if possible.</dd> 
<dt>-x, --skip-compilation</dt> 
<dd>Do not compile. Validation is performed unless suppressed.</dd> 
<dt>-X, --no-xinclude</dt> 
<dd>Assume that XInclude processing is unnecessary; do not check.</dd> 
<dt>-z file, --output-outfile-script=file</dt> 
<dd>When the -S option is present and the -o option or the &lt;outfile&gt; element has been used to make the output script save a font or FontForge source file, the output of the &lt;outfile&gt; script is saved in a separate script file. Xgridfit will supply a default name for this file, but this option lets you supply your own name.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/xml/xgridfit/lib/*.xsl</i></dt> 
<dd>All XSLT scripts of the <b>Xgridfit</b> program.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fontforge/">fontforge</a></b>(1), <b><a href="/docs/linux/man/1-xgfconfig/">xgfconfig</a></b>(1), <b><a href="/docs/linux/man/1-ttx2xgf/">ttx2xgf</a></b>(1), <b><a href="/docs/linux/man/1-xgfupdate/">xgfupdate</a></b>(1).</p> <h2>AUTHOR</h2>
<p><b>xgridfit</b> was written by Peter Baker &lt;psb6m@virginia.edu&gt;.</p>
<p>This manual page was written by Kestutis Biliunas &lt;kebil@kaunas.init.lt&gt;, for the Debian project (but may be used by others). Revised and OPTIONS section added by P. Baker.</p>
