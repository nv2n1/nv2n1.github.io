---
title: "fido2-token(1)"
name: "fido2-token"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fido2-token/"
description: "fido2-token – find and manage a FIDO2 authenticator"
---

<p><code>fido2-token</code> – find and manage a FIDO2 authenticator</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>fido2-token</code></td> <td><code>-C</code> [<code>-d</code>] <var>device</var></td> </tr>
</table><table> <tr> <td><code>fido2-token</code></td> <td><code>-D</code> [<code>-d</code>] <code>-i</code> <var>cred_id</var> <var>device</var></td> </tr>
</table><table> <tr> <td><code>fido2-token</code></td> <td><code>-D</code> <code>-b</code> [<code>-d</code>] <code>-k</code> <var>key_path</var> <var>device</var></td> </tr>
</table><table> <tr> <td><code>fido2-token</code></td> <td><code>-D</code> <code>-b</code> [<code>-d</code>] <code>-n</code> <var>rp_id</var> [<code>-i</code> <var>cred_id</var>] <var>device</var></td> </tr>
</table><table> <tr> <td><code>fido2-token</code></td> <td><code>-D</code> <code>-e</code> [<code>-d</code>] <code>-i</code> <var>template_id</var> <var>device</var></td> </tr>
</table><table> <tr> <td><code>fido2-token</code></td> <td><code>-D</code> <code>-u</code> [<code>-d</code>] <var>device</var></td> </tr>
</table><table> <tr> <td><code>fido2-token</code></td> <td><code>-G</code> <code>-b</code> [<code>-d</code>] <code>-k</code> <var>key_path</var> <var>blob_path</var> <var>device</var></td> </tr>
</table><table> <tr> <td><code>fido2-token</code></td> <td><code>-G</code> <code>-b</code> [<code>-d</code>] <code>-n</code> <var>rp_id</var> [<code>-i</code> <var>cred_id</var>] <var>blob_path</var> <var>device</var></td> </tr>
</table><table> <tr> <td><code>fido2-token</code></td> <td><code>-G</code> <code>-t</code> <var>ppuat_path</var> <var>device</var></td> </tr>
</table><table> <tr> <td><code>fido2-token</code></td> <td><code>-I</code> [<code>-cd</code>] [<code>-k</code> <var>rp_id</var> <code>-i</code> <var>cred_id</var>] [<code>-t</code> <var>ppuat_path</var>] <var>device</var></td> </tr>
</table><table> <tr> <td><code>fido2-token</code></td> <td><code>-L</code> [<code>-bder</code>] [<code>-k</code> <var>rp_id</var>] [device]</td> </tr>
</table><table> <tr> <td><code>fido2-token</code></td> <td><code>-R</code> [<code>-d</code>] <var>device</var></td> </tr>
</table><table> <tr> <td><code>fido2-token</code></td> <td><code>-S</code> [<code>-adefu</code>] <var>device</var></td> </tr>
</table><table> <tr> <td><code>fido2-token</code></td> <td><code>-S</code> [<code>-d</code>] <code>-i</code> <var>template_id</var> <code>-n</code> <var>template_name</var> <var>device</var></td> </tr>
</table><table> <tr> <td><code>fido2-token</code></td> <td><code>-S</code> [<code>-d</code>] <code>-l</code> <var>pin_length</var> <var>device</var></td> </tr>
</table><table> <tr> <td><code>fido2-token</code></td> <td><code>-S</code> <code>-b</code> [<code>-d</code>] <code>-k</code> <var>key_path</var> <var>blob_path</var> <var>device</var></td> </tr>
</table><table> <tr> <td><code>fido2-token</code></td> <td><code>-S</code> <code>-b</code> [<code>-d</code>] <code>-n</code> <var>rp_id</var> [<code>-i</code> <var>cred_id</var>] <var>blob_path</var> <var>device</var></td> </tr>
</table><table> <tr> <td><code>fido2-token</code></td> <td><code>-S</code> <code>-c</code> [<code>-d</code>] <code>-i</code> <var>cred_id</var> <code>-k</code> <var>user_id</var> <code>-n</code> <var>name</var> <code>-p</code> <var>display_name</var> <var>device</var></td> </tr>
</table><table> <tr> <td><code>fido2-token</code></td> <td><code>-S</code> <code>-m</code> <var>rp_id</var> <var>device</var></td> </tr>
</table><table> <tr> <td><code>fido2-token</code></td> <td><code>-V</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>fido2-token</code> manages a FIDO2 authenticator.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-C</code> <var>device</var></dt> 
<dd>Changes the PIN of <var>device</var>. The user will be prompted for the current and new PINs.</dd> 
<dt><code>-D</code> <code>-i</code> <var>id</var> <var>device</var></dt> 
<dd>Deletes the resident credential specified by <var>id</var> from <var>device</var>, where <var>id</var> is the credential's base64-encoded id. The user will be prompted for the PIN.</dd> 
<dt><code>-D</code> <code>-b</code> <code>-k</code> <var>key_path</var> <var>device</var></dt> 
<dd>Deletes a “largeBlob” encrypted with <var>key_path</var> from <var>device</var>, where <var>key_path</var> holds the blob's base64-encoded 32-byte AES-256 GCM encryption key. A PIN or equivalent user-verification gesture is required.</dd> 
<dt><code>-D</code> <code>-b</code> <code>-n</code> <var>rp_id</var> [<code>-i</code> <var>cred_id</var>] <var>device</var></dt> 
<dd>Deletes a “largeBlob” corresponding to <var>rp_id</var> from <var>device</var>. If <var>rp_id</var> has multiple credentials enrolled on <var>device</var>, the credential ID must be specified using <code>-i</code> <var>cred_id</var>, where <var>cred_id</var> is a base64-encoded blob. A PIN or equivalent user-verification gesture is required.</dd> 
<dt><code>-D</code> <code>-e</code> <code>-i</code> <var>id</var> <var>device</var></dt> 
<dd>Deletes the biometric enrollment specified by <var>id</var> from <var>device</var>, where <var>id</var> is the enrollment's template base64-encoded id. The user will be prompted for the PIN.</dd> 
<dt><code>-D</code> <code>-u</code> <var>device</var></dt> 
<dd>Disables the CTAP 2.1 “user verification always” feature on <var>device</var>.</dd> 
<dt><code>-G</code> <code>-t</code> <var>ppuat_path</var> <var>device</var></dt> 
<dd>Retrieves a CTAP 2.2 persistent PIN/UV Auth token with read-only credential management permissions from <var>device</var> and writes it to <var>ppuat_path</var>.</dd> 
<dt><code>-G</code> <code>-b</code> <code>-k</code> <var>key_path</var> <var>blob_path</var> <var>device</var></dt> 
<dd>Gets a CTAP 2.1 “largeBlob” encrypted with <var>key_path</var> from <var>device</var>, where <var>key_path</var> holds the blob's base64-encoded 32-byte AES-256 GCM encryption key. The blob is written to <var>blob_path</var>.</dd> 
<dt><code>-G</code> <code>-b</code> <code>-n</code> <var>rp_id</var> [<code>-i</code> <var>cred_id</var>] <var>blob_path</var> <var>device</var></dt> 
<dd>Gets a CTAP 2.1 “largeBlob” associated with <var>rp_id</var> from <var>device</var>. If <var>rp_id</var> has multiple credentials enrolled on <var>device</var>, the credential ID must be specified using <code>-i</code> <var>cred_id</var>, where <var>cred_id</var> is a base64-encoded blob. The blob is written to <var>blob_path</var>. A PIN or equivalent user-verification gesture is required.</dd> 
<dt><code>-I</code> <var>device</var> [<code>-t</code> <var>ppuat_path</var>]</dt> 
<dd>Retrieves information on <var>device</var>. If <code>-t</code> <var>ppuat_path</var> is given, <code>fido2-token</code> will attempt to use the CTAP 2.2 persistent PIN/UV Auth token stored in the file to decrypt encrypted device information.</dd> 
<dt><code>-I</code> <code>-c</code> <var>device</var></dt> 
<dd>Retrieves resident credential metadata from <var>device</var>. The user will be prompted for the PIN.</dd> 
<dt><code>-I</code> <code>-k</code> <var>rp_id</var> <code>-i</code> <var>cred_id</var> <var>device</var></dt> 
<dd>Prints the credential id (base64-encoded) and public key (PEM encoded) of the resident credential specified by <var>rp_id</var> and <var>cred_id</var>, where <var>rp_id</var> is a UTF-8 relying party id, and <var>cred_id</var> is a base64-encoded credential id. The user will be prompted for the PIN.</dd> 
<dt><code>-L</code></dt> 
<dd>Produces a list of authenticators found by the operating system.</dd> 
<dt><code>-L</code> <code>-b</code> <var>device</var></dt> 
<dd>Produces a list of CTAP 2.1 “largeBlobs” on <var>device</var>. A PIN or equivalent user-verification gesture is required.</dd> 
<dt><code>-L</code> <code>-e</code> <var>device</var></dt> 
<dd>Produces a list of biometric enrollments on <var>device</var>. The user will be prompted for the PIN.</dd> 
<dt><code>-L</code> <code>-r</code> <var>device</var></dt> 
<dd>Produces a list of relying parties with resident credentials on <var>device</var>. The user will be prompted for the PIN.</dd> 
<dt><code>-L</code> <code>-k</code> <var>rp_id</var> <var>device</var></dt> 
<dd>Produces a list of resident credentials corresponding to relying party <var>rp_id</var> on <var>device</var>. The user will be prompted for the PIN.</dd> 
<dt><code>-R</code></dt> 
<dd>Performs a reset on <var>device</var>. <code>fido2-token</code> will NOT prompt for confirmation.</dd> 
<dt><code>-S</code></dt> 
<dd>Sets the PIN of <var>device</var>. The user will be prompted for the PIN.</dd> 
<dt><code>-S</code> <code>-a</code> <var>device</var></dt> 
<dd>Enables CTAP 2.1 Enterprise Attestation on <var>device</var>.</dd> 
<dt><code>-S</code> <code>-b</code> <code>-k</code> <var>key_path</var> <var>blob_path</var> <var>device</var></dt> 
<dd>Sets a CTAP 2.1 “largeBlob” encrypted with <var>key_path</var> on <var>device</var>, where <var>key_path</var> holds the blob's base64-encoded 32-byte AES-256 GCM encryption key. The blob is read from <var>blob_path</var>. A PIN or equivalent user-verification gesture is required.</dd> 
<dt><code>-S</code> <code>-b</code> <code>-n</code> <var>rp_id</var> [<code>-i</code> <var>cred_id</var>] <var>blob_path</var> <var>device</var></dt> 
<dd>Sets a CTAP 2.1 “largeBlob” associated with <var>rp_id</var> on <var>device</var>. The blob is read from <var>blob_path</var>. If <var>rp_id</var> has multiple credentials enrolled on <var>device</var>, the credential ID must be specified using <code>-i</code> <var>cred_id</var>, where <var>cred_id</var> is a base64-encoded blob. A PIN or equivalent user-verification gesture is required.</dd> 
<dt><code>-S</code> <code>-c</code> <code>-i</code> <var>cred_id</var> <code>-k</code> <var>user_id</var> <code>-n</code> <var>name</var> <code>-p</code> <var>display_name</var> <var>device</var></dt> 
<dd>Sets the <var>name</var> and <var>display_name</var> attributes of the resident credential identified by <var>cred_id</var> and <var>user_id</var>, where <var>name</var> and <var>display_name</var> are UTF-8 strings and <var>cred_id</var> and <var>user_id</var> are base64-encoded blobs. A PIN or equivalent user-verification gesture is required.</dd> 
<dt><code>-S</code> <code>-e</code> <var>device</var></dt> 
<dd>Performs a new biometric enrollment on <var>device</var>. The user will be prompted for the PIN.</dd> 
<dt><code>-S</code> <code>-e</code> <code>-i</code> <var>template_id</var> <code>-n</code> <var>template_name</var> <var>device</var></dt> 
<dd>Sets the friendly name of the biometric enrollment specified by <var>template_id</var> to <var>template_name</var> on <var>device</var>, where <var>template_id</var> is base64-encoded and <var>template_name</var> is a UTF-8 string. The user will be prompted for the PIN.</dd> 
<dt><code>-S</code> <code>-f</code> <var>device</var></dt> 
<dd>Forces a PIN change on <var>device</var>. The user will be prompted for the PIN.</dd> 
<dt><code>-S</code> <code>-l</code> <var>pin_length</var> <var>device</var></dt> 
<dd>Sets the minimum PIN length of <var>device</var> to <var>pin_length</var>. The user will be prompted for the PIN.</dd> 
<dt><code>-S</code> <code>-m</code> <var>rp_id</var> <var>device</var></dt> 
<dd>Sets the list of relying party IDs that are allowed to retrieve the minimum PIN length of <var>device</var>. Multiple IDs may be specified, separated by commas. The user will be prompted for the PIN.</dd> 
<dt><code>-S</code> <code>-u</code> <var>device</var></dt> 
<dd>Enables the CTAP 2.1 “user verification always” feature on <var>device</var>.</dd> 
<dt><code>-V</code></dt> 
<dd>Prints version information.</dd> 
<dt><code>-d</code></dt> 
<dd>Causes <code>fido2-token</code> to emit debugging output on <i>stderr</i>.</dd>
</dl>
<p>If a <i>tty</i> is available, <code>fido2-token</code> will use it to prompt for PINs. Otherwise, <i>stdin</i> is used.</p>
<p><code>fido2-token</code> exits 0 on success and 1 on error.</p> <h2>SEE ALSO</h2>
<p>fido2-assert(1), fido2-cred(1)</p> <h2>CAVEATS</h2>
<p>The actual user-flow to perform a reset is outside the scope of the FIDO2 specification, and may therefore vary depending on the authenticator. Yubico authenticators do not allow resets after 5 seconds from power-up, and expect a reset to be confirmed by the user through touch within 30 seconds.</p>
<p>An authenticator's path may contain spaces.</p>
<p>Resident credentials are called “discoverable credentials” in CTAP 2.1.</p>
<p>Whether the CTAP 2.1 “user verification always” feature is activated or deactivated after an authenticator reset is vendor-specific.</p>
