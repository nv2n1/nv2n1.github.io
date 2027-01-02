---
title: "hfst-xfst(1)"
name: "hfst-xfst"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-xfst/"
description: "hfst-xfst – =Compile XFST scripts or execute XFST commands interactively"
---

<p>hfst-xfst – =Compile XFST scripts or execute XFST commands interactively</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-xfst [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p>Compile XFST scripts or execute XFST commands interactively</p> <h3>Common options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version info</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print verbosely while processing</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Only print fatal erros and requested output</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>Alias of <b>--quiet</b></dd>
</dl> <h3>Xfst-specific options:</h3>
<dl> 
<dt><b>-e</b>, <b>--execute</b>=<i>CMD</i></dt> 
<dd>Execute command CMD on startup</dd>
</dl>
<p><b>-E</b>, <b>--execute-and-quit</b>=<i>CMD</i> Execute command CMD, and quit</p>
<dl> 
<dt><b>-f</b>, <b>--format</b>=<i>FMT</i></dt> 
<dd>Write result using FMT as backend format</dd> 
<dt><b>-F</b>, <b>--scriptfile</b>=<i>FILE</i></dt> 
<dd>Read commands from FILE, and quit</dd> 
<dt><b>-l</b>, <b>--startupfile</b>=<i>FILE</i></dt> 
<dd>Read commands from FILE on startup</dd> 
<dt><b>-p</b>, <b>--pipe-mode</b>[=<i>STREAM</i>]</dt> 
<dd>Control input and output streams</dd> 
<dt><b>-r</b>, <b>--no-readline</b></dt> 
<dd>Do not use readline library for input</dd> 
<dt><b>-w</b>, <b>--print-weight</b></dt> 
<dd>Print weights for each operation</dd> 
<dt><b>-R</b>, <b>--restricted-mode</b></dt> 
<dd>Allow read and write operations only in current directory, do not allow system calls</dd>
</dl>
<p>Option <b>--execute</b> can be invoked many times. If FMT is not given, OpenFst's tropical format will be used. The possible values for FMT are { foma, openfst-tropical, openfst-log, sfst }. Readline library, if enabled when configuring, is used for input by default. Input files are always treated as UTF-8.</p>
<p>STREAM can be { input, output, both }. If not given, defaults to {both}. If input file is not specified with <b>-F</b>, input is read interactively line by line from the user. If you redirect input from a file, use <b>--pipe-mode</b>=<i>input</i>. <b>--pipe-mode</b>=<i>output</i> is ignored on non-windows platforms.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt;</p>
<p>hfst-xfst home page: &lt;https://github.com/hfst/hfst/wiki/HfstXfst2Fst&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
