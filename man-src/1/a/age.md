---
title: "age(1)"
name: "age"
section: "1"
letter: "a"
url: "/docs/linux/man/1-age/"
description: "age – simple, modern, and secure file encryption"
---

<p><b>age</b> - simple, modern, and secure file encryption</p> <h2>SYNOPSIS</h2>
<pre><code>age [--encrypt] (-r RECIPIENT |
    -R PATH)... [--armor] [-o OUTPUT]
    [INPUT]
  
  age [--encrypt] --passphrase [--armor] [-o
    OUTPUT] [INPUT]
  
  age --decrypt [-i PATH | -j
    PLUGIN]... [-o OUTPUT] [INPUT]</code></pre><h2>DESCRIPTION</h2>
<p><b>age</b> encrypts or decrypts <i>INPUT</i> to <i>OUTPUT</i>. The <i>INPUT</i> argument is optional and defaults to standard input. Only a single <i>INPUT</i> file may be specified. If <b>-o</b> is not specified, <i>OUTPUT</i> defaults to standard output.</p>
<p>If <b>-p</b>/<b>--passphrase</b> is specified, the file is encrypted with a passphrase requested interactively. Otherwise, it's encrypted to one or more <i>RECIPIENTS</i> specified with <b>-r</b>/<b>--recipient</b> or <b>-R</b>/<b>--recipients-file</b>. Every recipient can decrypt the file.</p>
<p>In <b>-d</b>/<b>--decrypt</b> mode, passphrase-encrypted files are detected automatically and the passphrase is requested interactively. Otherwise, one or more <i>IDENTITIES</i> specified with <b>-i</b>/<b>--identity</b> are used to decrypt the file.</p>
<p><b>age</b> encrypted files are binary and not malleable, with around 200 bytes of overhead per recipient, plus 16 bytes every 64KiB of plaintext.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b>, <b>--output</b>=<i>OUTPUT</i></dt> 
<dd>Write encrypted or decrypted file to <i>OUTPUT</i> instead of standard output. If <i>OUTPUT</i> already exists it will be overwritten.</dd>
<dd>If encrypting without <b>--armor</b>, <b>age</b> will refuse to output binary to a TTY. This can be forced by specifying <b>-</b> as <i>OUTPUT</i>.</dd></dl>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the version and exit.</dd>
</dl> <h3>Encryption options</h3>
<dl> 
<dt><b>-e</b>, <b>--encrypt</b></dt> 
<dd>Encrypt <i>INPUT</i> to <i>OUTPUT</i>. This is the default.</dd> 
<dt><b>-r</b>, <b>--recipient</b>=<i>RECIPIENT</i></dt> 
<dd>Encrypt to the explicitly specified <i>RECIPIENT</i>. See the <i>RECIPIENTS AND IDENTITIES</i> section for possible recipient formats.</dd>
<dd>This option can be repeated and combined with other recipient flags, and the file can be decrypted by all provided recipients independently.</dd></dl>
<dl> 
<dt><b>-R</b>, <b>--recipients-file</b>=<i>PATH</i></dt> 
<dd>Encrypt to the <i>RECIPIENTS</i> listed in the file at <i>PATH</i>, one per line. Empty lines and lines starting with <b>#</b> are ignored as comments.</dd>
<dd>If <i>PATH</i> is <b>-</b>, the recipients are read from standard input. In this case, the <i>INPUT</i> argument must be specified.</dd> 
 
<dd>This option can be repeated and combined with other recipient flags, and the file can be decrypted by all provided recipients independently.</dd></dl>
<dl> 
<dt><b>-p</b>, <b>--passphrase</b></dt> 
<dd>Encrypt with a passphrase, requested interactively from the terminal. <b>age</b> will offer to auto-generate a secure passphrase.</dd>
<dd>This option can't be used with other recipient flags.</dd></dl>
<dl> 
<dt><b>-a</b>, <b>--armor</b></dt> 
<dd>Encrypt to an ASCII-only &quot;armored&quot; encoding.</dd>
<dd><b>age</b> armor is a strict version of PEM with type <b>AGE ENCRYPTED FILE</b>, canonical &quot;strict&quot; Base64, no headers, and no support for leading and trailing extra data.</dd> 
 
<dd>Decryption transparently detects and decodes ASCII armoring.</dd></dl>
<dl> 
<dt><b>-i</b>, <b>--identity</b>=<i>PATH</i></dt> 
<dd>Encrypt to the <i>RECIPIENTS</i> corresponding to the <i>IDENTITIES</i> listed in the file at <i>PATH</i>. This is equivalent to converting the file at <i>PATH</i> to a recipients file with <b>age-keygen -y</b> and then passing that to <b>-R</b>/<b>--recipients-file</b>.</dd>
<dd>For the format of <i>PATH</i>, see the definition of <b>-i</b>/<b>--identity</b> in the <i>Decryption options</i> section.</dd> 
 
