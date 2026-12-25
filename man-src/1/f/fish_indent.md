---

title: "fish_indent(1)"
name: "fish_indent"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fish_indent/"
description: "fish_indent – indenter and prettifier"
---

<p>fish_indent – indenter and prettifier</p> <h2>SYNOPSIS</h2>
<pre><code>fish_indent [OPTIONS] [FILE ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>fish_indent</b> is used to indent a piece of fish code. <b>fish_indent</b> reads commands from standard input or the given filenames and outputs them to standard output or a specified file (if <b>-w</b> is given).</p>
<p>The following options are available:</p> <dl> 
<dt><b>-w</b> or <b>--write</b></dt> 
<dd>Indents a specified file and immediately writes to that file.</dd> 
<dt><b>-i</b> or <b>--no-indent</b></dt> 
<dd>Do not indent commands; only reformat to one job per line.</dd> 
<dt><b>--only-indent</b></dt> 
<dd>Do not reformat, only indent each line.</dd> 
<dt><b>--only-unindent</b></dt> 
<dd>Do not reformat, only unindent each line.</dd> 
<dt><b>-c</b> or <b>--check</b></dt> 
<dd>Do not indent, only return 0 if the code is already indented as fish_indent would, the number of failed files otherwise. Also print the failed filenames if not reading from standard input.</dd> 
<dt><b>-v</b> or <b>--version</b></dt> 
<dd>Displays the current <b>fish</b> version and then exits.</dd> 
<dt><b>--ansi</b></dt> 
<dd>Colorizes the output using ANSI escape sequences using the colors defined in the environment (such as <b>fish_color_command</b> &lt;#envvar-fish_color_command&gt;).</dd> 
<dt><b>--html</b></dt> 
<dd>Outputs HTML, which supports syntax highlighting if the appropriate CSS is defined. The CSS class names are the same as the variable names, such as <b>fish_color_command</b>.</dd> 
<dt><b>--dump-parse-tree</b></dt> 
<dd>Dumps information about the parsed statements to standard error. This is likely to be of interest only to people working on the fish source code.</dd> 
<dt><b>-h</b> or <b>--help</b></dt> 
<dd>Displays help about using this command.</dd>
</dl><h2>Copyright</h2>
<p>fish-shell developers</p>
