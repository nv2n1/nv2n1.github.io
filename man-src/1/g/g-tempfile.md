---
title: "g.tempfile(1)"
name: "g-tempfile"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-tempfile/"
description: "g.tempfile – Creates a temporary file and prints it’s file name."
---

<p><i></i><b>g.tempfile</b> - Creates a temporary file and prints it’s file name.</p> <h2>KEYWORDS</h2>
<p>general, support, scripts</p> <h2>SYNOPSIS</h2>
<p>g.tempfile g.tempfile --help g.tempfile [-d] pid=integer [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-d</b></dt> 
<dd>Dry run - don’t create a file, just prints it’s file name</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>pid</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Process id to use when naming the tempfile</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>g.tempfile</i> is designed for shell scripts that need to use large temporary files. GRASS provides a mechanism for temporary files that does not depend on /tmp/. GRASS temporary files are created in the data base with the assumption that there will be enough space under the data base for large files. GRASS periodically removes temporary files that have been left behind by programs that failed to remove them before terminating.</p>
<p><i>g.tempfile</i> creates an unique file and prints the name. The user is required to provide a process-id which will be used as part of the name of the file. Most Unix shells provide a way to get the process id of the current shell. For /bin/sh and /bin/csh this is $$. It is recommended that $$ be specified as the process-id for <i>g.tempfile</i>.</p> <h2>EXAMPLE</h2>
<p>For /bin/sh scripts the following syntax should be used: <br/>
</p>
<pre>temp1=`g.tempfile pid=$$`
temp2=`g.tempfile pid=$$`
</pre>
<p>For /bin/csh scripts, the following can be used: <br/>
</p>
<pre>set temp1=`g.tempfile pid=$$`
set temp2=`g.tempfile pid=$$`
</pre> <h2>NOTES</h2>
<p>Each call to <i>g.tempfile</i> creates a different (i.e. unique) name. Although GRASS does eventually get around to removing tempfiles that have been left behind, the programmer should make every effort to remove these files. They often get large and take up disk space. If you write /bin/sh scripts, learn to use the /bin/sh related trap command. If you write /bin/csh scripts, learn to use the /bin/csh related onintr command.</p> <h2>AUTHOR</h2>
<p>Michael Shapiro, U.S. Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: g.tempfile source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