<dd><b>-e</b>/<b>--encrypt</b> must be explicitly specified when using <b>-i</b>/<b>--identity</b> in encryption mode to avoid confusion.</dd></dl>
<dl> 
<dt><b>-j</b> <i>PLUGIN</i></dt> 
<dd>Encrypt using the data-less <i>plugin</i> <i>PLUGIN</i>.</dd>
<dd>This is equivalent to using <b>-i</b>/<b>--identity</b> with a file that contains a single plugin <b>IDENTITY</b> that encodes no plugin-specific data.</dd> 
 
<dd><b>-e</b>/<b>--encrypt</b> must be explicitly specified when using <b>-j</b> in encryption mode to avoid confusion.</dd></dl> <h3>Decryption options</h3>
<dl> 
<dt><b>-d</b>, <b>--decrypt</b></dt> 
<dd>Decrypt <i>INPUT</i> to <i>OUTPUT</i>.</dd>
<dd>If <i>INPUT</i> is passphrase encrypted, it will be automatically detected and the passphrase will be requested interactively. Otherwise, the <i>IDENTITIES</i> specified with <b>-i</b>/<b>--identity</b> are used.</dd> 
 
<dd>ASCII armoring is transparently detected and decoded.</dd></dl>
<dl> 
<dt><b>-i</b>, <b>--identity</b>=<i>PATH</i></dt> 
<dd>Decrypt using the <i>IDENTITIES</i> at <i>PATH</i>.</dd>
<dd><i>PATH</i> may be one of the following:</dd> 
 
<dd>a. A file listing <i>IDENTITIES</i> one per line. Empty lines and lines starting with &quot;<b>#</b>&quot; are ignored as comments.</dd> 
 
<dd>b. A passphrase encrypted age file, containing <i>IDENTITIES</i> one per line like above. The passphrase is requested interactively. Note that passphrase-protected identity files are not necessary for most use cases, where access to the encrypted identity file implies access to the whole system.</dd> 
 
<dd>c. An SSH private key file, in PKCS#1, PKCS#8, or OpenSSH format. If the private key is password-protected, the password is requested interactively only if the SSH identity matches the file. See the <i>SSH keys</i> section for more information, including supported key types.</dd> 
 
<dd>d. &quot;<b>-</b>&quot;, causing one of the options above to be read from standard input. In this case, the <i>INPUT</i> argument must be specified.</dd> 
 
<dd>This option can be repeated. Identities are tried in the order in which are provided, and the first one matching one of the file's recipients is used. Unused identities are ignored, but it is an error if the <i>INPUT</i> file is passphrase-encrypted and <b>-i</b>/<b>--identity</b> is specified.</dd></dl>
<dl> 
<dt><b>-j</b> <i>PLUGIN</i></dt> 
<dd>Decrypt using the data-less <i>plugin</i> <i>PLUGIN</i>.</dd>
<dd>This is equivalent to using <b>-i</b>/<b>--identity</b> with a file that contains a single plugin <b>IDENTITY</b> that encodes no plugin-specific data.</dd></dl> <h2>RECIPIENTS AND IDENTITIES</h2>
<p><b>RECIPIENTS</b> are public values, like a public key, that a file can be encrypted to. <b>IDENTITIES</b> are private values, like a private key, that allow decrypting a file encrypted to the corresponding <b>RECIPIENT</b>.</p> <h3>Native keys</h3>
<p>Native <b>age</b> key pairs are generated with age-keygen(1), and provide small encodings and strong encryption based on X25519 for classic keys, and X25519 + ML-KEM-768 for post-quantum hybrid keys. The post-quantum hybrid keys are secure against future quantum computers and are the recommended recipient type for most applications.</p>
<p>A hybrid <b>RECIPIENT</b> encoding begins with <b>age1pq1</b> and looks like the following:</p>
<dl> 
 
<dd> <pre>age1pq167[... 1950 more characters ...]</pre> </dd> 
 

</dl>
<p>A hybrid <b>IDENTITY</b> encoding begins with <b>AGE-SECRET-KEY-PQ-1</b> and looks like the following:</p>
<dl> 
 
<dd> <pre>AGE-SECRET-KEY-PQ-1K30MYPZAHAXHR22YHH27EGDVLU0QNSUH3DSV7J7NR3X6D9LHXNWSDLTV4T</pre> </dd> 
 

</dl>
<p>A classic <b>RECIPIENT</b> encoding begins with <b>age1</b> and looks like the following:</p>
<dl> 
 
