---
title: "cli-generate(1)"
name: "cli-generate"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cli-generate/"
description: "cli-generate – Generate source and documentation from CLI descriptions"
---

<p>cli-generate – Generate source and documentation from CLI descriptions</p> <h2>SYNOPSIS</h2>
<pre><code>cli-generate [ -c | -h | -m | -w ] FILENAME.cli</code></pre><h2>DESCRIPTION</h2> <h3>Operation</h3>
<p><b>cli-generate</b> reads in a CLI (command line interface) description file, parses it into its various sections, and prints out one of a set of output files. In typical usage, that output would be directed to a file and later compiled or included in other sources.</p>
<p>The CLI file (named <b>PROGRAM</b><i>.cli</i>) is divided into two parts, a header (formatted much like a standard mail header) and a series of sections. Headers and sections other than those specified below are ignored. All headers and sections are optional.</p> <h3>File Format</h3>
<pre>file = header &quot;\n&quot; *section
header = *(header-line &quot;\n&quot;)
header-line = header-field &quot;:&quot; whitespace value
whitespace = *(SPACE / TAB)
section = &quot;[&quot; name &quot;]&quot; &quot;\n&quot; lines
lines = *( line &quot;\n&quot; )</pre> <h3>Headers</h3>
<dl> 
<dt><b>Description:</b></dt> 
<dd>A one-line description of what the program does.</dd> 
<dt><b>Include:</b></dt> 
<dd>Add C statements to #include the given source file. Must be formatted as either <i>&lt;file&gt;</i> or <i>file</i></dd> 
<dt><b>Min:</b></dt> 
<dd>The minimum number of allowed non-option arguments. Defaults to 0.</dd> 
<dt><b>Max:</b></dt> 
<dd>The maximum number of allowed non-option arguments. Negative values mean unlimited. Defaults to -1.</dd> 
<dt><b>Show-Pid:</b></dt> 
<dd>Set to non-zero if the resulting program is to show its PID with every output message. Defaults to 0.</dd> 
<dt><b>Usage:</b></dt> 
<dd>A one-line description of the intended usage. Defaults to empty.</dd>
</dl> <h3>Section Names</h3>
<dl> 
<dt><b>[prefix]</b></dt> 
<dd>The text in this section is shown in the command usage before the options description.</dd> 
<dt><b>[options]</b></dt> 
<dd>The list of options this program accepts. See below for their format.</dd> 
<dt><b>[suffix]</b></dt> 
<dd>The text in this section is shown in the command usage after the options description.</dd> 
<dt><b>[description]</b></dt> 
 
<dt><b>[return value]</b></dt> 
 
<dt><b>[errors]</b></dt> 
 
<dt><b>[examples]</b></dt> 
 
<dt><b>[environment]</b></dt> 
 
<dt><b>[files]</b></dt> 
 
<dt><b>[see also]</b></dt> 
 
<dt><b>[notes]</b></dt> 
 
<dt><b>[caveats]</b></dt> 
 
<dt><b>[diagnostics]</b></dt> 
 
<dt><b>[bugs]</b></dt> 
 
<dt><b>[restrictions]</b></dt> 
 
<dt><b>[author]</b></dt> 
 
<dt><b>[history]</b></dt> 
<dd>These sections are formatted and copied into the man page in the standard order.</dd>
</dl> <h3>Options Format</h3>
<pre>options = *(option / separator)
option = option1 &quot;\n&quot; option2 &quot;\n&quot; *(line &quot;\n&quot;)
option1 = [shortopt] [longopt] type [&quot;=&quot; flag-value] variable [&quot;=&quot; init]
option2 = helpstr [&quot;=&quot; default]
separator = &quot;-- &quot; text &quot;\n&quot;
shortopt = &quot;-&quot; character
longopt = &quot;--&quot; word
type = &quot;FLAG&quot; / &quot;COUNTER&quot; / &quot;INTEGER&quot; / &quot;UINTEGER&quot; / &quot;STRING&quot; / &quot;STRINGLIST&quot; / &quot;FUNCTION&quot;</pre>
<p>If not specified, <i>flag-value</i> and <i>init</i> are <i>0</i>, and <i>default</i> is empty.</p> <h3>Formatting</h3>
<p>Except for <b>[prefix]</b>, <b>[options]</b>, and <b>[suffix]</b>, all of the sections support formatting instructions similar to that of TeXinfo (but greatly simplified).</p>
<dl> 
<dt><i>@strong{text}</i></dt> 
<dd>Use &quot;strong&quot; (bold) text.</dd> 
<dt><i>@command{text}</i></dt> 
<dd>Indicate the name of a command.</dd> 
<dt><i>@option{text}</i></dt> 
<dd>Indicate a command-line option.</dd> 
<dt><i>@emph{text}</i></dt> 
<dd>Use &quot;emphatic&quot; (italicized) text.</dd> 
<dt><i>@var{text}</i></dt> 
<dd>Indicate a metasyntactic variable.</dd> 
<dt><i>@env{text}</i></dt> 
<dd>Indicate an environment variable.</dd> 
<dt><i>@file{text}</i></dt> 
<dd>Indicate the name of a file.</dd> 
<dt><i>@code{text}</i></dt> 
<dd>Indicate text that is a literal example of a piece of a program.</dd> 
<dt><i>@samp{text}</i></dt> 
<dd>Indicate text that is a literal example of a sequence of characters.</dd> 
<dt><i>@example</i></dt> 
 
<dt><i>@end example</i></dt> 
<dd>The text between these two tags is indented.</dd> 
<dt><i>@verbatim</i></dt> 
 
<dt><i>@end verbatim</i></dt> 
<dd>Everything between these two tags is passed as-is (verbatim) to the output.</dd> 
<dt><i>@table @format</i></dt> 
 
<dt><i>@end table</i></dt> 
<dd>Mark up a two-column table, or &quot;definition list&quot;.</dd> 
<dt><i>@item paragraph</i></dt> 
<dd>Add an item to a table. The <i>@item</i> starts a paragraph that will be the actual list entry. Any subsequent paragraphs will be typeset seperately.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Output C source code.</dd> 
<dt><b>-h</b></dt> 
<dd>Output C header file.</dd> 
<dt><b>-m</b></dt> 
<dd>Output a UNIX man page.</dd> 
<dt><b>-w</b></dt> 
<dd>Output HTML (web) markup.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Here is a sample CLI file, containing many of the described elements.</p>

<pre>Min: 1
Max: 1
Usage: PATH
Description: Create a file.
Show-Pid: 0
Include: &lt;stdio.h&gt;
[prefix]
If the given PATH is a directory, it is suffixed with another name.
[description]
@program generates a new random file from a variety of sources including
@command{ls} and @command{ps} output.
If the given @option{PATH} is a directory, it is suffixed with another
name of my choosing.
[options]
-v --verbose FLAG=1 opt_verbose
-t --type STRING opt_type = &quot;type1&quot;
The type of the file to generate. = type1
Possible types for this include @option{type1} and @option{base64}.</pre> <h2>AUTHOR</h2>
<p>Bruce Guenter &lt;bruce@untroubled.org&gt;</p>
