---
title: "strongswan_pki-gen(1)"
name: "strongswan_pki-gen"
section: "1"
letter: "s"
url: "/docs/linux/man/1-strongswan_pki-gen/"
description: "pki –gen – Generate a new RSA or ECDSA private key"
---

<p>pki &#8211;gen &#8211; Generate a new RSA or ECDSA private key</p>
<h2>Synopsis</h2>
<p>[ <code>--type </code><i>type</i> ] [ <code>--size </code><i>bits</i> ] [ <code>--safe-primes</code> ] [ <code>--shares </code><i>n</i> ] [ <code>--threshold </code><i>l</i> ] [ <code>--outform </code><i>encoding</i> ] [ <code>--debug </code><i>level</i> ] <code>--options~</code><i>file</i> <code>-h</code> | <code>--help</code></p>
<h2>Description</h2>
<p>This sub-command of <code><a href="/docs/linux/man/1-pki/">pki</a></code>(1) is used to generate a new RSA or ECDSA private key.</p>
<h2>Options</h2>
<dl COMPACT>
<dt><code>-h, --help</code></dt>
<dd>Print usage information with a summary of the available options.</dd>
<dt><code>-v, --debug </code><i>level</i></dt>
<dd>Set debug level, default: 1.</dd>
<dt><code>-+, --options </code><i>file</i></dt>
<dd>Read command line options from <i>file</i>.</dd>
<dt><code>-t, --type </code><i>type</i></dt>
<dd>Type of key to generate. Either <i>rsa</i>, <i>ecdsa</i>, <i>ed25519</i> or <i>bliss</i>, defaults to <i>rsa</i>.</dd>
<dt><code>-s, --size </code><i>bits</i></dt>
<dd>Key length in bits. Defaults to 2048 for <i>rsa</i> and 384 for <i>ecdsa</i>. For <i>ecdsa</i> only three values are currently supported: 256, 384 and 521.</dd>
<dt><code>-p, --safe-primes</code></dt>
<dd>Generate RSA safe primes.</dd>
<dt><code>-f, --outform </code><i>encoding</i></dt>
<dd>Encoding of the generated private key. Either <i>der</i> (ASN.1 DER) or <i>pem</i> (Base64 PEM), defaults to <i>der</i>.</dd></dl>
<h3>RSA Threshold Cryptography</h3>
<dl COMPACT>
<dt><code>-n, --shares </code><i>&lt;n&gt;</i></dt>
<dd>Number of private RSA key shares.</dd>
<dt><code>-l, --threshold </code><i>&lt;l&gt;</i></dt>
<dd>Minimum number of participating RSA key shares.</dd></dl>
<h2>Problems On Hosts With Low Entropy</h2>
<p>If the <i>gmp</i> plugin is used to generate RSA private keys the key material is read from <i>/dev/random</i> (via the <i>random</i> plugin). Therefore, the command may block if the system&#8217;s entropy pool is empty. To avoid this, either use a hardware random number generator to feed <i>/dev/random</i> or use OpenSSL (via the <i>openssl</i> plugin or the command line) which is not as strict in regards to the quality of the key material (it reads from <i>/dev/urandom</i> if necessary). It is also possible to configure the devices used by the <i>random</i> plugin in <code><a href="/docs/linux/man/5-strongswan-conf/">strongswan.conf</a></code>(5). Setting <code>libstrongswan.plugins.random.random</code> to <i>/dev/urandom</i> forces the plugin to treat bytes read from <i>/dev/urandom</i> as high grade random data, thus avoiding the blocking. Of course, this doesn&#8217;t change the fact that the key material generated this way is of lower quality.</p>
<h2>Examples</h2>
<dl COMPACT>
<dt><code>pki --gen --size 3072 &gt; rsa_key.der</code></dt>
<dd>Generates a 3072-bit RSA private key.</dd>
<dt><code>pki --gen --type ecdsa --size 256 &gt; ecdsa_key.der</code></dt>
<dd>Generates a 256-bit ECDSA private key.</dd></dl>
<h2>See Also</h2>
<p><code><a href="/docs/linux/man/1-pki/">pki</a></code>(1)</p>
