---
title: "sendEmail(1)"
name: "sendemail"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sendemail/"
description: "SendEmail – Lightweight, command line SMTP email client"
---

<p>SendEmail – Lightweight, command line SMTP email client</p> <h2>SYNOPSIS</h2>
<pre><code>SendEmail -f ADDRESS [options]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> ADDRESS</dt> 
<dd>from (sender) email address</dd>
<dd>* At least one recipient required via <b>-t</b>, <b>-cc</b>, or <b>-bcc</b> * Message body required via <b>-m</b>, STDIN, or <b>-o</b> message-file=FILE</dd> 
 
<dd>?Common:?</dd></dl>
<dl> 
<dt><b>-t</b> ADDRESS [ADDR ...]</dt> 
<dd>to email address(es)</dd> 
<dt><b>-u</b> SUBJECT</dt> 
<dd>message subject</dd> 
<dt><b>-m</b> MESSAGE</dt> 
<dd>message body</dd> 
<dt><b>-s</b> SERVER[:PORT]</dt> 
<dd>smtp mail relay, default is localhost:25</dd> 
<dt><b>-S</b> [SENDMAIL_PATH]</dt> 
<dd>use local sendmail utility (default: /usr/bin/sendmail) instead of network MTA</dd>
<dd>?Optional:?</dd></dl>
<dl> 
<dt><b>-a</b></dt> 
<dd>FILE [FILE ...] file attachment(s)</dd> 
<dt><b>-cc</b></dt> 
<dd>ADDRESS [ADDR ...] cc email address(es)</dd> 
<dt><b>-bcc</b> ADDRESS [ADDR ...]</dt> 
<dd>bcc email address(es)</dd>
<dd>?[32;1mParanormal:?[m</dd></dl>
<dl> 
<dt><b>-xu</b> USERNAME</dt> 
<dd>authentication user (for SMTP authentication)</dd> 
<dt><b>-xp</b> PASSWORD</dt> 
<dd>authentication password (for SMTP authentication)</dd> 
<dt><b>-l</b></dt> 
<dd>LOGFILE log to the specified file</dd> 
<dt><b>-v</b></dt> 
<dd>verbosity, use multiple times for greater effect</dd> 
<dt><b>-q</b></dt> 
<dd>be quiet (no stdout output)</dd> 
<dt><b>-o</b> NAME=VALUE</dt> 
<dd>see extended help topic &quot;misc&quot; for details</dd>
<dd>?Help:?</dd></dl>
<dl> 
<dt><b>--help</b> TOPIC</dt> 
<dd>The following extended help topics are available:</dd> 
<dt>addressing</dt> 
<dd>explain addressing and related options</dd> 
<dt>message</dt> 
<dd>explain message body input and related options</dd> 
<dt>misc</dt> 
<dd>explain <b>-xu</b>, <b>-xp</b>, and others</dd> 
<dt>networking</dt> 
<dd>explain <b>-s</b>, etc</dd> 
<dt>output</dt> 
<dd>explain logging and other output options  </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;http://bugs.debian.org/sendemail&gt;</p> <h2>AUTHOR</h2>
<p>sendemail was written by Brandon Zehm &lt;caspian@dotconf.net&gt; .</p>
<p>This manual page was written by Brandon Zehm and improved by Alejandro Garrido Mota &lt;garridomota@gmail.com&gt;, for the Debian project (and may be used by others).</p>
