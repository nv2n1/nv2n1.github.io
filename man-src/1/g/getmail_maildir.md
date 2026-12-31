---

title: "getmail_maildir(1)"
name: "getmail_maildir"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getmail_maildir/"
description: "getmail_maildir – read a message from stdin and deliver to a named maildir"
---

<p>getmail_maildir – read a message from stdin and deliver to a named maildir</p> <h2>SYNOPSIS</h2>
<pre><code>getmail_maildir [OPTION] PATH</code></pre><h2>DESCRIPTION</h2>
<p>Deliver a mail message from standard input, to the maildir named PATH. PATH must start with a dot or a slash and end with a slash.</p>
<p><b>getmail_maildir</b> uses the SENDER environment variable to construct a <b>Return-Path:</b> header field and the contents of the RECIPIENT environment variable to construct a <b>Delivered-To:</b> header field at the top of the message.</p>
<dl> 
<dt><b>--verbose, -v</b></dt> 
<dd>print a status message on success</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Charles Cazabon and others.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;https://github.com/getmail6/getmail6/issues&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1998-2026 Charles Cazabon and others. <br/> This is free software; see the file COPYING for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>getmail_maildir</b> is maintained in HTML and plaintext formats. See the included files for details.</p>
