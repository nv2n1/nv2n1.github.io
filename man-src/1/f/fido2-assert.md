---
title: "fido2-assert(1)"
name: "fido2-assert"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fido2-assert/"
description: "fido2-assert – get/verify a FIDO2 assertion"
---

<p><code>fido2-assert</code> – get/verify a FIDO2 assertion</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>fido2-assert</code></td> <td><code>-G</code> [<code>-bdhpruvw</code>] [<code>-t</code> <var>option</var>] [<code>-i</code> <var>input_file</var>] [<code>-o</code> <var>output_file</var>] <var>device</var></td> </tr>
</table><table> <tr> <td><code>fido2-assert</code></td> <td><code>-V</code> [<code>-dhpv</code>] [<code>-i</code> <var>input_file</var>] <var>key_file</var> [<var>type</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>fido2-assert</code> gets or verifies a FIDO2 assertion.</p>
<p>The input of <code>fido2-assert</code> is defined by the parameters of the assertion to be obtained/verified. See the INPUT FORMAT section for details.</p>
<p>The output of <code>fido2-assert</code> is defined by the result of the selected operation. See the OUTPUT FORMAT section for details.</p>
<p>If an assertion is successfully obtained or verified, <code>fido2-assert</code> exits 0. Otherwise, <code>fido2-assert</code> exits 1.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-G</code></dt> 
<dd>Tells <code>fido2-assert</code> to obtain a new assertion from <var>device</var>.</dd> 
<dt><code>-V</code></dt> 
<dd>Tells <code>fido2-assert</code> to verify an assertion using the PEM-encoded public key in <var>key_file</var> of type <var>type</var>, where <var>type</var> may be <i>es256</i> (denoting ECDSA over NIST P-256 with SHA-256), <i>es384</i> (denoting ECDSA over NIST P-384 with SHA-384), <i>rs256</i> (denoting 2048-bit RSA with PKCS#1.5 padding and SHA-256), or <i>eddsa</i> (denoting EDDSA over Curve25519 with SHA-512). If <var>type</var> is not specified, <i>es256</i> is assumed.</dd> 
<dt><code>-b</code></dt> 
<dd>Request the credential's “largeBlobKey”, a 32-byte symmetric key associated with the asserted credential.</dd> 
<dt><code>-h</code></dt> 
<dd>If obtaining an assertion, enable the FIDO2 hmac-secret extension. If verifying an assertion, check whether the extension data bit was signed by the authenticator.</dd> 
<dt><code>-d</code></dt> 
<dd>Causes <code>fido2-assert</code> to emit debugging output on <i>stderr</i>.</dd> 
<dt><code>-i</code> <var>input_file</var></dt> 
<dd>Tells <code>fido2-assert</code> to read the parameters of the assertion from <var>input_file</var> instead of <i>stdin</i>.</dd> 
<dt><code>-o</code> <var>output_file</var></dt> 
<dd>Tells <code>fido2-assert</code> to write output on <var>output_file</var> instead of <i>stdout</i>.</dd> 
<dt><code>-p</code></dt> 
<dd>If obtaining an assertion, request user presence. If verifying an assertion, check whether the user presence bit was signed by the authenticator.</dd> 
<dt><code>-r</code></dt> 
<dd>Obtain an assertion using a resident credential. If <code>-r</code> is specified, <code>fido2-assert</code> will not expect a credential id in its input, and may output multiple assertions. Resident credentials are called “discoverable credentials” in CTAP 2.1.</dd> 
<dt><code>-t</code> <var>option</var></dt> 
<dd>Toggles a key/value <var>option</var>, where <var>option</var> is a string of the form “key=value”. The options supported at present are: <dl> 
<dt><code>up</code>=<var>true|false</var></dt> 
<dd>Asks the authenticator for user presence to be enabled or disabled.</dd> 
<dt><code>uv</code>=<var>true|false</var></dt> 
<dd>Asks the authenticator for user verification to be enabled or disabled.</dd> 
<dt><code>pin</code>=<var>true|false</var></dt> 
<dd>Tells <code>fido2-assert</code> whether to prompt for a PIN and request user verification.</dd> </dl> <p>The <code>-t</code> option may be specified multiple times.</p> </dd> 
<dt><code>-u</code></dt> 
<dd>Obtain an assertion using U2F. By default, <code>fido2-assert</code> will use FIDO2 if supported by the authenticator, and fallback to U2F otherwise.</dd> 
<dt><code>-v</code></dt> 
<dd>If obtaining an assertion, prompt the user for a PIN and request user verification from the authenticator. If verifying an assertion, check whether the user verification bit was signed by the authenticator.</dd> 
<dt><code>-w</code></dt> 
<dd>Tells <code>fido2-assert</code> that the first line of input when obtaining an assertion shall be interpreted as unhashed client data. This is required by Windows Hello, which calculates the client data hash internally.</dd>
</dl>
<p>If a <i>tty</i> is available, <code>fido2-assert</code> will use it to obtain the PIN. Otherwise, <i>stdin</i> is used.</p> <h2>INPUT FORMAT</h2>
<p>The input of <code>fido2-assert</code> consists of base64 blobs and UTF-8 strings separated by newline characters ('\n').</p>
<p>When obtaining an assertion, <code>fido2-assert</code> expects its input to consist of:</p>

<ol> <li>client data hash (base64 blob);</li> <li>relying party id (UTF-8 string);</li> <li>credential id, if credential not resident (base64 blob);</li> <li>hmac salt, if the FIDO2 hmac-secret extension is enabled (base64 blob);</li>
</ol>
<p>When verifying an assertion, <code>fido2-assert</code> expects its input to consist of:</p>

<ol> <li>client data hash (base64 blob);</li> <li>relying party id (UTF-8 string);</li> <li>CBOR encoded authenticator data (base64 blob);</li> <li>assertion signature (base64 blob);</li>
</ol>
<p>UTF-8 strings passed to <code>fido2-assert</code> must not contain embedded newline or NUL characters.</p> <h2>OUTPUT FORMAT</h2>
<p>The output of <code>fido2-assert</code> consists of base64 blobs and UTF-8 strings separated by newline characters ('\n').</p>
<p>For each generated assertion, <code>fido2-assert</code> outputs:</p>

<ol> <li>client data hash (base64 blob);</li> <li>relying party id (UTF-8 string);</li> <li>CBOR encoded authenticator data (base64 blob);</li> <li>assertion signature (base64 blob);</li> <li>user id, if credential resident (base64 blob);</li> <li>hmac secret, if the FIDO2 hmac-secret extension is enabled (base64 blob);</li> <li>the credential's associated 32-byte symmetric key (“largeBlobKey”), if requested (base64 blob).</li>
</ol>
<p>When verifying an assertion, <code>fido2-assert</code> produces no output.</p> <h2>EXAMPLES</h2>
<p>Assuming cred contains a <i>es256</i> credential created according to the steps outlined in fido2-cred(1), obtain an assertion from an authenticator at /dev/hidraw5 and verify it:</p>

<p><code>$ echo assertion challenge | openssl sha256 -binary | base64 &gt; assert_param</code></p>
<p><code>$ echo relying party &gt;&gt; assert_param</code></p>
<p><code>$ head -1 cred &gt;&gt; assert_param</code></p>
<p><code>$ tail -n +2 cred &gt; pubkey</code></p>
<p><code>$ fido2-assert -G -i assert_param /dev/hidraw5 | fido2-assert -V pubkey es256</code></p> <h2>SEE ALSO</h2>
<p>fido2-cred(1), fido2-token(1)</p>
