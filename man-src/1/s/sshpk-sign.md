---

title: "sshpk-sign(1)"
name: "sshpk-sign"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sshpk-sign/"
description: "sshpk-sign – sign data using an SSH key"
---

<p> sshpk-sign &#8211; sign data using an SSH key </p>
<h2>SYNOPSYS</h2>
<p> <code>sshpk-sign</code> -i KEYPATH [OPTION&#8230;]</p>
<h2>DESCRIPTION</h2>
<p> Takes in arbitrary bytes, and signs them using an SSH private key. The key can be of any type or format supported by the <code>sshpk</code> library, including the standard OpenSSH formats, as well as PEM PKCS#1 and PKCS#8. </p>
<p> The signature is printed out in Base64 encoding, unless the <code>--binary</code> or <code>-b</code> option is given.</p>
<h2>EXAMPLES</h2>
<p> Signing with default settings: </p>
<dl>
<dd>
<pre>
$ printf 'foo' | sshpk-sign -i ~/.ssh/id_ecdsa
MEUCIAMdLS/vXrrtWFepwe...
</pre>
</dd></dl>
<p> Signing in SSH (RFC 4253) format (rather than the default ASN.1): </p>
<dl>
<dd>
<pre>
$ printf 'foo' | sshpk-sign -i ~/.ssh/id_ecdsa -t ssh
AAAAFGVjZHNhLXNoYTIt...
</pre>
</dd></dl>
<p> Saving the binary signature to a file: </p>
<dl>
<dd>
<pre>
$ printf 'foo' | sshpk-sign -i ~/.ssh/id_ecdsa \
                            -o signature.bin -b
$ cat signature.bin | base64
MEUCIAMdLS/vXrrtWFepwe...
</pre>
</dd></dl>
<h2>OPTIONS</h2>
<p> <code>-v, --verbose</code><br/>
&nbsp;&nbsp;Print extra information about the key and signature to stderr when signing. </p>
<p> <code>-b, --binary</code><br/>
&nbsp;&nbsp;Don&#8217;t base64-encode the signature before outputting it. </p>
<p> <code>-i KEY, --identity=KEY</code><br/>
&nbsp;&nbsp;Select the key to be used for signing.&nbsp;<code>KEY</code>&nbsp;must be a relative or absolute<br/>
&nbsp;&nbsp;filesystem path to the key file. Any format supported by the&nbsp;<code>sshpk</code>&nbsp;library<br/>
&nbsp;&nbsp;is supported, including OpenSSH formats and standard PEM PKCS. </p>
<p> <code>-f PATH, --file=PATH</code><br/>
&nbsp;&nbsp;Input file to sign instead of stdin. </p>
<p> <code>-o PATH, --out=PATH</code><br/>
&nbsp;&nbsp;Output file to save signature in instead of stdout. </p>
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
<p> <a href="/docs/linux/man/1-sshpk-verify/">sshpk-verify</a>(1)</p>
<h2>BUGS</h2>
<p> Report bugs at Github <i><a rel="nofollow" href="https://github.com/arekinath/node-sshpk/issues">https://github.com/arekinath/node-sshpk/issues</a></i> </p>
