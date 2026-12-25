---

title: "autom4te(1)"
name: "autom4te"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autom4te/"
description: "autom4te – Generate files and scripts thanks to M4"
---

<p>autom4te – Generate files and scripts thanks to M4</p> <h2>SYNOPSIS</h2>
<pre><code>autom4te [OPTION]... [FILES]</code></pre><h2>DESCRIPTION</h2>
<p>Run GNU M4 on the FILES, avoiding useless runs. Output the traces if tracing, the frozen file if freezing, otherwise the expansion of the FILES.</p>
<p>If some of the FILES are named 'FILE.m4f' they are considered to be M4 frozen files of all the previous files (which are therefore not loaded). If 'FILE.m4f' is not found, then 'FILE.m4' will be used, together with all the previous files.</p>
<p>Some files may be optional, i.e., will only be processed if found in the include path, but then must end in '.m4?'; the question mark is not part of the actual file name.</p> <h3>Operation modes:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this help, then exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version number, then exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbosely report processing</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>don't remove temporary files</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>save output in FILE (defaults to '-', stdout)</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>don't rely on cached values</dd> 
<dt><b>-W</b>, <b>--warnings</b>=<i>CATEGORY</i></dt> 
<dd>report the warnings falling in CATEGORY (comma-separated list accepted)</dd> 
<dt><b>-l</b>, <b>--language</b>=<i>LANG</i></dt> 
<dd>specify the set of M4 macros to use</dd> 
<dt><b>-C</b>, <b>--cache</b>=<i>DIRECTORY</i></dt> 
<dd>preserve results for future runs in DIRECTORY</dd> 
<dt><b>--no-cache</b></dt> 
<dd>disable the cache</dd> 
<dt><b>-m</b>, <b>--mode</b>=<i>OCTAL</i></dt> 
<dd>change the non trace output file mode (0666)</dd> 
<dt><b>-M</b>, <b>--melt</b></dt> 
<dd>don't use M4 frozen files</dd>
</dl> <h3>Languages include:</h3>
<dl> 
<dt>'Autoconf'</dt> 
<dd>create Autoconf configure scripts</dd> 
<dt>'Autotest'</dt> 
<dd>create Autotest test suites</dd> 
<dt>'M4sh'</dt> 
<dd>create M4sh shell scripts</dd> 
<dt>'M4sugar'</dt> 
<dd>create M4sugar output</dd>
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
</dl>
<p>The environment variables 'M4' and 'WARNINGS' are honored.</p> <h3>Library directories:</h3>
<dl> 
<dt><b>-B</b>, <b>--prepend-include</b>=<i>DIR</i></dt> 
<dd>prepend directory DIR to search path</dd> 
<dt><b>-I</b>, <b>--include</b>=<i>DIR</i></dt> 
<dd>append directory DIR to search path</dd>
</dl> <h3>Tracing:</h3>
<dl> 
<dt><b>-t</b>, <b>--trace</b>=<i>MACRO[</i>:FORMAT]</dt> 
<dd>report the MACRO invocations</dd> 
<dt><b>-p</b>, <b>--preselect</b>=<i>MACRO</i></dt> 
<dd>prepare to trace MACRO in a future run</dd>
</dl> <h3>Freezing:</h3>
<dl> 
<dt><b>-F</b>, <b>--freeze</b></dt> 
<dd>produce an M4 frozen state file for FILES</dd>
</dl> <h3>FORMAT defaults to '$f:$l:$n:$%', and can use the following escapes:</h3>
<dl> 
<dt>$$</dt> 
<dd>literal $</dd> 
<dt>$f</dt> 
<dd>file where macro was called</dd> 
<dt>$l</dt> 
<dd>line where macro was called</dd> 
<dt>$d</dt> 
<dd>nesting depth of macro call</dd> 
<dt>$n</dt> 
<dd>name of the macro</dd> 
<dt>$NUM</dt> 
<dd>argument NUM, unquoted and with newlines</dd> 
<dt>$SEP@</dt> 
<dd>all arguments, with newlines, quoted, and separated by SEP</dd> 
<dt>$SEP*</dt> 
<dd>all arguments, with newlines, unquoted, and separated by SEP</dd> 
<dt>$SEP%</dt> 
<dd>all arguments, without newlines, unquoted, and separated by SEP</dd>
</dl>
<p>SEP can be empty for the default (comma for @ and *, colon for %), a single character for that character, or {STRING} to use a string.</p> <h2>AUTHOR</h2>
<p>Written by Akim Demaille.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to <a href="mailto:bug-autoconf@gnu.org">bug-autoconf@gnu.org</a>, or via Savannah: <a href="https://savannah.gnu.org/support/?group=autoconf">https://savannah.gnu.org/support/?group=autoconf</a>.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2026 Free Software Foundation, Inc. License GPLv3+/Autoconf: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;, &lt;https://gnu.org/licenses/exceptions.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-autoconf/">autoconf</a></b>(1), <b><a href="/docs/linux/man/1-automake/">automake</a></b>(1), <b><a href="/docs/linux/man/1-autoreconf/">autoreconf</a></b>(1), <b><a href="/docs/linux/man/1-autoupdate/">autoupdate</a></b>(1), <b><a href="/docs/linux/man/1-autoheader/">autoheader</a></b>(1), <b><a href="/docs/linux/man/1-autoscan/">autoscan</a></b>(1), <b>config.guess</b>(1), <b>config.sub</b>(1), <b><a href="/docs/linux/man/1-ifnames/">ifnames</a></b>(1), <b><a href="/docs/linux/man/1-libtool/">libtool</a></b>(1).</p>
<p>The full documentation for Autoconf is maintained as a Texinfo manual. To read the manual locally, use the command</p>
<dl> 
 
<dd><b>info autoconf</b></dd>
</dl>
<p>You can also consult the Web version of the manual at <a href="https://gnu.org/software/autoconf/manual/">https://gnu.org/software/autoconf/manual/</a>.</p>