<dd> <pre>age1gde3ncmahlqd9gg50tanl99r960llztrhfapnmx853s4tjum03uqfssgdh</pre> </dd> 
 

</dl>
<p>A classic <b>IDENTITY</b> encoding begins with <b>AGE-SECRET-KEY-1</b> and looks like the following:</p>
<dl> 
 
<dd> <pre>AGE-SECRET-KEY-1KTYK6RVLN5TAPE7VF6FQQSKZ9HWWCDSKUGXXNUQDWZ7XXT5YK5LSF3UTKQ</pre> </dd> 
 

</dl>
<p>A file can't be encrypted to both post-quantum and classic keys, as that would defeat the post-quantum security of the encryption.</p>
<p>An encrypted file can't be linked to the native recipient it's encrypted to without access to the corresponding identity.</p> <h3>SSH keys</h3>
<p>As a convenience feature, <b>age</b> also supports encrypting to RSA or Ed25519 <a href="/docs/linux/man/1-ssh/">ssh</a>(1) keys. RSA keys must be at least 2048 bits. This feature employs more complex cryptography, and should only be used when a native key is not available for the recipient. Note that SSH keys might not be protected long-term by the recipient, since they are revokable when used only for authentication.</p>
<p>A <b>RECIPIENT</b> encoding is an SSH public key in <b>authorized_keys</b> format (see the <b>AUTHORIZED_KEYS FILE FORMAT</b> section of <a href="/docs/linux/man/8-sshd/">sshd</a>(8)), starting with <b>ssh-rsa</b> or <b>ssh-ed25519</b>, like the following:</p>
<dl> 
 
<dd> <pre>ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABgQDULTit0KUehbi[...]GU4BtElAbzh8=
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIH9pO5pz22JZEas[...]l1uZc31FGYMXa</pre> </dd> 
 

</dl>
<p>The comment at the end of the line, if present, is ignored.</p>
<p>In recipient files passed to <b>-R</b>/<b>--recipients-file</b>, unsupported but valid SSH public keys are ignored with a warning, to facilitate using <b>authorized_keys</b> or GitHub <b>.keys</b> files. (See <i>EXAMPLES</i>.)</p>
<p>An <b>IDENTITY</b> is an SSH private key <i>file</i> passed individually to <b>-i</b>/<b>--identity</b>. Note that keys held on hardware tokens such as YubiKeys or accessed via <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1) are not supported.</p>
<p>An encrypted file <i>can</i> be linked to the SSH public key it was encrypted to. This is so that <b>age</b> can identify the correct SSH private key before requesting its password, if any.</p> <h3>Plugins</h3>
<p><b>age</b> can be extended through plugins. A plugin is only loaded if a corresponding <b>RECIPIENT</b> or <b>IDENTITY</b> is specified. (Simply decrypting a file encrypted with a plugin will not cause it to load, for security reasons among others.)</p>
<p>A <b>RECIPIENT</b> for a plugin named <b>example</b> starts with <b>age1example1</b>, while an <b>IDENTITY</b> starts with <b>AGE-PLUGIN-EXAMPLE-1</b>. They both encode arbitrary plugin-specific data, and are generated by the plugin.</p>
<p>When either is specified, <b>age</b> searches for <b>age-plugin-example</b> in the PATH and executes it to perform the file header encryption or decryption. The plugin may request input from the user through <b>age</b> to complete the operation.</p>
<p>Plugins can be freely mixed with other plugins or natively supported keys.</p>
<p>A plugin is not bound to only encrypt or decrypt files meant for or generated by the plugin. For example, a plugin can be used to decrypt files encrypted to a native X25519 <b>RECIPIENT</b> or even with a passphrase. Similarly, a plugin can encrypt a file such that it can be decrypted without the use of any plugin.</p>
<p>Plugins for which the <b>IDENTITY</b>/<b>RECIPIENT</b> distinction doesn't make sense (such as a symmetric encryption plugin) may generate only an <b>IDENTITY</b> and instruct the user to perform encryption with the <b>-e</b>/<b>--encrypt</b> and <b>-i</b>/<b>--identity</b> flags. Plugins for which the concept of separate identities doesn't make sense (such as a password-encryption plugin) may instruct the user to use the <b>-j</b> flag.</p>
<p><b>age</b> can natively encrypt to recipients starting with <b>age1tag1</b> (using P-256 ECDH) or <b>age1tagpq1</b> (using the ML-KEM-768 + P-256 post-quantum hybrid). These are intended to be the public side of private keys held in hardware.</p>
<p>They are directly supported to avoid the need to install the plugin, which may be platform-specific, on the encrypting side.</p>
<p>The tag reduces privacy, by allowing an observer to correlate files with a recipient (but not files amongst them without knowledge of the recipient), but this is also a desirable property for hardware keys that require user interaction for each decryption operation.</p> <h2>EXIT STATUS</h2>
<p><b>age</b> will exit 0 if and only if encryption or decryption are successful for the full length of the input.</p>
<p>If an error occurs during decryption, partial output might still be generated, but only if it was possible to securely authenticate it. No unauthenticated output is ever released.</p> <h2>BACKWARDS COMPATIBILITY</h2>
<p>Files encrypted with a stable version (not alpha, beta, or release candidate) of <b>age</b>, or with any v1.0.0 beta or release candidate, will decrypt with any later version of the tool.</p>
<p>If decrypting older files poses a security risk, doing so might cause an error by default. In this case, a flag will be provided to force the operation.</p> <h2>EXAMPLES</h2>
<p>Generate a new post-quantum identity, encrypt data, and decrypt:</p>
<dl> 
 
