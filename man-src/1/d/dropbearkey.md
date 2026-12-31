---

title: "dropbearkey(1)"
name: "dropbearkey"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dropbearkey/"
description: "dropbearkey – create private keys for the use with dropbear(8) or dbclient(1)"
---

<p><code>dropbearkey</code> – create private keys for the use with <a href="/docs/linux/man/8-dropbear/">dropbear</a>(8) or <a href="/docs/linux/man/1-dbclient/">dbclient</a>(1)</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dropbearkey</code></td> <td><code>-t</code> <var>type</var> <code>-f</code> <var>file</var> [<code>-s</code> <var>bits</var>] [<code>-y</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>dropbearkey</code> generates a <code>RSA</code>, <code>DSS</code>, <code>ECDSA</code>, or <code>Ed25519</code> format SSH private key, and saves it to a file for the use with the Dropbear client or server. Note that some SSH implementations use the term “DSA” rather than “DSS”, they mean the same thing.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-t</code> <var>type</var></dt> 
<dd>Type of key to generate. Must be one of <code>rsa</code>, <code>ecdsa</code>, <code>ed25519</code>, or <code>dss</code>.</dd> 
<dt><code>-f</code> <var>file</var></dt> 
<dd>Write the secret key to the file <var>file</var>. For client authentication ~/.ssh/id_dropbear is loaded by default</dd> 
<dt><code>-s</code> <var>bits</var></dt> 
<dd>Set the key size to <var>bits</var> bits, should be multiple of 8 (optional).</dd> 
<dt><code>-y</code></dt> 
<dd>Just print the publickey and fingerprint for the private key in <var>file</var>.</dd>
</dl> <h2>NOTES</h2>
<p>The program <a href="/docs/linux/man/1-dropbearconvert/">dropbearconvert</a>(1) can be used to convert between Dropbear and OpenSSH key formats.</p>
<p>Dropbear does not support encrypted keys.</p> <h2>EXAMPLES</h2>
<p>generate a host-key:</p> <pre># dropbearkey -t rsa -f /etc/dropbear/dropbear_rsa_host_key</pre> <p>extract a public key suitable for authorized_keys from private key:</p> <pre># dropbearkey -y -f id_rsa | grep &quot;^ssh-rsa &quot; &gt;&gt; authorized_keys</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dbclient/">dbclient</a>(1), <a href="/docs/linux/man/1-dropbearconvert/">dropbearconvert</a>(1), <a href="/docs/linux/man/8-dropbear/">dropbear</a>(8)</p>
<p><a href="https://matt.ucc.asn.au/dropbear/dropbear.html">https://matt.ucc.asn.au/dropbear/dropbear.html</a></p> <h2>AUTHORS</h2>
<p>Matt Johnston &lt;<a href="mailto:matt@ucc.asn.au">matt@ucc.asn.au</a>&gt;. <br/> Gerrit Pape &lt;<a href="mailto:pape@smarden.org">pape@smarden.org</a>&gt; wrote this manual page.</p>
