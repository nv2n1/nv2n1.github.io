---

title: "getmail_fetch(1)"
name: "getmail_fetch"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getmail_fetch/"
description: "getmail_fetch – retrieve messages from one or more POP3 or POP3-over-SSL mailboxes and deliver to a maildir, mboxrd-format mbox file, or external MDA"
---

<p>getmail_fetch – retrieve messages from one or more POP3 or POP3-over-SSL mailboxes and deliver to a maildir, mboxrd-format mbox file, or external MDA</p> <h2>SYNOPSIS</h2>
<pre><code>getmail_fetch [OPTIONS] SERVER USERNAME PASSWORD DESTINATION</code></pre><h2>DESCRIPTION</h2>
<p>getmail_fetch retrieves messages from POP3 or POP3-over-SSL mailboxes and delivers to a maildir, mboxrd, or external MDA. This command is intended primarily for scripting, and as such does not require a client-side configuration file, and does not record any state.</p>
<p>The <i>DESTINATION</i> argument is interpreted as follows:</p>
<p>If it begins with a dot or a slash and ends with a slash, it is assumed to be a path to a maildir.</p>
<p>If it begins with a dot or a slash and does not end with a slash, it is assumed to be a path to an mboxrd file.</p>
<p>If it begins with a pipe, it is assumed to be a path to an external MDA command. Note that arguments can be included in this string by separating them by whitespace; untrusted data <b>must not</b> be used in constructing this string.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show a short usage summary and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>output information messages while running</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>output only on error</dd> 
<dt><b>-m</b><i>FILE</i>, <b>--message</b>=<i>FILE</i></dt> 
<dd>read well-formatted RFC822 message from FILE and deliver prior to connecting to POP server</dd> 
<dt><b>-p</b><i>PORT</i>, <b>--port</b>=<i>PORT</i></dt> 
<dd>use port PORT instead of default (POP3: 110, POP3-over-SSL: 995)</dd> 
<dt><b>-d</b>, <b>--delete</b></dt> 
<dd>delete messages from server after delivery</dd> 
<dt><b>-t</b><i>TIMEOUT</i>, <b>--timeout</b>=<i>TIMEOUT</i></dt> 
<dd>use timeout of TIMEOUT seconds instead of default 180</dd> 
<dt><b>-a</b>, <b>--apop</b></dt> 
<dd>use APOP authentication</dd> 
<dt><b>-s</b>, <b>--ssl</b></dt> 
<dd>use POP3-over-SSL</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Charles Cazabon and others.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;https://github.com/getmail6/getmail6/issues&gt;</p>
<p><b>IMPORTANT:</b> include the output of <b>getmail [options] --dump</b> with any bug report.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1998-2026 Charles Cazabon and others. <br/> This is free software; see the file COPYING for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>getmail</b> is maintained in HTML and plaintext formats. See the included files for details.</p>
