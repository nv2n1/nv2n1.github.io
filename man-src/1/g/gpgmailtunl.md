---
title: "gpgmailtunl(1)"
name: "gpgmailtunl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpgmailtunl/"
description: "gpgmailtunl – Encrypts an email message into the body of another email."
---

<p>gpgmailtunl – Encrypts an email message into the body of another email.</p> <h2>SYNOPSIS</h2>
<pre><code>gpgmailtunl [options] --encrypt | --decrypt</code></pre><h2>DESCRIPTION</h2>
<p><b>gpgmailtunl</b> is a filter program that either encrypts an email message using the Gnu Privacy Guard and sends it to another recipient or decrypt an email message and forwards unencrypted to another destination.</p>
<p>It can be used to exchange emails across an open network between two trusted systems.</p> <h2>TYPICAL USAGE</h2>
<p>This program is intended to run from program like <b>procmail</b> or <b>sendmail</b> to create an email tunnel between two systems. Of course this is not as secure as using <b>gpg</b> as an end user program, it may be convenient in certain case.</p> <h2>ENCRYPTION</h2>
<p>To encapsulates an email within another you pipe the message to <b>gpgmailtunl</b>.</p> <h3>OPTIONS</h3>
<p>GetOptions( \%opt, &quot;encrypt&quot;, &quot;decrypt&quot;, &quot;sign&quot;, &quot;secret-file=s&quot;, 	 &quot;from=s&quot;, &quot;to=s&quot;, &quot;subject=s&quot;, &quot;homedir=s&quot;, &quot;local-user=s&quot;, 	 &quot;recipient=s&quot;, 	 ) <br/> or usage;</p>
<dl> 
<dt>to</dt> 
<dd>This is the address to which the encrypted message will be sent. This is the only required fields.</dd> 
<dt>recipient</dt> 
<dd>This sets the keyid that will be used to encrypt the outgoing message. If unset, <b>gpgmailtunl</b> will try to find a key matching the <b>to</b> option.</dd> 
<dt>subject</dt> 
<dd>Sets the subject of the outgoing message. This defaults to &quot;Encrypted mail&quot;.</dd> 
<dt>from</dt> 
<dd>Sets the From header line of the outgoing message which will contains the encrypted one. <b>sendmail</b> will provides a default one if this is not set.</dd> 
<dt>sign</dt> 
<dd>If this option is used, the outgoing message will be signed. In this case you should probably use to <b>local-user</b> and <b>secret-file</b> options.</dd> 
<dt>secret-file</dt> 
<dd>File from which the secret to unlock the private used to sign the message can be read.</dd> 
<dt>local-user</dt> 
<dd>The keyid of the user that should sign the outgoing message. The default user will be used if not specified.</dd> 
<dt>homedir</dt> 
<dd>Sets an alternate <b>gpg</b> home directory. (This is where the keyrings are stored.)</dd>
</dl> <h2>DECRYPTION</h2>
<p>To extract an email to be forwarded to the final user you pipe the encrypted email to <b>gpgmailtunl</b> using the <b>decrypt</b> switch.</p>
<p>Once decrypted, the encapsulated email message will be sent to the original destinator of the message.</p> <h3>OPTIONS</h3>
<dl> 
<dt>homedir</dt> 
<dd>Sets an alternate <b>gpg</b> home directory. (This is where the keyrings are stored.)</dd> 
<dt>secret-file</dt> 
<dd>File from which the secret to unlock the private used to decrypt the message can be read.</dd>
</dl> <h2>AUTHOR</h2>
<p>Francis J. Lacoste &lt;francis.lacoste@iNsu.COM&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999, 2000 iNsu Innovations Inc.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1) <b>gpgmailtunl</b>(1) <b>GnuPG</b>(3)</p>
