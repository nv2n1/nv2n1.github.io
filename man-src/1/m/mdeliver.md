---
title: "mdeliver(1)"
name: "mdeliver"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdeliver/"
description: "mdeliver – deliver messages or import mbox file"
---

<p><code>mdeliver</code> – deliver messages or import mbox file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mdeliver</code></td> <td>[<code>-c</code>] [<code>-v</code>] [<code>-X</code> <var>flags</var>] <var>dir</var> &lt; <var>message</var></td> </tr>
</table><table> <tr> <td><code>mdeliver</code></td> <td><code>-M</code> [<code>-c</code>] [<code>-v</code>] [<code>-X</code> <var>flags</var>] <var>dir</var> &lt; <var>mbox</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mdeliver</code> adds a message given on the standard input as a new message in the maildir <var>dir</var>.</p>
<p>When <code>-M</code> is used, <code>mdeliver</code> will regard the standard input as an MBOXRD mailbox, split it on “<code>From </code>” and deliver each message, decoding it according to the MBOXRD convention. <code>mdeliver</code> will set the mtime according to the value of ‘<code>Date:</code>’ and the maildir flags according to the value of ‘<code>Status:</code>’ or ‘<code>X-Status:</code>’.</p>
<p>The messages are delivered in a reliable way and use the default <a href="/docs/linux/man/2-umask/">umask</a>(2).</p>
<p>Please note that no syntactical checks are performed on the messages.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-M</code></dt> 
<dd>Deliver each message of an mbox.</dd> 
<dt><code>-c</code></dt> 
<dd>Deliver messages into cur/, not new/ (the default).</dd> 
<dt><code>-v</code></dt> 
<dd>Print each new message filename after delivery.</dd> 
<dt><code>-X</code> <var>flg</var></dt> 
<dd>Override the flags of the new message file to be <var>flg</var>.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>mdeliver</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>mexport(1), mrefile(1), <a href="/docs/linux/man/5-maildir/">maildir</a>(5), <a href="/docs/linux/man/5-mbox/">mbox</a>(5)</p>
<p><a href="http://www.digitalpreservation.gov/formats/fdd/fdd000385.shtml">MBOXRD Email Format</a></p>
<p><a href="https://cr.yp.to/proto/maildir.html">Using maildir format</a></p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>LICENSE</h2>
<p><code>mdeliver</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
