---
title: "sup-sync(1)"
name: "sup-sync"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sup-sync/"
description: "sup-sync – sychronize the Sup index with message sources"
---

<p>sup-sync – sychronize the Sup index with message sources</p> <h2>SYNOPSIS</h2>
<pre><code>sup-sync [options] source ...</code></pre><h2>DESCRIPTION</h2>
<p>Synchronizes the Sup index with one or more message sources by adding messages, deleting messages, or changing message state in the index as appropriate.</p>
<p>&quot;Message state&quot; means read/unread, archived/inbox, starred/unstarred, and all user-defined labels on each message.</p>
<p>&quot;Default source state&quot; refers to any state that a source itself has keeps about a message. Sup-sync uses this information when adding a new message to the index. The source state is typically limited to read/unread, archived/inbox status and a single label based on the source name. Messages using the default source state are placed in the inbox (i.e. not archived) and unstarred.</p>
<p>If no sources are given, sync from all usual sources. Supported source URI schemes can be seen by running &quot;sup-add --help&quot;.</p> <h2>MESSAGE STATE OPTIONS</h2>
<dl> 
<dt><b>--asis</b></dt> 
<dd>If the message is already in the index, preserve its state. Otherwise, use default source state (default)</dd>
</dl>

<dl> 
<dt><b>--restore dumpfile</b></dt> 
<dd>Restore message state from a dump file created with sup-dump. If a message is not in this dumpfile, act as --asis</dd>
</dl>

<dl> 
<dt><b>--discard</b></dt> 
<dd>Discard any message state in the index and use the default source state. <b>Dangerous!</b></dd>
</dl>

<dl> 
<dt><b>-x, -</b></dt> 
<dd>When using the default source state, mark messages as archived.</dd>
</dl>

<dl> 
<dt><b>-r, --read</b></dt> 
<dd>When using the default source state, mark messages as read.</dd>
</dl>

<dl> 
<dt><b>--extra-labels <i>STRING</i></b></dt> 
<dd>When using the default source state, also apply these user-defined labels (a comma-separated list) (default)</dd>
</dl>
 <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Print message ids as they're processed.</dd>
</dl>

<dl> 
<dt><b>-o, --optimize</b></dt> 
<dd>As the final operation, optimize the index.</dd>
</dl>

<dl> 
<dt><b>--all-sources</b></dt> 
<dd>Scan over all sources.</dd>
</dl>

<dl> 
<dt><b>-n, --dry-run</b></dt> 
<dd>Don't actually modify the index. Probably only useful with --verbose.</dd>
</dl>

<dl> 
<dt><b>--version</b></dt> 
<dd>Show version information</dd>
</dl>

<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help message</dd>
</dl>
 <h2>FILES</h2>
<dl> 
<dt><b>$HOME/.sup/sources.yaml</b></dt> 
<dd>Configuration file for Sup mail sources</dd>
</dl>
 <h2>SEE ALSO</h2>
<p>sup(1), sup-add(1), sup-config(1), sup-dump(1), sup-sync-back-maildir(1), sup-tweak-labels(1)</p> <h2>REPORTING BUGS</h2>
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
