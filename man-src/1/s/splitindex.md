---

title: "splitindex(1)"
name: "splitindex"
section: "1"
letter: "s"
url: "/docs/linux/man/1-splitindex/"
description: "splitindex – manual page for splitindex 0.2a"
---

<p>splitindex – manual page for splitindex 0.2a</p> <h2>SYNOPSIS</h2>
<p>splitindex.pl [OPTION] ... INTERMEDIATE-INDEX-FILE [MAKEINDEX-OPTION] ...</p><p>splitindex [OPTION] ... INTERMEDIATE-INDEX-FILE [MAKEINDEX-OPTION] ...</p><p>java splitindex [OPTION] ... INTERMEDIATE-INDEX-FILE [MAKEINDEX-OPTION] ...</p><p>tex splitindex</p><h2>DESCRIPTION</h2>
<p>splitindex 0.2a Copyright (c) 2002 Markus Kohm &lt;kohm@gmx.de&gt;</p>
<p>Split a single intermediate index file into multiple raw index files.</p>
<p>Example: splitindex.pl foo.idx.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help and terminate</dd> 
<dt><b>-m</b>, <b>--makeindex</b> PROGNAME</dt> 
<dd>call PROGNAME instead of default `makeindex'.</dd> 
<dt><b>-i</b>, <b>--identify</b> EXPRESSION</dt> 
<dd>use regular EXPRESSION to match entries (see also option <b>--resultis</b> and <b>--suffixis</b>). Default is `^(\\indexentry)\[([^]]*)\](.*)$'.</dd> 
<dt><b>-r</b>, <b>--resultis</b> PATTERN</dt> 
<dd>create line to be written from PATTERN after matching lines (see also option <b>--identify</b>). Default is `$1$3'.</dd> 
<dt><b>-s</b>, <b>--suffixis</b> PATTERN</dt> 
<dd>create suffix to be used from PATTERN after matching lines (see also option <b>--identify</b>). Default is `-$2'.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>be more verbose (can be used multiple to increase verbosity)</dd> 
<dt><b>--version</b></dt> 
<dd>show version and terminate</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2002 Markus Kohm &lt;kohm@gmx.de&gt;</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>splitindex</b> is maintained as a LaTeX manual. If the <b>texdoc</b> and <b>splitindex</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>texdoc splitidx</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
