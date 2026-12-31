---

title: "llmk(1)"
name: "llmk"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llmk/"
description: "llmk – Light LaTeX Make"
---

<p><b>llmk</b> - Light LaTeX Make</p> <h2>SYNOPSIS</h2>
<pre><code>llmk [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p><b>llmk</b> is yet another LaTeX-specific build tool. Its aim is to provide a simple way to write down workflows for processing LaTeX documents. The only requirement is the <b><a href="/docs/linux/man/1-texlua/">texlua</a></b>(1) program.</p>
<p>If one or more FILE(s) are specified, <b>llmk</b> reads the TOML fields or other supported magic comments in the files. Otherwise, it will read the special configuration file <i>llmk.toml</i> in the working directory. Then, <b>llmk</b> will execute the specified workflow to typeset the LaTeX documents.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--clean</b></dt> 
<dd>Remove the temporary files such as <b>*.aux</b> and <b>*.log</b>.</dd> 
<dt><b>-C</b>, <b>--clobber</b></dt> 
<dd>Remove all generated files including final PDFs.</dd> 
<dt><b>-d</b>CAT, <b>--debug</b>=CAT</dt> 
<dd>Activate debug output restricted to CAT.</dd> 
<dt><b>-D</b>, <b>--debug</b></dt> 
<dd>Activate all debug output (equal to &quot;--debug=all&quot;).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print this help message.</dd> 
<dt><b>-n</b>, <b>--dry-run</b></dt> 
<dd>Show what would have been executed.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress warnings and most error messages.</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>Silence messages from called programs.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print additional information (e.g., running commands).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the version number.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>Success.</dd> 
<dt>1</dt> 
<dd>General error.</dd> 
<dt>2</dt> 
<dd>Error in invoked program. The exit status of the external program is reported in an error message.</dd> 
<dt>3</dt> 
<dd>Parser error.</dd> 
<dt>4</dt> 
<dd>Type error.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to <i>https://github.com/wtsnjp/llmk/issues</i>. <br/> Source: <i>https://github.com/wtsnjp/llmk</i></p> <h2>COPYRIGHT</h2>
<p>Copyright 2018-2023 Takuto Asakura (wtsnjp). <br/> License: The MIT License <i>https://opensource.org/licenses/mit-license</i>. <br/> This is free software: you are free to change and redistribute it.</p> <h2>SEE ALSO</h2>
<p>The full documentation is maintained as a PDF manual. The command</p>
<dl> 
 
<dd> <pre>texdoc llmk</pre> </dd> 
 

</dl>
<p>should give you access to the complete manual.</p>
