---
title: "sup-dump(1)"
name: "sup-dump"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sup-dump/"
description: "sup-dump – dumps message state from Sup index"
---

<p>sup-dump – dumps message state from Sup index</p> <h2>SYNOPSIS</h2>
<pre><code>sup-dump [options]</code></pre><h2>DESCRIPTION</h2>
<p>Dumps all message state from the Sup index to standard out. You can later use sup-sync --restored --restore to recover the index.</p>
<p>This tool is primarily useful in the event that a Sup upgrade breaks index format compatibility.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v, --version</b></dt> 
<dd>Print version and exit</dd>
</dl>

<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help message</dd>
</dl>
 <h2>EXAMPLES</h2>
<p>Dump message state and store in file</p>
<dl> 
 
<dd> <pre>sup-dump &gt; filename
<i></i></pre> </dd>
</dl>
<p>Dump message state and compress output to store in file</p>
<dl> 
 
<dd> <pre>sup-dump | bzip2 &gt; filename.bz2
<i></i></pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>sup(1), sup-sync(1), sup-import-dump(1)</p> <h2>REPORTING BUGS</h2>
<p>You are welcome to submit bug reports to the Sup issue tracker, located at</p>
<p>&lt;https://github.com/sup-heliotrope/sup/issues&gt;</p> <h2>CONTACT INFORMATION</h2>
<dl> 
<dt><b>The Sup web page:</b></dt> 
<dd>&lt;http://supmua.org/&gt;</dd>
</dl>

<dl> 
<dt><b>Code repository:</b></dt> 
<dd>&lt;https://github.com/sup-heliotrope/sup/&gt;</dd>
</dl>

<dl> 
<dt><b>Sup Wiki:</b></dt> 
<dd>&lt;https://github.com/sup-heliotrope/sup/wiki/&gt;</dd>
</dl>

<dl> 
<dt><b>Sup IRC channel:</b></dt> 
<dd>#sup @ freenode.net</dd>
</dl>

<dl> 
<dt><b>Mailing list:</b></dt> 
<dd>supmua@googlegroups.com</dd>
</dl> <p>supmua+subscribe@googlegroups.com</p>
<p>Archives: &lt;https://groups.google.com/d/forum/supmua/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2009 William Morgan &lt;mworgan-sup@masanjin.net&gt;</p>
<p>Copyright @ 2013-2014 Sup developers</p>
<p>Permission is granted to copy and distribute this manual under the terms of the GNU General Public License; either version 2 or (at your option) any later version.</p> <h2>AUTHORS</h2>
<p>Sup was originally written by William Morgan &lt;wmorgan-sup@masanjin.net&gt; and is now developed and maintained by the Sup developers.</p>
