---

title: "automake(1)"
name: "automake"
section: "1"
letter: "a"
url: "/docs/linux/man/1-automake/"
description: "automake – Generate Makefile.in files for configure from Makefile.am"
---

<p>automake – Generate Makefile.in files for configure from Makefile.am</p> <h2>SYNOPSIS</h2>
<pre><code>automake [OPTION]... [Makefile]...</code></pre><h2>DESCRIPTION</h2>
<p>Generate Makefile.in for configure from Makefile.am.</p> <h3>Operation modes:</h3>
<dl> 
<dt><b>--help</b></dt> 
<dd>print this help, then exit</dd> 
<dt><b>--version</b></dt> 
<dd>print version number, then exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbosely list files processed</dd> 
<dt><b>--no-force</b></dt> 
<dd>only update Makefile.in's that are out of date</dd> 
<dt><b>-W</b>, <b>--warnings</b>=<i>CATEGORY</i></dt> 
<dd>report the warnings falling in CATEGORY</dd>
</dl> <h3>Dependency tracking:</h3>
<dl> 
<dt><b>-i</b>, <b>--ignore-deps</b></dt> 
<dd>disable dependency tracking code</dd> 
<dt><b>--include-deps</b></dt> 
<dd>enable dependency tracking code</dd>
</dl> <h3>Flavors:</h3>
<dl> 
<dt><b>--foreign</b></dt> 
<dd>set strictness to foreign</dd> 
<dt><b>--gnits</b></dt> 
<dd>set strictness to gnits</dd> 
<dt><b>--gnu</b></dt> 
<dd>set strictness to gnu</dd>
</dl> <h3>Library files:</h3>
<dl> 
<dt><b>-a</b>, <b>--add-missing</b></dt> 
<dd>add missing standard files to package</dd> 
<dt><b>--libdir</b>=<i>DIR</i></dt> 
<dd>set directory storing library files</dd> 
<dt><b>--print-libdir</b></dt> 
<dd>print directory storing library files</dd> 
<dt><b>-c</b>, <b>--copy</b></dt> 
<dd>with <b>-a</b>, copy missing files (default is symlink)</dd> 
<dt><b>-f</b>, <b>--force-missing</b></dt> 
<dd>force update of standard files</dd>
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
</dl> <h3>Files automatically distributed if found (always):</h3>
<dl> 
<dt>ABOUT-GNU</dt> 
<dd>TODO install-sh mdate-sh</dd> 
<dt>ABOUT-NLS</dt> 
<dd>ar-lib libversion.in missing</dd> 
<dt>BACKLOG</dt> 
<dd>compile ltcf-c.sh mkinstalldirs</dd> 
<dt>COPYING</dt> 
<dd>config.guess ltcf-cxx.sh py-compile</dd> 
<dt>COPYING.DOC</dt> 
<dd>config.rpath ltcf-gcj.sh texinfo.tex</dd> 
<dt>COPYING.LESSER</dt> 
<dd>config.sub ltconfig ylwrap</dd> 
<dt>COPYING.LIB</dt> 
<dd>depcomp ltmain.sh</dd>
</dl> <h3>Files automatically distributed if found (as .md if needed):</h3>
<dl> 
<dt>AUTHORS[.md]</dt> 
<dd>INSTALL[.md] README[.md] THANKS[.md]</dd> 
<dt>ChangeLog[.md]</dt> 
<dd>NEWS[.md]</dd>
</dl> <h3>Files automatically distributed if found (under certain conditions):</h3>
<dl> 
<dt>README-alpha[.md]</dt> 
<dd>config.h.bot configure configure.in</dd> 
<dt>acconfig.h</dt> 
<dd>config.h.top configure.ac stamp-vti</dd>
<dd>aclocal.m4</dd></dl> <h2>AUTHOR</h2>
<p>Written by Tom Tromey &lt;tromey@redhat.com&gt;</p>
<dl> 
 
<dd>and Alexandre Duret-Lutz &lt;adl@gnu.org&gt;.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-automake@gnu.org&gt;. <br/> GNU Automake home page: &lt;https://www.gnu.org/software/automake/&gt;. <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt;.</p>
<p>Features: subsecond-mtime</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2025 Free Software Foundation, Inc. License GPLv2+: GNU GPL version 2 or later</p>
<dl> 
 
<dd>&lt;https://gnu.org/licenses/gpl-2.0.html&gt;</dd>
</dl>
<p>This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>automake</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>automake</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info automake</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
