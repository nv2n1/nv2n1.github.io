---
title: "fido2-cred(1)"
name: "fido2-cred"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fido2-cred/"
description: "fido2-cred – make/verify a FIDO2 credential"
---

<p><code>fido2-cred</code> – make/verify a FIDO2 credential</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>fido2-cred</code></td> <td><code>-M</code> [<code>-bdhqruvw</code>] [<code>-t</code> <var>option</var>] [<code>-a</code> <var>mode</var>] [<code>-c</code> <var>cred_protect</var>] [<code>-i</code> <var>input_file</var>] [<code>-o</code> <var>output_file</var>] <var>device</var> [<var>type</var>]</td> </tr>
</table><table> <tr> <td><code>fido2-cred</code></td> <td><code>-V</code> [<code>-dhv</code>] [<code>-c</code> <var>cred_protect</var>] [<code>-i</code> <var>input_file</var>] [<code>-o</code> <var>output_file</var>] [<var>type</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>fido2-cred</code> makes or verifies a FIDO2 credential.</p>
<p>A credential <var>type</var> may be <i>es256</i> (denoting ECDSA over NIST P-256 with SHA-256), <i>es384</i> (denoting ECDSA over NIST P-384 with SHA-384), <i>rs256</i> (denoting 2048-bit RSA with PKCS#1.5 padding and SHA-256), or <i>eddsa</i> (denoting EDDSA over Curve25519 with SHA-512). If <var>type</var> is not specified, <i>es256</i> is assumed.</p>
<p>When making a credential, the authenticator may require the user to authenticate with a PIN. If the <code>-q</code> option is not specified, <code>fido2-cred</code> will prompt the user for the PIN. If a <i>tty</i> is available, <code>fido2-cred</code> will use it to obtain the PIN. Otherwise, <i>stdin</i> is used.</p>
<p>The input of <code>fido2-cred</code> is defined by the parameters of the credential to be made/verified. See the INPUT FORMAT section for details.</p>
<p>The output of <code>fido2-cred</code> is defined by the result of the selected operation. See the OUTPUT FORMAT section for details.</p>
<p>If a credential is successfully created or verified, <code>fido2-cred</code> exits 0. Otherwise, <code>fido2-cred</code> exits 1.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-M</code></dt> 
<dd>Tells <code>fido2-cred</code> to make a new credential on <var>device</var>.</dd> 
<dt><code>-V</code></dt> 
<dd>Tells <code>fido2-cred</code> to verify a credential.</dd> 
<dt><code>-b</code></dt> 
<dd>Request the credential's “largeBlobKey”, a 32-byte symmetric key associated with the generated credential.</dd> 
<dt><code>-a</code> <var>mode</var></dt> 
<dd>When making a credential, request enterprise attestation. Please refer to <code>&lt;fido/param.h&gt;</code> for the set of possible values.</dd> 
<dt><code>-c</code> <var>cred_protect</var></dt> 
<dd>If making a credential, set the credential's protection level to <var>cred_protect</var>, where <var>cred_protect</var> is the credential's protection level in decimal notation. Please refer to <code>&lt;fido/param.h&gt;</code> for the set of possible values. If verifying a credential, check whether the credential's protection level was signed by the authenticator as <var>cred_protect</var>.</dd> 
<dt><code>-d</code></dt> 
<dd>Causes <code>fido2-cred</code> to emit debugging output on <i>stderr</i>.</dd> 
<dt><code>-h</code></dt> 
<dd>If making a credential, enable the FIDO2 hmac-secret extension. If verifying a credential, check whether the extension data bit was signed by the authenticator.</dd> 
<dt><code>-i</code> <var>input_file</var></dt> 
<dd>Tells <code>fido2-cred</code> to read the parameters of the credential from <var>input_file</var> instead of <i>stdin</i>.</dd> 
<dt><code>-o</code> <var>output_file</var></dt> 
<dd>Tells <code>fido2-cred</code> to write output on <var>output_file</var> instead of <i>stdout</i>.</dd> 
<dt><code>-q</code></dt> 
<dd>Tells <code>fido2-cred</code> to be quiet. If a PIN is required and <code>-q</code> is specified, <code>fido2-cred</code> will fail.</dd> 
<dt><code>-r</code></dt> 
<dd>Create a resident credential. Resident credentials are called “discoverable credentials” in CTAP 2.1.</dd> 
<dt><code>-t</code> <var>option</var></dt> 
<dd>Toggles a key/value <var>option</var>, where <var>option</var> is a string of the form “key=value”. The options supported at present are: <dl> 
<dt><code>uv</code>=<var>true|false</var></dt> 
<dd>Asks the authenticator for user verification to be enabled or disabled.</dd> 
<dt><code>pin</code>=<var>true|false</var></dt> 
<dd>Tells <code>fido2-cred</code> whether to prompt for a PIN and request user verification.</dd> </dl> <p>The <code>-t</code> option may be specified multiple times.</p> </dd> 
<dt><code>-u</code></dt> 
<dd>Create a U2F credential. By default, <code>fido2-cred</code> will use FIDO2 if supported by the authenticator, and fallback to U2F otherwise.</dd> 
<dt><code>-v</code></dt> 
<dd>If making a credential, request user verification. If verifying a credential, check whether the user verification bit was signed by the authenticator.</dd> 
<dt><code>-w</code></dt> 
<dd>Tells <code>fido2-cred</code> that the first line of input when making a credential shall be interpreted as unhashed client data. This is required by Windows Hello, which calculates the client data hash internally.</dd>
</dl> <h2>INPUT FORMAT</h2>
<p>The input of <code>fido2-cred</code> consists of base64 blobs and UTF-8 strings separated by newline characters ('\n').</p>
<p>When making a credential, <code>fido2-cred</code> expects its input to consist of:</p>

<ol> <li>client data hash (base64 blob);</li> <li>relying party id (UTF-8 string);</li> <li>user name (UTF-8 string);</li> <li>user id (base64 blob).</li>
</ol>
<p>When verifying a credential, <code>fido2-cred</code> expects its input to consist of:</p>

<ol> <li>client data hash (base64 blob);</li> <li>relying party id (UTF-8 string);</li> <li>credential format (UTF-8 string);</li> <li>CBOR encoded authenticator data (base64 blob);</li> <li>credential id (base64 blob);</li> <li>attestation signature (base64 blob);</li> <li>attestation certificate (optional, base64 blob).</li>
</ol>
<p>UTF-8 strings passed to <code>fido2-cred</code> must not contain embedded newline or NUL characters.</p> <h2>OUTPUT FORMAT</h2>
<p>The output of <code>fido2-cred</code> consists of base64 blobs, UTF-8 strings, and PEM-encoded public keys separated by newline characters ('\n').</p>
<p>Upon the successful generation of a credential, <code>fido2-cred</code> outputs:</p>

<ol> <li>client data hash (base64 blob);</li> <li>relying party id (UTF-8 string);</li> <li>credential format (UTF-8 string);</li> <li>CBOR encoded authenticator data (base64 blob);</li> <li>credential id (base64 blob);</li> <li>attestation signature (base64 blob);</li> <li>attestation certificate, if present (base64 blob).</li> <li>the credential's associated 32-byte symmetric key (“largeBlobKey”), if present (base64 blob).</li>
</ol>
<p>Upon the successful verification of a credential, <code>fido2-cred</code> outputs:</p>

<ol> <li>credential id (base64 blob);</li> <li>PEM-encoded credential key.</li>
</ol> <h2>EXAMPLES</h2>
<p>Create a new <i>es256</i> credential on /dev/hidraw5, verify it, and save the id and the public key of the credential in <i>cred</i>:</p>

<p><code>$ echo credential challenge | openssl sha256 -binary | base64 &gt; cred_param</code></p>
<p><code>$ echo relying party &gt;&gt; cred_param</code></p>
<p><code>$ echo user name &gt;&gt; cred_param</code></p>
<p><code>$ dd if=/dev/urandom bs=1 count=32 | base64 &gt;&gt; cred_param</code></p>
<p><code>$ fido2-cred -M -i cred_param /dev/hidraw5 | fido2-cred -V -o cred</code></p> <h2>SEE ALSO</h2>
<p>fido2-assert(1), fido2-token(1)</p> <h2>CAVEATS</h2>
<p>Please note that <code>fido2-cred</code> handles Basic Attestation and Self Attestation transparently. In the case of Basic Attestation, the validity of the authenticator's attestation certificate is <i>not</i> verified.</p>
