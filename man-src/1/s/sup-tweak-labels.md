---
title: "sup-tweak-labels(1)"
name: "sup-tweak-labels"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sup-tweak-labels/"
description: "sup-tweak-labels – batch modification of message state already in index"
---

<p>sup-tweak-labels – batch modification of message state already in index</p> <h2>SYNOPSIS</h2>
<pre><code>sup-tweak-labels [options] source ...</code></pre><h2>DESCRIPTION</h2>
<p>Batch modification of message state for messages already in the index.</p>
<p>Supported source URI schemes can be seen by running &quot;sup-add --help&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a <i>STRING</i>, --add <i>STRING</i></b></dt> 
<dd>One or more labels (comma-separated) to add to every message from the specified sources (default: )</dd>
</dl>

<dl> 
<dt><b>-r <i>STRING</i>, --remove <i>STRING</i></b></dt> 
<dd>One or more labels (comma-separated) to remove from every message from the specified sources, if those labels are present (default: )</dd>
</dl>

<dl> 
<dt><b>-q <i>QUERY</i>, --query <i>QUERY</i></b></dt> 
<dd>A Sup search query</dd>
</dl>
 <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Print message ids as they're processed</dd>
</dl>

<dl> 
<dt><b>-e, --very-verbose</b></dt> 
<dd>Print message names and subjects as they're processed</dd>
</dl>

<dl> 
<dt><b>--all-sources</b></dt> 
<dd>Scan over all sources</dd>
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
<p>sup(1), sup-add(1)</p> <h2>REPORTING BUGS</h2>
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
