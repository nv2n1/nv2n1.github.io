---

title: "getmail_mbox(1)"
name: "getmail_mbox"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getmail_mbox/"
description: "getmail_mbox – read a message from stdin and deliver to a named mboxrd-format mbox file with fcntl-style locking."
---

<p>getmail_mbox – read a message from stdin and deliver to a named mboxrd-format mbox file with fcntl-style locking.</p> <h2>SYNOPSIS</h2>
<pre><code>getmail_mbox [OPTION] PATH</code></pre><h2>DESCRIPTION</h2>
<p>Deliver a mail message from standard input, to the mboxrd-format mbox file named PATH. PATH must start with a dot or a slash and must not end with a slash. fcntl-type locking is used; if your system requires another type of locking (such as <b>flock</b> or <b>dotlock</b> ), use an MDA configured for that style of locking instead.</p>
<p><b>getmail_mbox</b> uses the SENDER environment variable to construct a <b>Return-Path:</b> header field and the contents of the RECIPIENT environment variable to construct a <b>Delivered-To:</b> header field at the top of the message. SENDER is also used in creating the mbox <b>From_</b> line.</p>
<dl> 
<dt><b>--verbose, -v</b></dt> 
<dd>print a status message on success</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Charles Cazabon and others.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;https://github.com/getmail6/getmail6/issues&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1998-2026 Charles Cazabon and others. <br/> This is free software; see the file COPYING for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>getmail_mbox</b> is maintained in HTML and plaintext formats. See the included files for details.</p>
