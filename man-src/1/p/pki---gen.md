---
title: "pki---gen(1)"
name: "pki---gen"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pki---gen/"
description: "pki --gen – Generate a new RSA or ECDSA private key"
---

<p>pki --gen – Generate a new RSA or ECDSA private key</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pki --gen</code></td> <td>[<b>--type</b> <i>type</i>] [<b>--size</b> <i>bits</i>] [<b>--safe-primes</b>] [<b>--shares</b> <i>n</i>] [<b>--threshold</b> <i>l</i>] [<b>--outform</b> <i>encoding</i>] [<b>--debug</b> <i>level</i>]</td> </tr>
</table><table> <tr> <td><code>pki --gen</code></td> <td><b>--options </b><i>file</i></td> </tr>
</table><table> <tr> <td><code>pki --gen</code></td> <td><b>-h</b> | <b>--help</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This sub-command of <b><a href="/docs/linux/man/1-pki/">pki</a></b>(1) is used to generate a new RSA or ECDSA private key.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage information with a summary of the available options.</dd> 
<dt><b>-v, --debug </b><i>level</i></dt> 
<dd>Set debug level, default: 1.</dd> 
<dt><b>-+, --options </b><i>file</i></dt> 
<dd>Read command line options from <i>file</i>.</dd> 
<dt><b>-t, --type </b><i>type</i></dt> 
<dd>Type of key to generate. Either <i>rsa</i>, <i>ecdsa</i>, <i>ed25519</i>, or <i>ed448</i>, defaults to <i>rsa</i>.</dd> 
<dt><b>-s, --size </b><i>bits</i></dt> 
<dd>Key length in bits. Defaults to 2048 for <i>rsa</i> and 384 for <i>ecdsa</i>. For <i>ecdsa</i> only three values are currently supported: 256, 384 and 521.</dd> 
<dt><b>-p, --safe-primes</b></dt> 
<dd>Generate RSA safe primes.</dd> 
<dt><b>-f, --outform </b><i>encoding</i></dt> 
<dd>Encoding of the generated private key. Either <i>der</i> (ASN.1 DER) or <i>pem</i> (Base64 PEM), defaults to <i>der</i>.</dd>
</dl> <h3>RSA Threshold Cryptography</h3>
<dl> 
<dt><b>-n, --shares </b><i>&lt;n&gt;</i></dt> 
<dd>Number of private RSA key shares.</dd> 
<dt><b>-l, --threshold </b><i>&lt;l&gt;</i></dt> 
<dd>Minimum number of participating RSA key shares.</dd>
</dl> <h2>PROBLEMS ON HOSTS WITH LOW ENTROPY</h2>
<p>If the <i>gmp</i> plugin is used to generate RSA private keys the key material is read from <i>/dev/random</i> (via the <i>random</i> plugin). Therefore, the command may block if the system's entropy pool is empty. To avoid this, either use a hardware random number generator to feed <i>/dev/random</i> or use OpenSSL (via the <i>openssl</i> plugin or the command line) which is not as strict in regards to the quality of the key material (it reads from <i>/dev/urandom</i> if necessary). It is also possible to configure the devices used by the <i>random</i> plugin in <b><a href="/docs/linux/man/5-strongswan-conf/">strongswan.conf</a></b>(5). Setting <b>libstrongswan.plugins.random.random</b> to <i>/dev/urandom</i> forces the plugin to treat bytes read from <i>/dev/urandom</i> as high grade random data, thus avoiding the blocking. Of course, this doesn't change the fact that the key material generated this way is of lower quality.</p> <h2>EXAMPLES</h2>
<dl> 
<dt><b>pki --gen --size 3072 &gt; rsa_key.der</b></dt> 
<dd>Generates a 3072-bit RSA private key.</dd> 
<dt><b>pki --gen --type ecdsa --size 256 &gt; ecdsa_key.der</b></dt> 
<dd>Generates a 256-bit ECDSA private key.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pki/">pki</a></b>(1)</p>
