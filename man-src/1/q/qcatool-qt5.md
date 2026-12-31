---

title: "qcatool-qt5(1)"
name: "qcatool-qt5"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qcatool-qt5/"
description: "qcatool – command line tool for the Qt Cryptographic Architecture"
---

<p>qcatool – command line tool for the Qt Cryptographic Architecture</p>
 <h2>DESCRIPTION</h2>
<p>qcatool is a command line tool for performing various cryptographic operations with the Qt Cryptographic Architecture (QCA). qcatool can also be used for testing and debugging QCA.</p>
 <h2>USAGE</h2>
<p>qcatool has a range of options and commands. You only ever get to use one command, but you may use several, one or no options.</p>
 <h2>OPTIONS</h2>
<p>As noted above, these are all optional, and may be combined.</p>
<dl> 
<dt><b>--pass</b>=PASSWORD</dt> 
<dd>Specify the password to use. This is probably a bad idea except for testing, because anyone can read the arguments to a command line application.</dd> 
<dt><b>--newpass</b>=PASSWORD</dt> 
<dd>Specify the new password to use for password change with the <b>key changepass</b> and <b>keybundle changepass</b> commands. This is probably a bad idea except for testing, because anyone can read the arguments to a command line application.</dd> 
<dt><b>--nonroots</b>=CERTIFICATES</dt> 
<dd>Specify additional certificates, not trusted, but which may be used in the trust path if appropriate trust can be established.</dd> 
<dt><b>--roots</b>=CERTIFICATES</dt> 
<dd>Specify additional certificates which can be used as trusted (root) certificates.</dd> 
<dt><b>--nosys</b></dt> 
<dd>Disable use of the standard root certificates that are provided by the operating system.</dd> 
<dt><b>--noprompt</b></dt> 
<dd>Disable prompting for passwords/passphrases. If you do not provide the passphrase on the command line (with <b>--pass</b> or <b>--newpass</b>) this will cause qcatool to abort the command if a password/passphrase is required.</dd> 
<dt><b>--ordered</b></dt> 
<dd>If outputting certificate information fields (Distinguished Name and Subject Alternative Name), show them in same the order that they are present in the certificate rather than in a friendly sorted order.</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable additional output to aid debugging.</dd> 
<dt><b>--log-file=FILENAME</b></dt> 
<dd>Log to the specified file.</dd> 
<dt><b>--log-level=LEVEL</b></dt> 
<dd>Log at the specified level. The log level can be between 0 (none) and 8 (most).</dd> 
<dt><b>--nobundle</b></dt> 
<dd>When S/MIME signing, do not bundle the signer's certificate chain inside the signature. This results in a smaller signature output, but requires the recipient to have all of the necessary certificates in order to verify it.  </dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>help</b>, <b>--help</b>, <b>-h</b></dt> 
<dd>Output usage (help) information.</dd> 
<dt><b>version</b>, <b>--version</b>, <b>-v</b></dt> 
<dd>Output version information.</dd> 
<dt><b>plugins</b></dt> 
<dd>List available plugins. Use the <b>--debug</b> option to get more information on plugins which are found and which ones actually loaded.</dd> 
<dt><b>config save </b><i>[provider]</i></dt> 
<dd>Save provider configuration. Use this to have the provider's default configuration written to persistent storage, which you can then edit by hand.</dd> 
<dt><b>config edit </b><i>[provider]</i></dt> 
<dd>Edit provider configuration. The changes are written to persistent storage.</dd> 
<dt><b>key make rsa|dsa [bits]</b></dt> 
<dd>Create a key pair</dd> 
<dt><b>key changepass [K]</b></dt> 
<dd>Add/change/remove passphrase of a key</dd> 
<dt><b>cert makereq [K]</b></dt> 
<dd>Create certificate request (CSR)</dd> 
<dt><b>cert makeself [K]</b></dt> 
<dd>Create self-signed certificate</dd> 
<dt><b>cert makereqadv [K]</b></dt> 
<dd>Advanced version of 'makereq'</dd> 
<dt><b>cert makeselfadv [K]</b></dt> 
<dd>Advanced version of 'makeself'</dd> 
<dt><b>cert validate [C]</b></dt> 
<dd>Validate certificate</dd> 
<dt><b>keybundle make [K] [C]</b></dt> 
<dd>Create a keybundle</dd> 
<dt><b>keybundle extract [X]</b></dt> 
<dd>Extract certificate(s) and key</dd> 
<dt><b>keybundle changepass [X]</b></dt> 
<dd>Change passphrase of a keybundle</dd> 
<dt><b>keystore list-stores</b></dt> 
<dd>List all available keystores</dd> 
<dt><b>keystore list [storeName]</b></dt> 
<dd>List content of a keystore</dd> 
<dt><b>keystore monitor</b></dt> 
<dd>Monitor for keystore availability</dd> 
<dt><b>keystore export [E]</b></dt> 
<dd>Export a keystore entry's content</dd> 
<dt><b>keystore exportref [E]</b></dt> 
<dd>Export a keystore entry reference</dd> 
<dt><b>keystore addkb [storeName] [cert.p12]</b></dt> 
<dd>Add a keybundle into a keystore</dd> 
<dt><b>keystore addpgp [storeName] [key.asc]</b></dt> 
<dd>Add a PGP key into a keystore</dd> 
<dt><b>keystore remove [E]</b></dt> 
<dd>Remove an object from a keystore</dd> 
<dt><b>show cert [C]</b></dt> 
<dd>Examine a certificate</dd> 
<dt><b>show req [req.pem]</b></dt> 
<dd>Examine a certificate request (CSR)</dd> 
<dt><b>show crl [crl.pem]</b></dt> 
<dd>Examine a certificate revocation list</dd> 
<dt><b>show kb [X]</b></dt> 
<dd>Examine a keybundle</dd> 
<dt><b>show pgp [P|S]</b></dt> 
<dd>Examine a PGP key</dd> 
<dt><b>message sign pgp|pgpdetach|smime [X|S]</b></dt> 
<dd>Sign a message</dd> 
<dt><b>message encrypt pgp|smime [C|P]</b></dt> 
<dd>Encrypt a message</dd> 
<dt><b>message signencrypt [S] [P]</b></dt> 
<dd>PGP sign &amp; encrypt a message</dd> 
<dt><b>message verify pgp|smime</b></dt> 
<dd>Verify a message</dd> 
<dt><b>message decrypt pgp|smime ((X) ...)</b></dt> 
<dd>Decrypt a message (S/MIME needs X)</dd> 
<dt><b>message exportcerts</b></dt> 
<dd>Export certs from S/MIME message  </dd>
</dl> <h2>ARGUMENTS</h2>
<p>The arguments to the commands are as follows.</p>
<p>K = private key.</p>
<p>C = certificate.</p>
<p>X = key bundle.</p>
<p>P = PGP public key.</p>
<p>S = PGP secret key.</p>
<p>E = generic entry.</p>
<p>These must be identified by either a filename or a keystore reference (&quot;store:obj&quot;).</p>
 <h2>AUTHOR</h2>
<p>qcatool was written by Justin Karneges as part of QCA. This manual page was written by Brad Hards.</p>
