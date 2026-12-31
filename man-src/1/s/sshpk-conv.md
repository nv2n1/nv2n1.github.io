---

title: "sshpk-conv(1)"
name: "sshpk-conv"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sshpk-conv/"
description: "sshpk-conv – convert between key formats"
---

<p>sshpk-conv – convert between key formats</p> <h2>SYNOPSYS</h2>
<p><b>sshpk-conv</b> -t FORMAT [FILENAME] [OPTIONS...]</p>
<p><b>sshpk-conv</b> -i [FILENAME] [OPTIONS...]</p> <h2>DESCRIPTION</h2>
<p>Reads in a public or private key and converts it between different formats, particularly formats used in the SSH protocol and the well-known PEM PKCS#1/7 formats.</p>
<p>In the second form, with the <b>-i</b> option given, identifies a key and prints to stderr information about its nature, size and fingerprint.</p> <h2>EXAMPLES</h2>
<p>Assume the following SSH-format public key in <b>id_ecdsa.pub</b>:</p>
 <pre>ecdsa-sha2-nistp256 AAAAE2VjZHNhLXNoYTI...9M/4c4= user@host</pre> <p>Identify it with <b>-i</b>:</p>
 <pre>$ sshpk-conv -i id_ecdsa.pub
id_ecdsa: a 256 bit ECDSA public key
ECDSA curve: nistp256
Comment: user@host
Fingerprint:
  SHA256:vCNX7eUkdvqqW0m4PoxQAZRv+CM4P4fS8+CbliAvS4k
  81:ad:d5:57:e5:6f:7d:a2:93:79:56:af:d7:c0:38:51</pre> <p>Convert it to <b>pkcs8</b> format, for use with e.g. OpenSSL:</p>
 <pre>$ sshpk-conv -t pkcs8 id_ecdsa
-----BEGIN PUBLIC KEY-----
MFkwEwYHKoZIzj0CAQYIKoZIzj0DAQcDQgAEAsA4R6N6AS3gzaPBeLjG2ObSgUsR
zOt+kWJoijLnw3ZMYUKmAx+lD0I5XUxdrPcs1vH5f3cn9TvRvO9L0z/hzg==
-----END PUBLIC KEY-----</pre> <p>Retrieve the public half of a private key:</p>
 <pre>$ openssl genrsa 2048 | sshpk-conv -t ssh -c foo@bar
ssh-rsa AAAAB3NzaC1yc2EAAA...koK7 foo@bar</pre> <p>Convert a private key to PKCS#1 (OpenSSL) format from a new-style OpenSSH key format (the <b>ssh-keygen -o</b> format):</p>
 <pre>$ ssh-keygen -o -f foobar
...
$ sshpk-conv -p -t pkcs1 foobar
-----BEGIN RSA PRIVATE KEY-----
MIIDpAIBAAKCAQEA6T/GYJndb1TRH3+NL....
-----END RSA PRIVATE KEY-----</pre> <h2>OPTIONS</h2>
<p><b>-i, --identify</b> <br/> Instead of converting the key, output identifying information about it to <br/> stderr, including its type, size and fingerprints.</p>
<p><b>-p, --private</b> <br/> Treat the key as a private key instead of a public key (the default). If you <br/> supply <b>sshpk-conv</b> with a private key and do not give this option, it will <br/> extract only the public half of the key from it and work with that.</p>
<p><b>-f PATH, --file=PATH</b> <br/> Input file to take the key from instead of stdin. If a filename is supplied <br/> as a positional argument, it is equivalent to using this option.</p>
<p><b>-o PATH, --out=PATH</b> <br/> Output file name to use instead of stdout.</p>
<p><b>-T FORMAT, --informat=FORMAT</b></p>
<p><b>-t FORMAT, --outformat=FORMAT</b> <br/> Selects the input and output formats to be used (see FORMATS, below).</p>
<p><b>-c TEXT, --comment=TEXT</b> <br/> Sets the key comment for the output file, if supported.</p> <h2>FORMATS</h2>
<p>Currently supported formats:</p>
<p><b>pem, pkcs1</b> <br/> The standard PEM format used by older OpenSSH and most TLS libraries such as <br/> OpenSSL. The classic <b>id_rsa</b> file is usually in this format. It is an ASN.1 <br/> encoded structure, base64-encoded and placed between PEM headers.</p>
<p><b>ssh</b> <br/> The SSH public key text format (the format of an <b>id_rsa.pub</b> file). A single <br/> line, containing 3 space separated parts: the key type, key body and optional <br/> key comment.</p>
<p><b>pkcs8</b> <br/> A newer PEM format, usually used only for public keys by TLS libraries such <br/> as OpenSSL. The ASN.1 structure is more generic than that of <b>pkcs1</b>.</p>
<p><b>openssh</b> <br/> The new <b>ssh-keygen -o</b> format from OpenSSH. This can be mistaken for a PEM <br/> encoding but is actually an OpenSSH internal format.</p>
<p><b>rfc4253</b> <br/> The internal binary format of keys when sent over the wire in the SSH <br/> protocol. This is also the format that the <b>ssh-agent</b> uses in its protocol.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1), openssl(1)</p> <h2>BUGS</h2>
<p>Encrypted (password-protected) keys are not supported.</p>
<p>Report bugs at Github <i>https://github.com/arekinath/node-sshpk/issues</i></p>