<dd> <pre>$ age-keygen -pq -o key.txt
Public key: age1pq167[... 1950 more characters ...]
$ tar cvz ~/data | age -r age1pq167[...] &gt; data.tar.gz.age
$ age -d -o data.tar.gz -i key.txt data.tar.gz.age</pre> </dd> 
 

</dl>
<p>Encrypt <b>example.jpg</b> to multiple recipients and output to <b>example.jpg.age</b>:</p>
<dl> 
 
<dd> <pre>$ age -o example.jpg.age -r age1pq167[...] -r age1pq1e3[...] example.jpg</pre> </dd> 
 

</dl>
<p>Encrypt to a list of recipients:</p>
<dl> 
 
<dd> <pre>$ cat &gt; recipients.txt
# Alice
age1pq167[... 1950 more characters ...]
# Bob
age1pq1e3[... 1950 more characters ...]
$ age -R recipients.txt example.jpg &gt; example.jpg.age</pre> </dd> 
 

</dl>
<p>Encrypt and decrypt a file using a passphrase:</p>
<dl> 
 
<dd> <pre>$ age -p secrets.txt &gt; secrets.txt.age
Enter passphrase (leave empty to autogenerate a secure one):
Using the autogenerated passphrase &quot;release-response-step-brand-wrap-ankle-pair-unusual-sword-train&quot;.
$ age -d secrets.txt.age &gt; secrets.txt
Enter passphrase:</pre> </dd> 
 

</dl>
<p>Encrypt and decrypt with a passphrase-protected identity file:</p>
<dl> 
 
<dd> <pre>$ age-keygen | age -p &gt; key.age
Public key: age1yhm4gctwfmrpz87tdslm550wrx6m79y9f2hdzt0lndjnehwj0ukqrjpyx5
Enter passphrase (leave empty to autogenerate a secure one):
Using the autogenerated passphrase &quot;hip-roast-boring-snake-mention-east-wasp-honey-input-actress&quot;.
$ age -r age1yhm4gctwfmrpz87tdslm550wrx6m79y9f2hdzt0lndjnehwj0ukqrjpyx5 secrets.txt &gt; secrets.txt.age
$ age -d -i key.age secrets.txt.age &gt; secrets.txt
Enter passphrase for identity file &quot;key.age&quot;:</pre> </dd> 
 

</dl>
<p>Encrypt and decrypt with an SSH public key:</p>
<dl> 
 
<dd> <pre>$ age -R ~/.ssh/id_ed25519.pub example.jpg &gt; example.jpg.age
$ age -d -i ~/.ssh/id_ed25519 example.jpg.age &gt; example.jpg</pre> </dd> 
 

</dl>
<p>Encrypt and decrypt with age-plugin-yubikey:</p>
<dl> 
 
<dd> <pre>$ age-plugin-yubikey # run interactive setup, generate identity file and obtain recipient
$ age -r age1yubikey1qwt50d05nh5vutpdzmlg5wn80xq5negm4uj9ghv0snvdd3yysf5yw3rhl3t secrets.txt &gt; secrets.txt.age
$ age -d -i age-yubikey-identity-388178f3.txt secrets.txt.age</pre> </dd> 
 

</dl>
<p>Encrypt to the SSH keys of a GitHub user:</p>
<dl> 
 
<dd> <pre>$ curl https://github.com/benjojo.keys | age -R - example.jpg &gt; example.jpg.age</pre> </dd> 
 

</dl> <h2>SEE ALSO</h2>
<p>age-keygen(1), age-inspect(1)</p> <h2>AUTHORS</h2>
<p>Filippo Valsorda <i>age@filippo.io</i></p>
