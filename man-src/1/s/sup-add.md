---
title: "sup-add(1)"
name: "sup-add"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sup-add/"
description: "sup-add – add a source to the Sup source list"
---

<p>sup-add – add a source to the Sup source list</p> <h2>SYNOPSIS</h2>
<pre><code>sup-add [options] [source uri...]</code></pre><h2>DESCRIPTION</h2>
<p>Add one ore more sources to the Sup source list</p>
<p>For mbox files on local disk, use the form:</p>
<dl> 
 
<dd> <pre>mbox:&lt;path to mbox file&gt;, or
mbox://&lt;path to mbox file&gt;
<i></i></pre> </dd>
</dl>
<p>For Maildir folders, use the form:</p>
<dl> 
 
<dd> <pre>maildir:&lt;path to Maildir directory&gt;; or
maildir://&lt;path to Maildir directory&gt;
<i></i></pre> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a, --archive</b></dt> 
<dd>Automatically archive all new messages from thesesources.</dd>
</dl>

<dl> 
<dt><b>-u, --unusual</b></dt> 
<dd>Do not automatically poll these sources for new messages.</dd>
</dl>

<dl> 
<dt><b>-l <i>STRING</i>, --labels <i>STRING</i></b></dt> 
<dd>A comma-separated set of labels to apply to all messages from this source</dd>
</dl>

<dl> 
<dt><b>-f, --force-new</b></dt> 
<dd>Create a new account for this source, even if one already exists</dd>
</dl>

<dl> 
<dt><b>-o <i>STRING</i>, --force-account <i>STRING</i></b></dt> 
<dd>Reuse previously defined account user@hostname</dd>
</dl>

<dl> 
<dt><b>-v, --version</b></dt> 
<dd>Print version and exit</dd>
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
<p>sup(1), sup-config(1)</p> <h2>REPORTING BUGS</h2>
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
