---
title: "pius-report(1)"
name: "pius-report"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pius-report/"
description: "pius-report – PIUS (PGP Individual UID Signer) Report Tool"
---

<p>pius-report – PIUS (PGP Individual UID Signer) Report Tool</p> <h2>SYNOPSIS</h2>
<pre><code>pius-report [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>pius-report</b> sends out reminders to participants of a keysigning party, pointing out what they still need to do. The reminders are personalized.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-b</b> <i>PATH</i>, <b>--gpg-path=</b><i>PATH</i></dt> 
<dd>Path to gpg binary. [default: <i>/usr/bin/gpg</i>]</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Enable debugging output.</dd> 
<dt><b>-s</b> <i>KEYID</i>, <b>--signer=</b><i>KEYID</i></dt> 
<dd>The key you sign with.</dd> 
<dt><b>-r</b> <i>KEYRING</i>, <b>--keyring=</b><i>KEYRING</i></dt> 
<dd>Party keyring to use.</dd> 
<dt><b>-m</b> <i>EMAIL-ADDRESS</i>, <b>--mail=</b><i>EMAIL-ADDRESS</i></dt> 
<dd>Email the encrypted, signed keys to the respective email addresses. <i>EMAIL-ADDRESS</i> is the address to send from. See also <b>-H</b> and <b>-P</b>.</dd> 
<dt><b>-t</b> <i>TEMP-DIR</i>, <b>--tmp-dir=</b><i>TEMP-DIR</i></dt> 
<dd>Directory to put temporary stuff in. [default: none]</dd> 
<dt><b>-p</b> <i>NAME</i>, <b>--party=</b><i>NAME</i></dt> 
<dd>Name of the party. This will be printed in the emails sent. Only useful with -m.</dd> 
<dt><b>--no-refresh</b></dt> 
<dd>Do not refresh keys.</dd> 
<dt><b>-u</b> <i>USER</i>, <b>--mail-user=</b><i>USER</i></dt> 
<dd>Authenticate to the SMTP server with username <i>USER</i>. You will be prompted for the password.</dd> 
<dt><b>-S</b>, <b>--no-mail-tls</b></dt> 
<dd>Do not use STARTTLS when talking to the SMTP server.</dd> 
<dt><b>-P</b> <i>PORT</i>, <b>--mail-port=</b><i>PORT</i></dt> 
<dd><i>Port</i> of SMTP server. [default: 587]</dd> 
<dt><b>-O</b>, <b>--no-pgp-mime</b></dt> 
<dd>Do not use PGP/Mime when sending email.</dd> 
<dt><b>-n</b> <i>EMAIL-ADDRESS</i>, <b>--override-email=</b><i>EMAIL-ADDRESS</i></dt> 
<dd>Rather than send to the user, send to this address. Mostly useful for debugging.</dd> 
<dt><b>-M</b> <i>FILE</i>, <b>--mail-text=</b><i>FILE</i></dt> 
<dd>Use the text in <i>FILE</i> as the body of email when sending out emails instead of the default text. To see the default text use <b>--print-default-email</b>. Requires <b>-m</b>.</dd> 
<dt><b>-H</b> <i>HOSTNAME</i>, <b>--mail-host=</b><i>HOSTNAME</i></dt> 
<dd>Hostname of SMTP server. [default: <i>localhost</i>]</dd>
</dl> <h2>AUTHOR</h2>
<p>PIUS-REPORT was written by Phil Dibowitz &lt;phil@ipom.com&gt;</p>
<p>This manual page was written by Felix Lechner &lt;felix.lechner@gmail.com&gt; for the Debian project, but may be used by others.</p>
