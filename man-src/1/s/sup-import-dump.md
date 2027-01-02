---
title: "sup-import-dump(1)"
name: "sup-import-dump"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sup-import-dump/"
description: "sup-import-dump – import message state dump to Sup index"
---

<p>sup-import-dump – import message state dump to Sup index</p> <h2>SYNOPSIS</h2>
<pre><code>sup-import-dump [options] dumpfile</code></pre><h2>DESCRIPTION</h2>
<p>Imports message state previously exported by sup-dump into the index. sup-import-dump operates on the index only, so the messages must have already been added using sup-sync. If you need to recreate the index, see sup-sync --restore instead.</p>
<p>Messages not mentioned in the dump file will not be modified.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Print message ids as they're processed</dd>
</dl>

<dl> 
<dt><b>-i, --ignore-missing</b></dt> 
<dd>Silently skip over messages that are not in the index</dd>
</dl>

<dl> 
<dt><b>-w, --warn-missing</b></dt> 
<dd>Warn about messages that are not in the index, but continue</dd>
</dl>

<dl> 
<dt><b>-a, --abort-missing</b></dt> 
<dd>Abort on encountering messages that are not in the index (default)</dd>
</dl>

<dl> 
<dt><b>-t, --atomic</b></dt> 
<dd>Use transaction to apply all changes atomically</dd>
</dl>

<dl> 
<dt><b>-n, --dry-run</b></dt> 
<dd>Don't actually modify the index. Probably only useful with --verbose</dd>
</dl>

<dl> 
<dt><b>--version</b></dt> 
<dd>Show version information</dd>
</dl>

<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help message</dd>
</dl>
 <h2>SEE ALSO</h2>
<p>sup(1), sup-sync(1), sup-dump(1)</p> <h2>REPORTING BUGS</h2>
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
