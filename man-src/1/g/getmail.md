---

title: "getmail(1)"
name: "getmail"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getmail/"
description: "getmail – retrieve messages from one or more POP3, IMAP4, or SDPS mailboxes and deliver to a maildir, mboxrd-format mbox file, or external MDA"
---

<p>getmail – retrieve messages from one or more POP3, IMAP4, or SDPS mailboxes and deliver to a maildir, mboxrd-format mbox file, or external MDA</p> <h2>SYNOPSIS</h2>
<pre><code>getmail [OPTION] ...</code></pre><h2>DESCRIPTION</h2>
<p>getmail can retrieve messages from POP3, IMAP4, and SDPS mailboxes. SSL-wrapped POP3 and IMAP are also supported. Single-user and domain (multi-drop) mailboxes are supported.</p>
<p>getmail has built-in support for delivering to maildirs, mboxrd-format mbox files, and external MDAs.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show a short usage summary and exit</dd> 
<dt><b>-g</b><i>DIR</i>, <b>--getmaildir</b>=<i>DIR</i></dt> 
<dd>look in DIR for config/data files</dd> 
<dt><b>-r</b><i>FILE</i>, <b>--rcfile</b>=<i>FILE</i></dt> 
<dd>load configuration from FILE (may be given multiple times)</dd> 
<dt><b>--dump</b></dt> 
<dd>dump configuration and exit (debugging)</dd> 
<dt><b>--trace</b></dt> 
<dd>print extended trace information (extremely verbose)</dd> 
<dt><b>-i</b><i>FOLDER</i>, <b>--idle</b>=<i>FOLDER</i></dt> 
<dd>maintain connection and listen for new messages in <i>FOLDER</i><i></i>. This flag will only work if a single rc file is given, and will only work on IMAP connections where the server supports IMAP4 IDLE (RFC 2177).</dd>
</dl>
<p>The following options override any in the configuration file(s).</p>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>operate more verbosely (can be given multiple times)</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>do not print informational messages</dd> 
<dt><b>-d</b>, <b>--delete</b></dt> 
<dd>delete messages from server after retrieving</dd> 
<dt><b>-l</b>, <b>--dont-delete</b></dt> 
<dd>do not delete messages from server after retrieving</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>retrieve all messages</dd> 
<dt><b>-n</b>, <b>--new</b></dt> 
<dd>retrieve only unread messages</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Charles Cazabon and others.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;https://github.com/getmail6/getmail6/issues&gt;</p>
<p><b>IMPORTANT:</b> include the output of <b>getmail [options] --dump</b> with any bug report.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1998-2026 Charles Cazabon and others. <br/> This is free software; see the file COPYING for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>getmail</b> is maintained in HTML and plaintext formats. See the included files for details.</p>
