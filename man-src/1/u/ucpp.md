---

title: "ucpp(1)"
name: "ucpp"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ucpp/"
description: "ucpp – C preprocessor"
---

<p>ucpp – C preprocessor</p> <h2>SYNOPSIS</h2>
<pre><code>ucpp [ options ] [ file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ucpp</b> is a C preprocessor mostly compatible with ISO-C99. It is rather strict and uses only a small amount of memory. It uses standard input as primary input if no file argument is given.</p> <h2>OPTIONS</h2>
<p>There are several classes of options.</p>
<dl> 
<dt><b>Language Options</b></dt> 
 
<dt><b>-C</b></dt> 
<dd>keep comments in the output.</dd> 
<dt><b>-s</b></dt> 
<dd>if a rogue '#' is encountered, do not emit an error and keep it in the output.</dd> 
<dt><b>-l</b></dt> 
<dd>supress the emission of '#line' directives in the output.</dd> 
<dt><b>-lg</b></dt> 
<dd>convert the '#line' to the gcc-style equivalent.</dd> 
<dt><b>-CC</b></dt> 
<dd>disable C++-like comments (a '//' begins a comment, up to the end of the line). Use this option to get closer to C90 behaviour.</dd> 
<dt><b>-a, -na</b></dt> 
<dd>handle assertions (defined with #assert); <b>-a</b> also defines the standard assertions <i>#machine</i> , <i>#cpu</i> and <i>#system</i> (see <b>-e</b> to get the local definition of such assertions).</dd> 
<dt><b>-a0</b></dt> 
<dd>disable assertion support.</dd> 
<dt><b>-V</b></dt> 
<dd>disable support for macros with a variable number of arguments: in C99, a macro may be declared with <i>...</i> as the last argument; inside the replacement list, <i>__VA_ARGS__</i> is replaced with the optional extra arguments given in the call to the macro. Use this option to get closer to C90 behaviour.</dd> 
<dt><b>-u</b></dt> 
<dd>enable UTF-8 support: with this option, the source is considered as an ISO/10646 source, encoded in UTF-8. Characters represented as two bytes or more are considered as alphabetic characters, like letters, and therefore usable in identifiers. These characters hold the same syntactic value than the corresponding Universal Character Names.</dd> 
<dt><b>-X</b></dt> 
<dd>enable <b>-a, -u</b> and <b>-Y.</b> This should make <b>ucpp</b> behave closer to what is requested from a &quot;modern&quot; C preprocessor.</dd> 
<dt><b>-c90</b></dt> 
<dd>enable <b>-V</b> and <b>-CC,</b> and do not define <b>__STDC_VERSION__.</b> This should make <b>ucpp</b> mimic older C90 behaviour.</dd> 
<dt><b>-t</b></dt> 
<dd>disable trigraph support; this seems to be required for some legacy code.</dd> 
<dt><b>Warning Options</b></dt> 
 
<dt><b>-wt</b></dt> 
<dd>emit a final warning when trigraphs are encountered.</dd> 
<dt><b>-wtt</b></dt> 
<dd>emit warnings for each trigraph encountered.</dd> 
<dt><b>-wa</b></dt> 
<dd>emit annoying warnings (these are usually useless).</dd> 
<dt><b>-w0</b></dt> 
<dd>supress standard warnings.</dd> 
<dt><b>Directory Options</b></dt> 
 
<dt><b>-I</b><i>directory</i></dt> 
 
<dt><b>-I </b><i>directory</i></dt> 
<dd>add <i>directory</i> to the include path, before the standard include path.</dd> 
<dt><b>-J</b><i>directory</i></dt> 
 
<dt><b>-J </b><i>directory</i></dt> 
<dd>add <i>directory</i> to the include path, after the standard include path.</dd> 
<dt><b>-zI</b></dt> 
<dd>do not use the standard (compile-time) include path.</dd> 
<dt><b>-M</b></dt> 
<dd>emit only the names of encountered files, separated by spaces; this is intended for automatic generation of Makefile dependencies.</dd> 
<dt><b>-Ma</b></dt> 
<dd>do the same as <b>-M</b> but also for system files.</dd> 
<dt><b>-o </b><i>file</i></dt> 
<dd>direct the ouput to <i>file</i> instead of standard output.</dd> 
<dt><b>Macro Options</b></dt> 
 
<dt><b>-D</b><i>macro</i></dt> 
<dd>predefine <i>macro</i> with content <b>1.</b></dd> 
<dt><b>-D</b><i>macro=def</i></dt> 
<dd>predefine <i>macro</i> with the content <i>def.</i></dd> 
<dt><b>-U</b><i>macro</i></dt> 
<dd>undefine <i>macro.</i></dd> 
<dt><b>-Y</b></dt> 
<dd>predefine system-dependant macros.</dd> 
<dt><b>-Z</b></dt> 
<dd>do not predefine special macros such as <b>__TIME__.</b></dd> 
<dt><b>-A</b><i>foo(bar)</i></dt> 
<dd>add <i>foo(bar)</i> to the list of assertions.</dd> 
<dt><b>-B</b><i>foo(bar)</i></dt> 
<dd>remove <i>foo(bar)</i> of the list of assertions; you may also use <b>-B</b><i>foo</i> to remove all <b>-B</b><i>foo(xxx)</i> from the list of assertions.</dd> 
<dt><b>-d</b></dt> 
<dd>instead of normal output, emit '#define' directives representing all macros defined during processing.</dd> 
<dt><b>-e</b></dt> 
<dd>instead of normal output, emit '#assert' directives representing all assertions defined during processing.</dd> 
<dt><b>Miscellaneous Options</b></dt> 
 
<dt><b>-v</b></dt> 
<dd>print version number, include path and (optionaly) defined assertions.</dd> 
<dt><b>-h</b></dt> 
<dd>print some help.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>ucpp</b> is not itself affected by environment variables. However, it uses library functions that might be affected, depending on the system.</p> <h2>AUTHOR</h2>
<p>Thomas Pornin &lt;pornin@bolet.org&gt;</p> <h2>BUGS</h2>
<p><b>ucpp</b> is considered stable software. However improbable it is, please report bugs to the author (possibly with a file that exhibits the problem) if the latest version, available from this site:</p>
<dl> 
<dt>http://pornin.nerim.net/ucpp/</dt> 

</dl>
<p>has the bug.</p>
