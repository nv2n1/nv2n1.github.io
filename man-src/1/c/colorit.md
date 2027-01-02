---
title: "colorit(1)"
name: "colorit"
section: "1"
letter: "c"
url: "/docs/linux/man/1-colorit/"
description: "colorit – a script for markuping the text input"
---

<p>colorit – a script for markuping the text input</p> <h2>SYNOPSIS</h2>
<pre><code>colorit [OPTIONS] [files...]</code></pre><h2>DESCRIPTION</h2>
<p><b>colorit</b> is a script for markuping text input and sending a result to stdout. Markuping rules are described in a configuration file which is filtered by preprocessor (the default is <i>m4</i> ). The define HOME equal to your home directory is set for the preprocessor using -D option supported by both <i>m4</i> and <i>cpp.</i> This script can be used for colorizing the text by ANSI escape sequences, or making a simple text conversions and may be used for colorizing output of <i>dict</i> or other programs. In particular, log files, <i>dict,</i> <i>cc,</i> <i>make,</i> or <i>diff</i> output can easily be colorized and viewed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b> or <b>--version</b></dt> 
<dd>Shows version information.</dd> 
<dt><b>-h</b> or <b>--help</b></dt> 
<dd>Shows help information.</dd> 
<dt><b>-c</b><i> file or </i><b>--config</b><i> file</i></dt> 
<dd>Specify configuration file. The default is <i>~/.coloritrc</i> or <i>/etc/dictd/colorit.conf</i></dd> 
<dt><b>--pp</b><i> preprocessor</i></dt> 
<dd>Specify a preprocessor (- for none).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>~/.coloritrc</i></dt> 
<dd>User's <b>colorit</b> configuration file</dd> 
<dt><i>/etc/dictd/colorit.conf</i></dt> 
<dd>System <b>colorit</b> configuration file</dd>
</dl> <h2>CONFIG FILE</h2>
<p>Empty lines or lines beginning with sharp sign (`#') are ignored. All other lines have this structure: <i>command arg1 arg2 ... argN.</i> All commands are processed one-by-one for each input line. <br/> <i>args</i> strings can be surrounded by double-quote characters. <br/> Currently, only <i>mark</i> command is available having the following arguments: <i>regexp pre_string post_string</i> <br/> The <i>pre_string</i> and <i>post_string</i> are inserted at the beginning and the end of substring matched by regular expression <i>regexp</i></p> <h2>BUGS</h2>
<p>The only supported escape sequence in the strings surrounded by double quotes is \033.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-less/">less</a></b>(1), <b><a href="/docs/linux/man/1-m4/">m4</a></b>(1), <b><a href="/docs/linux/man/1-cpp/">cpp</a></b>(1), <b>dict</b>(1)</p>
