---
title: "catchmail(1)"
name: "catchmail"
section: "1"
letter: "c"
url: "/docs/linux/man/1-catchmail/"
description: "catchmail – sendmail-like interface to forward mail to MailCatcher"
---

<p>catchmail – sendmail-like interface to forward mail to MailCatcher</p> <h2>SYNOPSIS</h2>
<pre><code>catchmail [options] [recipient ... ]</code></pre><h2>DESCRIPTION</h2>
<p>MailCatcher runs a super simple SMTP server which catches any message sent to it to display in a web interface. Run mailcatcher, set your favourite app to deliver to smtp://127.0.0.1:1025 instead of your default SMTP server, then check out <a href="http://127.0.0.1:1080">http://127.0.0.1:1080</a> to see the mail that's arrived so far.</p>
<p><b>catchmail</b> accepts messages and forwards them to the running <b>mailcatcher</b> instance.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> FROM</dt> 
<dd>Set the sending address</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help information</dd> 
<dt><b>--ip</b> IP, <b>--smtp-ip</b> IP</dt> 
<dd>Set the ip address of the mailcatcher service. Default: <b>127.0.0.1</b></dd> 
<dt><b>-oi</b></dt> 
<dd>Ignored for compatibility.</dd> 
<dt><b>-q</b></dt> 
<dd>Ignored for compatibility.</dd> 
<dt><b>--smtp-port</b> PORT</dt> 
<dd>Set the port of the mailcatcher service. Default: <b>1025</b></dd> 
<dt><b>-t</b></dt> 
<dd>Ignored for compatibility.</dd> 
<dt><b>-x</b>, <b>--no-exit</b></dt> 
<dd>Can't exit from the application</dd>
</dl> <h2>NOTES</h2>
<p>On <b>Debian</b> systems, the default mailcatcher configuration matches the SMTP IP and PORT defaults above.</p> <h2>SEE ALSO</h2>
<p><b>mailcatcher</b>(1)</p>
