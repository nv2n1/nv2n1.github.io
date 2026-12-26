---

title: "msgexec(1)"
name: "msgexec"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msgexec/"
description: "msgexec – process translations of message catalog"
---

<p>msgexec – process translations of message catalog</p> <h2>SYNOPSIS</h2>
<pre><code>msgexec [OPTION] COMMAND
    [COMMAND-OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>Applies a command to all translations of a translation catalog. The COMMAND can be any program that reads a translation from standard input. It is invoked once for each translation. Its output becomes msgexec's output. msgexec's return code is the maximum return code across all invocations.</p>
<p>A special builtin command called '0' outputs the translation, followed by a null byte. The output of &quot;msgexec 0&quot; is suitable as input for &quot;xargs <b>-0</b>&quot;.</p> <h3>Command input:</h3>
<dl> 
<dt><b>--newline</b></dt> 
<dd>add newline at the end of input</dd>
</dl>
<p>Mandatory arguments to long options are mandatory for short options too.</p> <h3>Input file location:</h3>
<dl> 
<dt><b>-i</b>, <b>--input</b>=<i>INPUTFILE</i></dt> 
<dd>input PO file</dd> 
<dt><b>-D</b>, <b>--directory</b>=<i>DIRECTORY</i></dt> 
<dd>add DIRECTORY to list for input files search</dd>
</dl>
<p>If no input file is given or if it is -, standard input is read.</p> <h3>Input file syntax:</h3>
<dl> 
<dt><b>-P</b>, <b>--properties-input</b></dt> 
<dd>input file is in Java .properties syntax</dd> 
<dt><b>--stringtable-input</b></dt> 
<dd>input file is in NeXTstep/GNUstep .strings syntax</dd>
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
<p>The full documentation for <b>msgexec</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>msgexec</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info msgexec</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
