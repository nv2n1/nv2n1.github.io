---
title: "setmaillist(1)"
name: "setmaillist"
section: "1"
letter: "s"
url: "/docs/linux/man/1-setmaillist/"
description: "setmaillist – create a binary mailing list"
---

<p>setmaillist – create a binary mailing list</p> <h2>SYNOPSIS</h2>
<pre><code>setmaillist bin tmp</code></pre><h2>DESCRIPTION</h2>
<p><b>setmaillist</b> reads a mailing list from its standard input.</p>
<p><b>setmaillist</b> writes the mailing list in a binary format to <i>tmp</i>; it then moves <i>tmp</i> to <i>bin</i>. <i>tmp</i> and <i>bin</i> must be on the same filesystem.</p>
<p>If there is a problem creating <i>tmp</i>, <b>setmaillist</b> complains and leaves <i>bin</i> alone.</p>
<p>The binary mailing list format is portable across machines.</p>
<p><b>setmaillist</b> always creates <i>bin</i> world-readable.</p> <h2>MAILING LIST FORMAT</h2>
<p>The mailing list read by <b>setmaillist</b> is a series of lines. NUL bytes are not allowed.</p>
<p>If a line begins with a dot or slash, <b>setmaillist</b> takes the entire line as an include file name.</p>
<p>If a line begins with an ampersand, <b>setmaillist</b> takes the rest of the line as a recipient address. If a line begins with a letter or number, <b>setmaillist</b> takes the entire line as a recipient address. Each recipient address must include a fully qualified domain name. Recipient addresses longer than 800 bytes are not allowed.</p>
<p><b>setmaillist</b> ignores blank lines and lines beginning with #. It also ignores spaces and tabs at the ends of lines.</p>
<p>For example,</p>

<pre>   god@heaven.af.mil
   djb@silverton.berkeley.edu
</pre>
<p>is a mailing list with two addresses.</p> <h2>SEE ALSO</h2>
<p>setforward(1), newinclude(1), printmaillist(1)</p>
