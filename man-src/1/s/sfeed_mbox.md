---
title: "sfeed_mbox(1)"
name: "sfeed_mbox"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfeed_mbox/"
description: "sfeed_mbox – format feed data to mboxrd"
---

<p><code>sfeed_mbox</code> – format feed data to mboxrd</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sfeed_mbox</code></td> <td>[<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sfeed_mbox</code> formats feed data (TSV) from sfeed(1) from stdin or for each <var>file</var> to stdout in the mboxrd format. If one or more <var>file</var> arguments are specified then the basename of the <var>file</var> is used as the feed name in the output. If no <var>file</var> arguments are specified and so the data is read from stdin then the feed name is empty. The mbox data can be further processed by tools like <a href="/docs/linux/man/1-procmail/">procmail</a>(1) or fdm(1) for example. See the README file for some examples.</p> <h2>CUSTOM HEADERS</h2>
<p>To make further filtering simpler some custom headers are set:</p>
<dl> 
<dt>X-Feedname</dt> 
<dd>The feed name, this is the basename of the feed <var>file</var>.</dd> 
<dt>X-RSS-Author</dt> 
<dd>Item author, if it is set.</dd> 
<dt>X-RSS-Enclosure</dt> 
<dd>Item, first enclosure, if it is set.</dd> 
<dt>X-RSS-ID</dt> 
<dd>RSS item GUID or Atom id, if it is set.</dd> 
<dt>X-RSS-TAGS</dt> 
<dd>Category field, the '|' separator is replaced by a comma (',').</dd> 
<dt>X-RSS-URL</dt> 
<dd>Item link, if it is set.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><code>SFEED_MBOX_CONTENT</code></dt> 
<dd>Include the content. This can be insecure for some of the mail clients that interpret HTML code in an unsafe way. By default this is set to &quot;0&quot;.</dd> 
<dt><code>SFEED_MBOX_FROM</code></dt> 
<dd>Override the &quot;From&quot; header. The default is the author of the item (if it has one) and the e-mail &quot;&lt;anonymous@localhost&gt;&quot;. Some unsafe characters are removed from the author field.</dd> 
<dt><code>SFEED_MBOX_TO</code></dt> 
<dd>Override the &quot;To&quot; header. The default is &quot;&lt;anonymous@localhost&gt;&quot;.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>sfeed_mbox</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>Example:</p> <pre>sfeed_mbox ~/.sfeed/feeds/*</pre> <p>Below is an example to include the content. This can be insecure for some of the mail clients that interpret HTML code in an unsafe way:</p> <pre>SFEED_MBOX_CONTENT=1 sfeed_mbox ~/.sfeed/feeds/*</pre> <h2>SEE ALSO</h2>
<p>fdm(1), <a href="/docs/linux/man/1-procmail/">procmail</a>(1), sfeed(1), sfeed(5)</p> <h2>AUTHORS</h2>
<p>Hiltjo Posthuma &lt;<a href="mailto:hiltjo@codemadness.org">hiltjo@codemadness.org</a>&gt;</p>
