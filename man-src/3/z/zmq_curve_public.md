---
title: "zmq_curve_public(3)"
name: "zmq_curve_public"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_curve_public/"
description: "zmq_curve_public – derive the public key from a private key"
---

<p>zmq_curve_public – derive the public key from a private key</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_curve_public (char *z85_public_key, char *z85_secret_key);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_curve_public()</i> function shall derive the public key from a private key. The caller provides two buffers, each at least 41 octets large. In z85_secret_key the caller shall provide the private key, and the function will store the public key in z85_public_key. The keys are encoded using <b><a href="/docs/linux/man/3-zmq_z85_encode/">zmq_z85_encode</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>The <i>zmq_curve_public()</i> function shall return 0 if successful, else it shall return -1 and set <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>ENOTSUP</b></p>
<p>The libzmq library was not built with cryptographic support (libsodium).</p> <h2>EXAMPLE</h2>
<p><b>Deriving the public key from a CURVE private key</b>.</p>
 <pre>char public_key [41];
char secret_key [41];
int rc = zmq_curve_keypair (public_key, secret_key);
assert (rc == 0);
char derived_public[41];
rc = zmq_curve_public (derived_public, secret_key);
assert (rc == 0);
assert (!strcmp (derived_public, public_key));</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_z85_decode/">zmq_z85_decode</a></b>(3) <b><a href="/docs/linux/man/3-zmq_z85_encode/">zmq_z85_encode</a></b>(3) <b><a href="/docs/linux/man/3-zmq_curve_keypair/">zmq_curve_keypair</a></b>(3) <b><a href="/docs/linux/man/7-zmq_curve/">zmq_curve</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
