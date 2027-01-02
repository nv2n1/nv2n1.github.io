---
title: "mexport(1)"
name: "mexport"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mexport/"
description: "mexport – export messages as mbox file"
---

<p><code>mexport</code> – export messages as mbox file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mexport</code></td> <td>[<code>-S</code>] <var>msgs ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mexport</code> writes the specified <var>msgs</var> to the standard output as an MBOXRD file. (See mmsg(7) for the message argument syntax.)</p>
<p>If no <var>msgs</var> are specified, <code>mexport</code> reads filenames from the standard input, or uses the messages in the current sequence if used interactively.</p>
<p><code>mexport</code> uses the ‘<code>Return-Path:</code>’ (or ‘<code>X-Envelope-To:</code>’) and ‘<code>Date:</code>’ headers from each message for the mbox ‘<code>From </code>’ line.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-S</code></dt> 
<dd>Add ‘<code>Status:</code>’ and ‘<code>X-Status:</code>’ headers according to the <var>msgs</var> maildir flags.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>mexport</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>mdeliver(1), <a href="/docs/linux/man/5-maildir/">maildir</a>(5), <a href="/docs/linux/man/5-mbox/">mbox</a>(5)</p>
<p><a href="http://www.digitalpreservation.gov/formats/fdd/fdd000385.shtml">MBOXRD Email Format</a></p>
<p><a href="https://cr.yp.to/proto/maildir.html">Using maildir format</a></p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>LICENSE</h2>
<p><code>mexport</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
