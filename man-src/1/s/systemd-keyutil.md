---
title: "systemd-keyutil(1)"
name: "systemd-keyutil"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-keyutil/"
description: "systemd-keyutil – Perform various operations on private keys and X.509 certificates"
---

<p>systemd-keyutil – Perform various operations on private keys and X.509 certificates</p> <h2>SYNOPSIS</h2>
<pre><code>systemd-keyutil [OPTIONS...] {COMMAND}</code></pre><h2>DESCRIPTION</h2>
<p><b>systemd-keyutil</b> can be used to perform various operations on private keys and X.509 certificates.</p> <h2>COMMANDS</h2>
<p><b>validate</b></p>
<p>Checks that we can load the private key and certificate specified with <b>--private-key=</b> and <b>--certificate=</b> respectively.</p><p>As a side effect, if the private key is loaded from a PIN-protected hardware token, this command can be used to cache the PIN in the kernel keyring. The <i>$SYSTEMD_ASK_PASSWORD_KEYRING_TIMEOUT_SEC</i> and <i>$SYSTEMD_ASK_PASSWORD_KEYRING_TYPE</i> environment variables can be used to control how long and in which kernel keyring the PIN is cached.</p>
<p>Added in version 257.</p> <p><b>extract-public</b></p>
<p>This commands prints the public key in PEM format extracted from either the certificate given with <b>--certificate=</b> or the private key given with <b>--private-key=</b>.</p><p>Added in version 257.</p> <p><b>extract-certificate</b></p>
<p>This command prints the X.509 certificate in PEM format extracted from the certificate given with <b>--certificate=</b>. This is useful when loading a certificate from an OpenSSL provider (e.g. a hardware token) and wanting to output a standalone PEM certificate that can be used without the provider.</p><p>Added in version 260.</p> <p><b>pkcs7</b></p>
<p>This command embeds the PKCS#1 signature (RSA) provided with <b>--signature=</b> in a PKCS#7 signature using the certificate given with <b>--certificate=</b> and writes it to the file specified with <b>--output=</b> in PKCS#7 format (p7s). If <b>--content=</b> is provided it is included in the p7s, otherwise a &quot;detached&quot; signature is created. The <b>--hash-algorithm=</b> option, which defaults to &quot;SHA256&quot;, specifies what hash algorithm was used to generate the signature.</p><p>Added in version 258.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--private-key=</b><b></b><i>PATH/URI</i>, <b>--private-key-source=</b><b></b><i>TYPE</i><b>[:</b><b></b><i>NAME</i><b>]</b>, <b>--certificate=</b><b></b><i>PATH</i>, <b>--certificate-source=</b><b></b><i>TYPE</i><b>[:</b><b></b><i>NAME</i><b>]</b></p>
<p>Set the private key and certificate to use. The <b>--certificate=</b> option takes a path to a PEM encoded X.509 certificate or a URI that's passed to the OpenSSL provider configured with <b>--certificate-source</b>. The <b>--certificate-source</b> takes one of &quot;file&quot; or &quot;provider&quot;, with the latter being followed by a specific provider identifier, separated with a colon, e.g. &quot;provider:pkcs11&quot;. The <b>--private-key=</b> option can take a path or a URI that will be passed to the OpenSSL engine or provider, as specified by <b>--private-key-source=</b> as a &quot;type:name&quot; tuple, such as &quot;engine:pkcs11&quot;.</p><p>Added in version 257.</p> <p><b>--signature=</b><b></b><i>PATH</i></p>
<p>Input PKCS#1 signature for the <b>pkcs7</b> command.</p><p>Added in version 258.</p> <p><b>--content=</b><b></b><i>PATH</i></p>
<p>Input data that corresponds to the PKCS#1 signature for the <b>pkcs7</b> command, used for generating inline (i.e. non-&quot;detached&quot;) PKCS#7 signatures.</p><p>Added in version 258.</p> <p><b>--hash-algorithm=</b><b></b><i>ALGORITHM</i></p>
<p>Hash algorithm used to generate the PKCS#1 signature for the <b>pkcs7</b> command. This should be a valid openssl digest algorithm; use &quot;openssl list -digest-algorithms&quot; to see a list of valid algorithms on your system. Defaults to &quot;SHA256&quot;.</p><p>Added in version 258.</p> <p><b>--output=</b><b></b><i>PATH</i></p>
<p>Output PKCS#7 signature for the <b>pkcs7</b> command.</p><p>Added in version 258.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>SEE ALSO</h2>
<p><b>systemd-sbsign</b>(1), <b>systemd-measure</b>(1)</p>
