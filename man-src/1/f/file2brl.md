---

title: "file2brl(1)"
name: "file2brl"
section: "1"
letter: "f"
url: "/docs/linux/man/1-file2brl/"
description: "file2brl – Translate an xml or a text file into an embosser-ready braille file"
---

<p>file2brl – Translate an xml or a text file into an embosser-ready braille file</p> <h2>SYNOPSIS</h2>
<pre><code>file2brl [OPTION] [inputFile]
    [outputFile]</code></pre><h2>DESCRIPTION</h2>
<p>Translate an xml, html or a text file into an embosser-ready braille file. This includes translation into grade two, if desired, mathematical codes, etc. It also includes formatting according to a built-in style sheet which can be modified by the user.</p>
<p>If inputFile is not specified or '-' input is taken from stdin. If outputFile is not specified the output is sent to stdout.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>display version information and exit</dd> 
<dt><b>-f</b>, <b>--config-file</b></dt> 
<dd>name a configuration file that specifies how to do the translation</dd> 
<dt><b>-b</b>, <b>--backward</b></dt> 
<dd>backward translation</dd> 
<dt><b>-r</b>, <b>--reformat</b></dt> 
<dd>reformat a braille file</dd> 
<dt><b>-T</b>, <b>--text</b></dt> 
<dd>Treat as text even if xml</dd> 
<dt><b>-t</b>, <b>--html</b></dt> 
<dd>html document, not xhtml</dd> 
<dt><b>-p</b>, <b>--poorly-formatted</b></dt> 
<dd>translate a poorly formatted file</dd> 
<dt><b>-P</b>, <b>--paragraph-line</b></dt> 
<dd>treat each block of text ending in a newline as a paragraph. If there are two newline characters a blank line will be inserted before the next paragraph</dd> 
<dt><b>-C</b>, <b>--config-setting</b></dt> 
<dd>specify particular configuration settings They override any settings that are specified in a config file</dd> 
<dt><b>-w</b> <b>--writeable-path</b></dt> 
<dd>path for temp files and log file</dd> 
<dt><b>-l</b>, <b>--log-file</b></dt> 
<dd>write errors to file2brl.log instead of stderr</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by John J. Boyer.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;liblouis-liblouisxml@freelists.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2023 ViewPlus Technologies, Inc. and JJB Software, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>file2brl</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>file2brl</b> programs are properly installed at your site, the command</p>
<div><b>info liblouisutdml</b></div>
<p>should give you access to the complete manual.</p>
