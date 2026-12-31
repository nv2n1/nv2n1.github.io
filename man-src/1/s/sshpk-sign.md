---

title: "sshpk-sign(1)"
name: "sshpk-sign"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sshpk-sign/"
description: "sshpk-sign – sign data using an SSH key"
---

<p>sshpk-sign – sign data using an SSH key</p> <h2>SYNOPSYS</h2>
<p><b>sshpk-sign</b> -i KEYPATH [OPTION...]</p> <h2>DESCRIPTION</h2>
<p>Takes in arbitrary bytes, and signs them using an SSH private key. The key can be of any type or format supported by the <b>sshpk</b> library, including the standard OpenSSH formats, as well as PEM PKCS#1 and PKCS#8.</p>
<p>The signature is printed out in Base64 encoding, unless the <b>--binary</b> or <b>-b</b> option is given.</p> <h2>EXAMPLES</h2>
<p>Signing with default settings:</p>
 <pre>$ printf 'foo' | sshpk-sign -i ~/.ssh/id_ecdsa
MEUCIAMdLS/vXrrtWFepwe...</pre> <p>Signing in SSH (RFC 4253) format (rather than the default ASN.1):</p>
 <pre>$ printf 'foo' | sshpk-sign -i ~/.ssh/id_ecdsa -t ssh
AAAAFGVjZHNhLXNoYTIt...</pre> <p>Saving the binary signature to a file:</p>
 <pre>$ printf 'foo' | sshpk-sign -i ~/.ssh/id_ecdsa \
                            -o signature.bin -b
$ cat signature.bin | base64
MEUCIAMdLS/vXrrtWFepwe...</pre> <h2>OPTIONS</h2>
<p><b>-v, --verbose</b> <br/> Print extra information about the key and signature to stderr when signing.</p>
<p><b>-b, --binary</b> <br/> Don't base64-encode the signature before outputting it.</p>
<p><b>-i KEY, --identity=KEY</b> <br/> Select the key to be used for signing. <b>KEY</b> must be a relative or absolute <br/> filesystem path to the key file. Any format supported by the <b>sshpk</b> library <br/> is supported, including OpenSSH formats and standard PEM PKCS.</p>
<p><b>-f PATH, --file=PATH</b> <br/> Input file to sign instead of stdin.</p>
<p><b>-o PATH, --out=PATH</b> <br/> Output file to save signature in instead of stdout.</p>
<p><b>-H HASH, --hash=HASH</b> <br/> Set the hash algorithm to be used for signing. This should be one of <b>sha1</b>, <br/> <b>sha256</b> or <b>sha512</b>. Some key types may place restrictions on which hash <br/> algorithms may be used (e.g. ED25519 keys can only use SHA-512).</p>
<p><b>-t FORMAT, --format=FORMAT</b> <br/> Choose the signature format to use, from <b>asn1</b>, <b>ssh</b> or <b>raw</b> (only for <br/> ED25519 signatures). The <b>asn1</b> format is the default, as it is the format <br/> used with TLS and typically the standard in most non-SSH libraries (e.g. <br/> OpenSSL). The <b>ssh</b> format is used in the SSH protocol and by the ssh-agent.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-sshpk-verify/">sshpk-verify</a>(1)</p> <h2>BUGS</h2>
<p>Report bugs at Github <i>https://github.com/arekinath/node-sshpk/issues</i></p>
