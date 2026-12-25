---

title: "red(1)"
name: "red"
section: "1"
letter: "r"
url: "/docs/linux/man/1-red/"
description: "ed – line-oriented text editor"
---

<p>ed – line-oriented text editor</p> <h2>SYNOPSIS</h2>
<pre><code>ed [options] [[+line] file]</code></pre><h2>DESCRIPTION</h2>
<p>GNU ed is a line-oriented text editor. It is used to create, display, modify and otherwise manipulate text files, both interactively and via shell scripts. A restricted version of ed, red, can only edit files in the current directory and cannot execute shell commands. Ed is the 'standard' text editor in the sense that it is the original editor for Unix, and thus widely available. For most purposes, however, it is superseded by full-screen editors.</p>
<p>The file name may be preceded by '+line', '+/RE', or '+?RE' to set the current line to the line number specified or to the first or last line matching the regular expression 'RE'.</p>
<p>Start edit by reading in 'file' if given. If 'file' begins with a '!', read output of shell command.</p>
<p>The environment variable LINES can be used to set the initial window size.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>-E</b>, <b>--extended-regexp</b></dt> 
<dd>use extended regular expressions</dd> 
<dt><b>-G</b>, <b>--traditional</b></dt> 
<dd>run in compatibility mode</dd> 
<dt><b>-l</b>, <b>--loose-exit-status</b></dt> 
<dd>exit with 0 status even if a command fails</dd> 
<dt><b>-p</b>, <b>--prompt</b>=<i>STRING</i></dt> 
<dd>use STRING as an interactive prompt</dd> 
<dt><b>-q</b>, <b>--quiet</b>, <b>--silent</b></dt> 
<dd>suppress diagnostics written to stderr</dd> 
<dt><b>-r</b>, <b>--restricted</b></dt> 
<dd>run in restricted mode</dd> 
<dt><b>-s</b>, <b>--script</b></dt> 
<dd>suppress byte counts and '!' prompt</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>be verbose; equivalent to the 'H' command</dd> 
<dt><b>--strip-trailing-cr</b></dt> 
<dd>strip carriage returns at end of text lines</dd> 
<dt><b>--unsafe-names</b></dt> 
<dd>allow control characters in file names</dd>
</dl> <h2>EXIT STATUS</h2>
<p>0 for a normal exit, 1 for environmental problems (invalid command-line options, memory exhausted, command failed, etc), 2 for problems with the input file (file not found, buffer modified, I/O errors), 3 for an internal consistency error (e.g., bug) which caused ed to panic.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-ed@gnu.org <br/> Ed home page: http://www.gnu.org/software/ed/ed.html <br/> General help using GNU software: http://www.gnu.org/gethelp</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1994 Andrew L. Moore. <br/> Copyright © 2026 Antonio Diaz Diaz. License GPLv2+: GNU GPL version 2 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>ed</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>ed</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info ed</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
