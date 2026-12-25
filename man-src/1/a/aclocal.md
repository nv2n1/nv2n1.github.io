---

title: "aclocal(1)"
name: "aclocal"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aclocal/"
description: "aclocal – Generate aclocal.m4 by scanning configure.ac"
---

<p>aclocal – Generate aclocal.m4 by scanning configure.ac</p> <h2>SYNOPSIS</h2>
<pre><code>aclocal [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>Generate 'aclocal.m4' by scanning 'configure.ac' or 'configure.in'</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--automake-acdir</b>=<i>DIR</i></dt> 
<dd>directory holding automake-provided m4 files</dd> 
<dt><b>--aclocal-path</b>=<i>PATH</i></dt> 
<dd>colon-separated list of directories to search for third-party local files</dd> 
<dt><b>--system-acdir</b>=<i>DIR</i></dt> 
<dd>directory holding third-party system-wide files</dd> 
<dt><b>--diff</b>[=<i>COMMAND</i>]</dt> 
<dd>run COMMAND [diff <b>-u]</b> on M4 files that would be changed (implies <b>--install</b> and <b>--dry-run</b>)</dd> 
<dt><b>--dry-run</b></dt> 
<dd>pretend to, but do not actually update any file</dd> 
<dt><b>--force</b></dt> 
<dd>always update output file</dd> 
<dt><b>--help</b></dt> 
<dd>print this help, then exit</dd> 
<dt><b>-I</b> DIR</dt> 
<dd>add directory to search list for .m4 files</dd> 
<dt><b>--install</b></dt> 
<dd>copy third-party files to the first <b>-I</b> directory</dd> 
<dt><b>--output</b>=<i>FILE</i></dt> 
<dd>put output in FILE (default aclocal.m4)</dd> 
<dt><b>--print-ac-dir</b></dt> 
<dd>print name of directory holding system-wide third-party m4 files, then exit</dd> 
<dt><b>--verbose</b></dt> 
<dd>don't be silent</dd> 
<dt><b>--version</b></dt> 
<dd>print version number, then exit</dd> 
<dt><b>-W</b>, <b>--warnings</b>=<i>CATEGORY</i></dt> 
<dd>report the warnings falling in CATEGORY, defaults to $WARNINGS</dd>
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
</dl> <h2>AUTHOR</h2>
<p>Written by Tom Tromey &lt;tromey@redhat.com&gt;</p>
<dl> 
 
<dd>and Alexandre Duret-Lutz &lt;adl@gnu.org&gt;.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-automake@gnu.org&gt;. <br/> GNU Automake home page: &lt;https://www.gnu.org/software/automake/&gt;. <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2025 Free Software Foundation, Inc. License GPLv2+: GNU GPL version 2 or later &lt;https://gnu.org/licenses/gpl-2.0.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>aclocal</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>aclocal</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info automake</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
