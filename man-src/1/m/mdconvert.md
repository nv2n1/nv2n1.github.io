---

title: "mdconvert(1)"
name: "mdconvert"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdconvert/"
description: "mdconvert – Maildir mailbox UID storage scheme converter"
---

<p>mdconvert – Maildir mailbox UID storage scheme converter</p> <h2>SYNOPSIS</h2>
<pre><code>mdconvert [options ...] mailbox ...</code></pre><h2>DESCRIPTION</h2>
<p><b>mdconvert</b> converts Maildir mailboxes between the two UID storage schemes supported by <b>mbsync</b>. See <b>mbsync</b>'s manual page for details on these schemes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--alt</b></dt> 
<dd>Convert to the <b>alternative</b> (Berkeley DB based) UID storage scheme.</dd> 
<dt><b>-n</b>, <b>--native</b></dt> 
<dd>Convert to the <b>native</b> (file name based) UID storage scheme. This is the default.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays a summary of command line options.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Displays version information.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mbsync/">mbsync</a>(1)</p> <h2>AUTHOR</h2>
<p>Written and maintained by Oswald Buddenhagen &lt;ossi@users.sf.net&gt;.</p>
