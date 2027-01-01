---
title: "fido_cred_verify_self(3)"
name: "fido_cred_verify_self"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_cred_verify_self/"
description: "fido_cred_verify, fido_cred_verify_self – verify the attestation signature of a FIDO2 credential"
---

<p><code>fido_cred_verify</code>, <code>fido_cred_verify_self</code> – verify the attestation signature of a FIDO2 credential</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
int
fido_cred_verify(const fido_cred_t *cred);
int
fido_cred_verify_self(const fido_cred_t *cred);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fido_cred_verify</code>() and <code>fido_cred_verify_self</code>() functions verify whether the attestation signature contained in <var>cred</var> matches the attributes of the credential. Before using <code>fido_cred_verify</code>() or <code>fido_cred_verify_self</code>() in a sensitive context, the reader is strongly encouraged to make herself familiar with the FIDO2 credential attestation process as defined in the Web Authentication (webauthn) standard.</p>
<p>The <code>fido_cred_verify</code>() function verifies whether the client data hash, relying party ID, credential ID, type, protection policy, minimum PIN length, and resident/discoverable key and user verification attributes of <var>cred</var> have been attested by the holder of the private counterpart of the public key contained in the credential's x509 certificate.</p>
<p>Please note that the x509 certificate itself is not verified.</p>
<p>The attestation statement formats supported by <code>fido_cred_verify</code>() are <i>packed</i>, <i>fido-u2f</i>, and <i>tpm</i>. The attestation type implemented by <code>fido_cred_verify</code>() is <i>Basic Attestation</i>.</p>
<p>The <code>fido_cred_verify_self</code>() function verifies whether the client data hash, relying party ID, credential ID, type, protection policy, minimum PIN length, and resident/discoverable key and user verification attributes of <var>cred</var> have been attested by the holder of the credential's private key.</p>
<p>The attestation statement formats supported by <code>fido_cred_verify_self</code>() are <i>packed</i> and <i>fido-u2f</i>. The attestation type implemented by <code>fido_cred_verify_self</code>() is <i>Self Attestation</i>.</p>
<p>Other attestation formats and types are not supported.</p> <h2>RETURN VALUES</h2>
<p>The error codes returned by <code>fido_cred_verify</code>() and <code>fido_cred_verify_self</code>() are defined in <code>&lt;fido/err.h&gt;</code>. If <var>cred</var> passes verification, then <code>FIDO_OK</code> is returned.</p> <h2>SEE ALSO</h2>
<p>fido_cred_new(3), fido_cred_set_authdata(3)</p>
