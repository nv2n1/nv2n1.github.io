---
title: "mpopd(1)"
name: "mpopd"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpopd/"
description: "mpopd – A minimal POP3 server"
---

<p>mpopd – A minimal POP3 server</p> <h2>SYNOPSIS</h2>
<pre><code>mpopd [option...]</code></pre><h2>DESCRIPTION</h2>
<p>Mpopd is a minimal POP3 server that delivers mails from a local mailbox in maildir format. It can be used by end users as a way to handle incoming mail via mpop with mail clients that insist on using POP3. See the EXAMPLES section below. <br/> Mpopd listens on 127.0.0.1 port 1100 by default, but can also run without its own network sockets in inetd mode, where it handles a single POP3 session on standard input / output. <br/> To prevent abuse, mpopd will allow only a limited number of concurrent POP3 sessions, and an authentication failure occurrs, future authentication requests in any POP3 session will (for a limited duration) only be answered after a small delay.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--version</dt> 
<dd>Print version information</dd> 
<dt>--help</dt> 
<dd>Print help</dd> 
<dt>--inetd</dt> 
<dd>Start single POP3 session on stdin/stdout</dd> 
<dt>--interface=<i>ip</i></dt> 
<dd>Listen on the given IPv6 or IPv4 address instead of 127.0.0.1</dd> 
<dt>--port=<i>number</i></dt> 
<dd>Listen on the given port number instead of 25</dd> 
<dt>--log=<i>none</i>|<i>syslog</i>|<i>filename</i></dt> 
<dd>Set logging: none (default), syslog, or logging to the given file.</dd> 
<dt>--auth=<i>user</i>[,<i>passwordeval</i>]</dt> 
<dd>Require authentication with this user name. The password will be retrieved from the given <i>passwordeval</i> command (this works just like passwordeval in mpop) or, if none is given, from the key ring or, if that fails, from a prompt.</dd> 
<dt>--maildir=<i>dir</i></dt> 
<dd>Use this maildir as the mailbox.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>Using mpopd to handle incoming mail for a POP3-based mail client</b> <br/> Some mail clients cannot get incoming mail from local files and instead insist on using a POP3 server. You can configure mpopd to be that POP3 server and serve your incoming mail from a local maildir folder. <br/> (Similarly, some mail clients cannot send outgoing mail via a program such as msmtp and instead insist on using an SMTP server. You can configure msmtpd to be that SMTP server and hand the mail over to msmtp. See the relevant section in the msmtp manual.) <br/> For this purpose, mpopd should listen on an unprivileged port, e.g. 1100 (the default). A mailbox is defined using first the <i>--auth</i> option to set a user name and password and then using the <i>--maildir</i> option to specify the maildir folder that holds the incoming mail. Multiple such option pairs can be used to define multiple mailboxes, e.g. from different remote mail accounts. Programs such as mpop can deliver new mail into the maildir folders at any time, but as long as mpopd is running no other programs may alter or remove mails from these folders. <br/> Let's use the user name <i>mpopd-user</i>. You have two options to manage the password:</p>
<dl> 
 
<dd>Store the password in your key ring, e.g. with <i>secret-tool store --label=mpopd host localhost service pop3 user mpopd-user</i>. In this case, use the mpopd option <i>--auth=mpopd-user</i>.</dd> 
 
<dd>Store the password in an encrypted file and use the passwordeval mechanism. Example for gpg: <i>mpopd ... --auth=mpopd-user,'gpg -q -d ~/.mpopd-password.gpg'</i></dd>
</dl>
<p>The complete command then is (using the keyring): <i>mpopd --auth=mpopd-user --maildir=/path/to/your/maildir/folder</i> <br/> The mail client software must then be configured to use <i>localhost</i> at port <i>1100</i> for incoming mail via POP3, and to use authentication with user <i>mpopd-user</i> and the password you chose. The mail client will probably complain that the POP3 server does not support TLS, but in this special case that is ok since all communication between your mail client and mpopd will stay on the local machine.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mpop/">mpop</a>(1)</b></p>
