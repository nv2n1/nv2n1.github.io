---
title: "fido_assert_verify(3)"
name: "fido_assert_verify"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_assert_verify/"
description: "fido_assert_verify – verifies the signature of a FIDO2 assertion statement"
---

<p><code>fido_assert_verify</code> – verifies the signature of a FIDO2 assertion statement</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
int
fido_assert_verify(const fido_assert_t *assert, size_t idx, int cose_alg, const void *pk);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fido_assert_verify</code>() function verifies whether the signature contained in statement index <var>idx</var> of <var>assert</var> matches the parameters of the assertion. Before using <code>fido_assert_verify</code>() in a sensitive context, the reader is strongly encouraged to make herself familiar with the FIDO2 assertion statement process as defined in the Web Authentication (webauthn) standard.</p>
<p>A brief description follows:</p>
<p>The <code>fido_assert_verify</code>() function verifies whether the client data hash, relying party ID, user presence and user verification attributes of <var>assert</var> have been attested by the holder of the private counterpart of the public key <var>pk</var> of COSE type <var>cose_alg</var>, where <var>cose_alg</var> is <code>COSE_ES256</code>, <code>COSE_ES384</code>, <code>COSE_RS256</code>, or <code>COSE_EDDSA</code>, and <var>pk</var> points to a <var>es256_pk_t</var>, <var>es384_pk_t</var>, <var>rs256_pk_t</var>, or <var>eddsa_pk_t</var> type accordingly.</p>
<p>Please note that the first statement in <var>assert</var> has an <var>idx</var> of 0.</p> <h2>RETURN VALUES</h2>
<p>The error codes returned by <code>fido_assert_verify</code>() are defined in <code>&lt;fido/err.h&gt;</code>. If statement <var>idx</var> of <var>assert</var> passes verification with <var>pk</var>, then <code>FIDO_OK</code> is returned.</p> <h2>SEE ALSO</h2>
<p>fido_assert_new(3), fido_assert_set_authdata(3)</p>
