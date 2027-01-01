---

title: "sshpk-verify(1)"
name: "sshpk-verify"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sshpk-verify/"
description: "sshpk-verify – verify a signature on data using an SSH key"
---

<p>sshpk-verify – verify a signature on data using an SSH key</p> <h2>SYNOPSYS</h2>
<p><b>sshpk-verify</b> -i KEYPATH -s SIGNATURE [OPTION...]</p> <h2>DESCRIPTION</h2>
<p>Takes in arbitrary bytes and a Base64-encoded signature, and verifies that the signature was produced by the private half of the given SSH public key.</p> <h2>EXAMPLES</h2> <pre>$ printf 'foo' | sshpk-verify -i ~/.ssh/id_ecdsa -s MEUCIQCYp...
OK
$ printf 'foo' | sshpk-verify -i ~/.ssh/id_ecdsa -s GARBAGE...
NOT OK</pre> <h2>EXIT STATUS</h2>
<p><b>0</b> <br/> Signature validates and matches the key.</p>
<p><b>1</b> <br/> Signature is parseable and the correct length but does not match the key or <br/> otherwise is invalid.</p>
<p><b>2</b> <br/> The signature or key could not be parsed.</p>
<p><b>3</b> <br/> Invalid commandline options were supplied.</p> <h2>OPTIONS</h2>
<p><b>-v, --verbose</b> <br/> Print extra information about the key and signature to stderr when verifying.</p>
<p><b>-i KEY, --identity=KEY</b> <br/> Select the key to be used for verification. <b>KEY</b> must be a relative or <br/> absolute filesystem path to the key file. Any format supported by the <b>sshpk</b> <br/> library is supported, including OpenSSH formats and standard PEM PKCS.</p>
<p><b>-s BASE64, --signature=BASE64</b> <br/> Supplies the base64-encoded signature to be verified.</p>
<p><b>-f PATH, --file=PATH</b> <br/> Input file to verify instead of stdin.</p>
<p><b>-H HASH, --hash=HASH</b> <br/> Set the hash algorithm to be used for signing. This should be one of <b>sha1</b>, <br/> <b>sha256</b> or <b>sha512</b>. Some key types may place restrictions on which hash <br/> algorithms may be used (e.g. ED25519 keys can only use SHA-512).</p>
<p><b>-t FORMAT, --format=FORMAT</b> <br/> Choose the signature format to use, from <b>asn1</b>, <b>ssh</b> or <b>raw</b> (only for <br/> ED25519 signatures). The <b>asn1</b> format is the default, as it is the format <br/> used with TLS and typically the standard in most non-SSH libraries (e.g. <br/> OpenSSL). The <b>ssh</b> format is used in the SSH protocol and by the ssh-agent.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-sshpk-sign/">sshpk-sign</a>(1)</p> <h2>BUGS</h2>
<p>Report bugs at Github <i>https://github.com/arekinath/node-sshpk/issues</i></p>
