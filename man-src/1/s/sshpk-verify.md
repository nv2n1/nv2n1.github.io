---

title: "sshpk-verify(1)"
name: "sshpk-verify"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sshpk-verify/"
description: "sshpk-verify – verify a signature on data using an SSH key"
---

<p> sshpk-verify &#8211; verify a signature on data using an SSH key </p>
<h2>SYNOPSYS</h2>
<p> <code>sshpk-verify</code> -i KEYPATH -s SIGNATURE [OPTION&#8230;]</p>
<h2>DESCRIPTION</h2>
<p> Takes in arbitrary bytes and a Base64-encoded signature, and verifies that the signature was produced by the private half of the given SSH public key.</p>
<h2>EXAMPLES</h2>
<dl>
<dd>
<pre>
$ printf 'foo' | sshpk-verify -i ~/.ssh/id_ecdsa -s MEUCIQCYp...
OK
$ printf 'foo' | sshpk-verify -i ~/.ssh/id_ecdsa -s GARBAGE...
NOT OK
</pre>
</dd></dl>
<h2>EXIT STATUS</h2>
<p> <code>0</code><br/>
&nbsp;&nbsp;Signature validates and matches the key. </p>
<p> <code>1</code><br/>
&nbsp;&nbsp;Signature is parseable and the correct length but does not match the key or<br/>
&nbsp;&nbsp;otherwise is invalid. </p>
<p> <code>2</code><br/>
&nbsp;&nbsp;The signature or key could not be parsed. </p>
<p> <code>3</code><br/>
&nbsp;&nbsp;Invalid commandline options were supplied.</p>
<h2>OPTIONS</h2>
<p> <code>-v, --verbose</code><br/>
&nbsp;&nbsp;Print extra information about the key and signature to stderr when verifying. </p>
<p> <code>-i KEY, --identity=KEY</code><br/>
&nbsp;&nbsp;Select the key to be used for verification.&nbsp;<code>KEY</code>&nbsp;must be a relative or<br/>
&nbsp;&nbsp;absolute filesystem path to the key file. Any format supported by the&nbsp;<code>sshpk</code><br/>
&nbsp;&nbsp;library is supported, including OpenSSH formats and standard PEM PKCS. </p>
<p> <code>-s BASE64, --signature=BASE64</code><br/>
&nbsp;&nbsp;Supplies the base64-encoded signature to be verified. </p>
<p> <code>-f PATH, --file=PATH</code><br/>
&nbsp;&nbsp;Input file to verify instead of stdin. </p>
<p> <code>-H HASH, --hash=HASH</code><br/>
&nbsp;&nbsp;Set the hash algorithm to be used for signing. This should be one of&nbsp;<code>sha1</code>,<br/>
&nbsp;&nbsp;<code>sha256</code>&nbsp;or&nbsp;<code>sha512</code>. Some key types may place restrictions on which hash<br/>
&nbsp;&nbsp;algorithms may be used&nbsp;(e.g. ED25519 keys can only use SHA-512). </p>
<p> <code>-t FORMAT, --format=FORMAT</code><br/>
&nbsp;&nbsp;Choose the signature format to use, from&nbsp;<code>asn1</code>,&nbsp;<code>ssh</code>&nbsp;or&nbsp;<code>raw</code>&nbsp;(only for<br/>
&nbsp;&nbsp;ED25519 signatures). The&nbsp;<code>asn1</code>&nbsp;format is the default, as it is the format<br/>
&nbsp;&nbsp;used with TLS and typically the standard in most non-SSH libraries&nbsp;(e.g.<br/>
&nbsp;&nbsp;OpenSSL). The&nbsp;<code>ssh</code>&nbsp;format is used in the SSH protocol and by the ssh-agent.</p>
<h2>SEE ALSO</h2>
<p> <a href="/docs/linux/man/1-sshpk-sign/">sshpk-sign</a>(1)</p>
<h2>BUGS</h2>
<p> Report bugs at Github <i><a rel="nofollow" href="https://github.com/arekinath/node-sshpk/issues">https://github.com/arekinath/node-sshpk/issues</a></i> </p>
