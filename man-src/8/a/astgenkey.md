---
title: "astgenkey(8)"
name: "astgenkey"
section: "8"
letter: "a"
url: "/docs/linux/man/8-astgenkey/"
description: "astgenkey – generates keys for for Asterisk IAX2 RSA authentication"
---

<p><b>astgenkey - generates keys for for Asterisk IAX2 RSA authentication</b></p> <h2>SYNOPSIS</h2>
<pre><code>astgenkey [ -q ] [ -n ] [ keyname ]</code></pre><h2>DESCRIPTION</h2>
<p><b>astgenkey</b> This script generates an RSA private and public key pair in PEM format for use by Asterisk. The private key should be kept a secret, as it can be used to fake your system's identity. Thus by default (without the option <i>-n</i> ) the script will create a passphrase-encrypted copy of your secret key: without entering the passphrase you won't be able to use it.</p>
<p>However if you want to use such a key with Asterisk, you'll have to start it interactively, because the scripts that start asterisk can't use that encrypted key.</p>
<p>The key is identified by a name. If you don't write the name on the command-line you'll be prompted for one. The outputs of the script are:</p>
<p><i>name<b>.pub</b></i></p>
<p>The public key: not secret. Send this to the other side.</p>
<p><i>name<b>.key</b></i></p>
<p>The private key: secret.</p>
<p>Those files should be copied to <i>/var/lib/asterisk/keys</i></p>
<p>(The private key: on your system. The public key: on other systems)</p>
<p>To see the currently-installed keys from the asterisk CLI, use the command</p>

<p>keys show</p>
 <h2>OPTIONS</h2>
<p><b>-q</b></p>
<p>Run quietly.</p>
<p><b>-n</b></p>
<p>Don't encrypt the private key.</p>
 <h2>SECURITY</h2>
<p>The keys are created, using the umask of the user running the command. To create the keys in a secure manner, you should check to ensure that your umask is first set to disallow the private key from being world- readable, such as with the following commands:</p>
<p><i>umask 0066</i></p>
<p><i>astgenkey yourkey</i></p>
<p>And then make the key accessible to Asterisk (assuming you run it as user &quot;asterisk&quot;).</p>
<p> <br/> chown asterisk /var/lib/asterisk/keys/yourname.*</p>
 <h2>FILES</h2>
<p><i>/var/lib/asterisk/keys</i></p>

 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-asterisk/">asterisk</a>(8), genrsa(1), rsa(1),</p>
<p>http://www.voip-info.org/wiki-Asterisk+iax+rsa+auth</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Tzafrir Cohen &lt;tzafrir.cohen@xorcom.com&gt; Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-2.</p>
