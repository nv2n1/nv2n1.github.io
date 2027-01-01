---
title: "calibre-smtp(1)"
name: "calibre-smtp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-calibre-smtp/"
description: "calibre-smtp – calibre-smtp"
---

<p>calibre-smtp – calibre-smtp</p> 
<pre>calibre-smtp [options] [from to text]
</pre>
<p>Send mail using the SMTP protocol. <b>calibre-smtp</b> has two modes of operation. In the compose mode you specify from to and text and these are used to build and send an email message. In the filter mode, <b>calibre-smtp</b> reads a complete email message from STDIN and sends it.</p>
<p>text is the body of the email message. If text is not specified, a complete email message is read from STDIN. from is the email address of the sender and to is the email address of the recipient. When a complete email is read from STDIN, from and to are only used in the SMTP negotiation, the message headers are not modified.</p>
<p>Whenever you pass arguments to <b>calibre-smtp</b> that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <h2>[OPTIONS]</h2> <dl> 
<dt><b>--fork, -f</b></dt> 
<dd>Fork and deliver message in background. If you use this option, you should also use <b>--outbox</b> to handle delivery failures.</dd>
</dl><dl> 
<dt><b>--help, -h</b></dt> 
<dd>show this help message and exit</dd>
</dl><dl> 
<dt><b>--localhost, -l</b></dt> 
<dd>Host name of localhost. Used when connecting to SMTP server.</dd>
</dl><dl> 
<dt><b>--outbox, -o</b></dt> 
<dd>Path to maildir folder to store failed email messages in.</dd>
</dl><dl> 
<dt><b>--timeout, -t</b></dt> 
<dd>Timeout for connection</dd>
</dl><dl> 
<dt><b>--verbose, -v</b></dt> 
<dd>Be more verbose</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>show program<b>'</b>s version number and exit</dd>
</dl><h3>COMPOSE MAIL</h3>
<p>Options to compose an email. Ignored if text is not specified</p> <dl> 
<dt><b>--attachment, -a</b></dt> 
<dd>File to attach to the email</dd>
</dl><dl> 
<dt><b>--subject, -s</b></dt> 
<dd>Subject of the email</dd>
</dl><h3>SMTP RELAY</h3>
<p>Options to use an SMTP relay server to send mail. calibre will try to send the email directly unless --relay is specified.</p> <dl> 
<dt><b>--cafile</b></dt> 
<dd>Path to a file of concatenated CA certificates in PEM format, used to verify the server certificate when using TLS. By default, the system CA certificates are used.</dd>
</dl><dl> 
<dt><b>--dont-verify-server-certificate</b></dt> 
<dd>Do not verify the server certificate when connecting using TLS. This used to be the default behavior in calibre versions before 3.27. If you are using a relay with a self-signed or otherwise invalid certificate, you can use this option to restore the pre 3.27 behavior</dd>
</dl><dl> 
<dt><b>--encryption-method, -e</b></dt> 
<dd>Encryption method to use when connecting to relay. Choices are TLS, SSL and NONE. Default is TLS. WARNING: Choosing NONE is highly insecure</dd>
</dl><dl> 
<dt><b>--password, -p</b></dt> 
<dd>Password for relay</dd>
</dl><dl> 
<dt><b>--port</b></dt> 
<dd>Port to connect to on relay server. Default is to use 465 if encryption method is SSL and 25 otherwise.</dd>
</dl><dl> 
<dt><b>--relay, -r</b></dt> 
<dd>An SMTP relay server to use to send mail.</dd>
</dl><dl> 
<dt><b>--username, -u</b></dt> 
<dd>Username for relay</dd>
</dl><h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>Kovid Goyal</p>
