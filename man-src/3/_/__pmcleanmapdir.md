---
title: "__pmCleanMapDir(3)"
name: "__pmcleanmapdir"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__pmcleanmapdir/"
description: "__pmCleanMapDir – remove old files from a map directory"
---

<p><b>__pmCleanMapDir</b> - remove old files from a map directory</p> <h2>C SYNOPSIS</h2>
<p><b>#include &quot;pmapi.h&quot;</b> <br/> #include &quot;libpcp.h&quot;</p>
<p>int __pmCleanMapDir(const char *<i>dirname</i>, <br/> const char *<i>special</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) and <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1) maintain directories of map files that provide a mapping from a <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) or <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1) process id (PID) to important parameters of those processes.</p>
<p><b>__pmCleanMapDir</b> removes ``dead'' files in these directories, specifically the directory entries in <i>dirname</i> should follow these rules, else <b>__pmCleanMapDir</b> will remove them:</p>
<dl> 
<dt>+</dt> 
<dd>the name should be numeric, else it should be equal <i>special</i> (if <i>special</i> is not NULL)</dd> 
<dt>+</dt> 
<dd>for a numeric directory entry it should be a regular file and the name should be the PID of a running process</dd> 
<dt>+</dt> 
<dd>for a match on <i>special</i> the directory entry should be a symbolic link and the last component of the link should be the ASCII encoding of the PID of a running process</dd>
</dl>
<p>Before any of these checks are done, <b>__pmCleanMapDir</b> checks that <i>dirname</i> is indeed a directory, and the user id and group id of the caller match the user id and group id of <i>dirname</i>.</p> <h2>RETURN VALUES</h2>
<p>If a serious error occurs, <b>__pmCleanMapDir</b> returns a negative value suitable for reporting with <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3). Otherwise the return value is the number of entries that have been removed.</p> <h2>DIAGNOSTICS</h2>
<p>Verbose diagnostics describing the actions of <b>__pmCleanMapDir</b> will be reported on standard error of the debug option <b>misc</b> is set, e.g. via <b>-D misc</b> from the command line.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3).</p>
