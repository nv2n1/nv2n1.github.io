---

title: "envsubst(1)"
name: "envsubst"
section: "1"
letter: "e"
url: "/docs/linux/man/1-envsubst/"
description: "envsubst – substitutes environment variables in shell format strings"
---

<p>envsubst – substitutes environment variables in shell format strings</p> <h2>SYNOPSIS</h2>
<pre><code>envsubst [OPTION] [SHELL-FORMAT]</code></pre><h2>DESCRIPTION</h2>
<p>Substitutes the values of environment variables.</p> <h3>Operation mode:</h3>
<dl> 
<dt><b>-v</b>, <b>--variables</b></dt> 
<dd>output the variables occurring in SHELL-FORMAT</dd>
</dl> <h3>Informative output:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>In normal operation mode, standard input is copied to standard output, with references to environment variables of the form $VARIABLE or ${VARIABLE} being replaced with the corresponding values. If a SHELL-FORMAT is given, only those environment variables that are referenced in SHELL-FORMAT are substituted; otherwise all environment variables references occurring in standard input are substituted.</p>
<p>When <b>--variables</b> is used, standard input is ignored, and the output consists of the environment variables that are referenced in SHELL-FORMAT, one per line.</p> <h2>AUTHOR</h2>
<p>Written by Bruno Haible.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs in the bug tracker at &lt;https://savannah.gnu.org/projects/gettext&gt; or by email to &lt;bug-gettext@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2026 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>envsubst</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>envsubst</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info envsubst</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
