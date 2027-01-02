---
title: "fs_getcrypt(1)"
name: "fs_getcrypt"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_getcrypt/"
description: "fs_getcrypt – Displays the state of encryption for AFS file transfers"
---

<p>fs_getcrypt – Displays the state of encryption for AFS file transfers</p> <h2>SYNOPSIS</h2>
<pre><code>fs getcrypt [-help]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fs getcrypt</b> command shows the status of network traffic encryption for file traffic in the AFS client. This encryption applies to file traffic going to and coming from the AFS server for users with valid tokens. The complement of this command is <b>fs setcrypt</b> which sets the status of encryption on the client.</p> <h2>CAUTIONS</h2>
<p>AFS uses an encryption scheme called fcrypt, based on but slightly weaker than DES. Because fcrypt and DES are obsolete, the user must decide how much to trust the encryption. Consider using a Virtual Private Network at the IP level if better encryption is needed.</p>
<p>Encrypting file traffic requires a token. Unauthenticated connections or connections authorized via IP-based ACLs will not be encrypted even when encryption is turned on.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>If encryption is enabled, the output is:</p>

<pre>   Security level is currently crypt (data security).
</pre>
<p>If encryption if disabled, the output is:</p>

<pre>   Security level is currently clear.
</pre> <h2>EXAMPLES</h2>
<p>There is only one way to invoke <b>fs getcrypt</b>:</p>

<pre>   % fs getcrypt
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>No special privileges are required for this command.</p> <h2>SEE ALSO</h2>
<p><b>fs_setcrypt</b>(1)</p>
<p>The description of the fcrypt encryption mechanism at &lt;http://surfvi.com/~ota/fcrypt-paper.txt&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007 Jason Edgecombe &lt;jason@rampaginggeek.com&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Jason Edgecombe for OpenAFS.</p>
