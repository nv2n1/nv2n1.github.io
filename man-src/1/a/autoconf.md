---

title: "autoconf(1)"
name: "autoconf"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autoconf/"
description: "autoconf – Generate configuration scripts"
---

<p>autoconf – Generate configuration scripts</p> <h2>SYNOPSIS</h2>
<pre><code>autoconf [OPTION]... [TEMPLATE-FILE]</code></pre><h2>DESCRIPTION</h2>
<p>Generate a configuration script from a TEMPLATE-FILE if given, or 'configure.ac' if present, or else 'configure.in'. Output is sent to the standard output if TEMPLATE-FILE is given, else into 'configure'.</p> <h3>Operation modes:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this help, then exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version number, then exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbosely report processing</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>don't remove temporary files</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>consider all files obsolete</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>save output in FILE (stdout is the default)</dd> 
<dt><b>-W</b>, <b>--warnings</b>=<i>CATEGORY</i></dt> 
<dd>report the warnings falling in CATEGORY (comma-separated list accepted)</dd>
</dl> <h3>Warning categories are:</h3>
<dl> 
<dt>cross</dt> 
<dd>cross compilation issues</dd> 
<dt>gnu</dt> 
<dd>GNU coding standards (default in gnu and gnits modes)</dd> 
<dt>obsolete</dt> 
<dd>obsolete features or constructions (default)</dd> 
<dt>override</dt> 
<dd>user redefinitions of Automake rules or variables</dd> 
<dt>portability</dt> 
<dd>portability issues (default in gnu and gnits modes)</dd> 
<dt>portability-recursive</dt> 
<dd>nested Make variables (default with <b>-Wportability</b>)</dd> 
<dt>extra-portability</dt> 
<dd>extra portability issues related to obscure tools</dd> 
<dt>syntax</dt> 
<dd>dubious syntactic constructs (default)</dd> 
<dt>unsupported</dt> 
<dd>unsupported or incomplete features (default)</dd>
</dl> <h3>-W also understands:</h3>
<dl> 
<dt>all</dt> 
<dd>turn on all the warnings</dd> 
<dt>none</dt> 
<dd>turn off all the warnings</dd> 
<dt>no-CATEGORY</dt> 
<dd>turn off warnings in CATEGORY</dd> 
<dt>error</dt> 
<dd>treat all enabled warnings as errors</dd>
</dl> <h3>Library directories:</h3>
<dl> 
<dt><b>-B</b>, <b>--prepend-include</b>=<i>DIR</i></dt> 
<dd>prepend directory DIR to search path</dd> 
<dt><b>-I</b>, <b>--include</b>=<i>DIR</i></dt> 
<dd>append directory DIR to search path</dd>
</dl> <h3>Tracing:</h3>
<dl> 
<dt><b>-t</b>, <b>--trace</b>=<i>MACRO[</i>:FORMAT]</dt> 
<dd>report the list of calls to MACRO</dd> 
<dt><b>-i</b>, <b>--initialization</b></dt> 
<dd>also trace Autoconf's initialization process</dd>
</dl>
<p>In tracing mode, no configuration script is created. FORMAT defaults to '$f:$l:$n:$%'; see 'autom4te <b>--help</b>' for information about FORMAT.</p> <h2>AUTHOR</h2>
<p>Written by David J. MacKenzie and Akim Demaille.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to <a href="mailto:bug-autoconf@gnu.org">bug-autoconf@gnu.org</a>, or via Savannah: <a href="https://savannah.gnu.org/support/?group=autoconf">https://savannah.gnu.org/support/?group=autoconf</a>.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2026 Free Software Foundation, Inc. License GPLv3+/Autoconf: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;, &lt;https://gnu.org/licenses/exceptions.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-autoconf/">autoconf</a></b>(1), <b><a href="/docs/linux/man/1-automake/">automake</a></b>(1), <b><a href="/docs/linux/man/1-autoreconf/">autoreconf</a></b>(1), <b><a href="/docs/linux/man/1-autoupdate/">autoupdate</a></b>(1), <b><a href="/docs/linux/man/1-autoheader/">autoheader</a></b>(1), <b><a href="/docs/linux/man/1-autoscan/">autoscan</a></b>(1), <b>config.guess</b>(1), <b>config.sub</b>(1), <b><a href="/docs/linux/man/1-ifnames/">ifnames</a></b>(1), <b><a href="/docs/linux/man/1-libtool/">libtool</a></b>(1).</p>
<p>The full documentation for Autoconf is maintained as a Texinfo manual. To read the manual locally, use the command</p>
<dl> 
 
<dd><b>info autoconf</b></dd>
</dl>
<p>You can also consult the Web version of the manual at <a href="https://gnu.org/software/autoconf/manual/">https://gnu.org/software/autoconf/manual/</a>.</p>
