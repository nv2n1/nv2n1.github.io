---
title: "inplace(3)"
name: "inplace"
section: "3"
letter: "i"
url: "/docs/linux/man/3-inplace/"
description: "inplace – emulate sed/perl/ruby in-place editing"
---

<p>inplace – emulate sed/perl/ruby in-place editing</p> <h2>SYNOPSIS</h2>
<pre><code>gawk -i inplace ...</code></pre><h2>DESCRIPTION</h2>
<p>The <i>inplace</i> extension adds two functions named <b>inplace_begin()</b> and <b>inplace_end()</b>. These functions are meant to be invoked from the <i>inplace.awk</i> wrapper which is installed when <i>gawk</i> is.</p>
<p>By default, each named file on the command line is replaced with a new file of the same name whose contents are the results of running the AWK program. Since a new file is created, if the file is a link (whether hard or symbolic), the link will be broken. This behavior is consistent with GNU <i>sed</i> which also breaks links when the <b>-i</b> or <b>--in-place</b> flag is used. If the user supplies an AWK variable named <b>inplace::suffix</b> in a <b>BEGIN</b> rule or on the command line, then the <i>inplace</i> extension concatenates that suffix onto the original filename and uses the result as a filename for renaming the original.</p>
<p>For backwards compatibility, the variable will also check <b>INPLACE_SUFFIX</b> (in the <b>awk</b> namespace) for the suffix to use if <b>inplace::suffix</b> is not set.</p>
<p>One can disable inplace editing selectively by placing <b>inplace::enable=0</b> on the command line prior to files that should be processed normally. One can reenable inplace editing by placing <b>inplace::enable=1</b> prior to files that should be subject to inplace editing.</p> <h2>BUGS</h2>
<p>While the extension does attempt to preserve ownership and permissions, it makes no attempt to copy the ACLs from the original file.</p>
<p>If the program dies prematurely, as might happen if an unhandled signal is received, a temporary file may be left behind.</p> <h2>EXAMPLE</h2>
<pre>gawk -i inplace '<i>script</i>' files ...
gawk -i inplace -f <i>scriptfile</i> files ...</pre> <h2>SEE ALSO</h2>
<p><i>GAWK: Effective AWK Programming</i>, <i>filefuncs</i>(3am), <i><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></i>(3am), <i>fork</i>(3am), <i>ordchr</i>(3am), <i><a href="/docs/linux/man/3-readdir/">readdir</a></i>(3am), <i>readfile</i>(3am), <i>revoutput</i>(3am), <i>rwarray</i>(3am).</p> <h2>AUTHOR</h2>
<p>Andrew Schorr, <b>schorr@telemetry-investments.com</b>.</p> <h2>COPYING PERMISSIONS</h2>
<p>Copyright © 2012, 2013, 2015, 2018, 2019, 2024, Free Software Foundation, Inc.</p>
<p>Permission is granted to make and distribute verbatim copies of this manual page provided the copyright notice and this permission notice are preserved on all copies.</p>
<p>Permission is granted to copy and distribute modified versions of this manual page under the conditions for verbatim copying, provided that the entire resulting derived work is distributed under the terms of a permission notice identical to this one.</p>
<p>Permission is granted to copy and distribute translations of this manual page into another language, under the above conditions for modified versions, except that this permission notice may be stated in a translation approved by the Foundation.</p>
