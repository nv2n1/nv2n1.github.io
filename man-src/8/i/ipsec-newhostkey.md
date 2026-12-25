---
title: "ipsec-newhostkey(8)"
name: "ipsec-newhostkey"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipsec-newhostkey/"
description: "ipsec-newhostkey – generate a new raw RSA authentication key for a host"
---

<p>ipsec-newhostkey – generate a new raw RSA authentication key for a host</p> <h2>SYNOPSIS</h2>
<pre><code>ipsec newhostkey [[--quiet] | [--verbose]]
    [--nssdirnssdir] [--password password]
    [--bits bits] [--curve curve]
    [--keytype rsa|ecdsa] [--seeddev device]</code></pre><h2>DESCRIPTION</h2>
<p><b>newhostkey</b> generates an RSA public/private key pair suitable for authenticating this host is generated and stored in the NSS database.</p>
<p>See <b>ipsec-showhostkey</b>(8) for how to extract the public key from the NSS database.</p> <h3>Output Options</h3>
<p><b>--quiet</b></p>
<p>The <b>--quiet</b> option suppresses both the <b>rsasigkey</b> narrative and the existing-file warning message.</p>
<p><b>--nssdir </b><b></b><i>/var/lib/ipsec/nss</i></p>
<p>The <b>--nssdir</b> option specifies the NSS DB directory where the certificate key, and modsec databases reside (default /var/lib/ipsec/nss)</p>
<p><b>--password </b><b></b><i>password</i></p>
<p>The <b>--password</b> option specifies a module authentication <i>password</i> that may be required if FIPS mode is enabled.</p>
<p><b>--bits </b><b></b><i>bits</i></p>
<p>The <b>--bits</b> option specifies the number of bits in the RSA key; the current default is a random (multiple of 16) value between 3072 and 4096. The minimum allowed is 2192.</p>
<p><b>--curve </b><b></b><i>curve</i></p>
<p>The <b>--curve</b> option specifies the named curve used in the ECDSA key; the current default is secp256r1. See <b>ipsec-ecdsasigkey</b>(8) for the available curve names.</p>
<p><b>--keytype </b><b></b><i>rsa|ecdsa</i></p>
<p>The <b>--keytype</b> option specifies the type of key, which can either be <i>rsa</i> (RSA) or <i>ecdsa</i> (ECDSA); if omitted the current default is <i>rsa</i>.</p>
<p><b>--seeddev </b><b></b><i>device</i></p>
<p>The <b>--seeddev</b> is used to specify the random device (default /dev/random used to seed the crypto library RNG.</p> <h2>FILES</h2>
<p>/dev/random, /dev/urandom</p> <h2>SEE ALSO</h2>
<p><b>ipsec-rsasigkey</b>(8), <b>ipsec-showhostkey</b>(8), <b>ipsec.secrets</b>(5)</p> <h2>HISTORY</h2>
<p>Originally written for the Linux FreeS/WAN project &lt;<b>https://www.freeswan.org</b>&gt; by Henry Spencer. Updated by Paul Wouters</p> <h2>BUGS</h2>
<p>As with <b>rsasigkey</b>, the run time is difficult to predict, since depletion of the system's randomness pool can cause arbitrarily long waits for random bits for seeding the NSS library, and the prime-number searches can also take unpredictable (and potentially large) amounts of CPU time. See <b>ipsec-rsasigkey</b>(8).</p> <h2>AUTHOR</h2>
<p>Paul Wouters</p>
