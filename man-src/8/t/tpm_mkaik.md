---
title: "tpm_mkaik(8)"
name: "tpm_mkaik"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_mkaik/"
description: "tpm_mkaik – make a TPM Attestation Identity Key"
---

<p>tpm_mkaik – make a TPM Attestation Identity Key</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_mkaik [-zuhv] BLOB-FILE PUBKEY-FILE</code></pre><h2>DESCRIPTION</h2>
<p>The program generates a TPM Attestation Identity Key and stores it in the file BLOB-FILE. The public key is stored in the file PUBKEY-FILE. The public key is DER encoded.</p>
<dl> 
<dt>-z</dt> 
<dd>Use the well known secret used as the owner secret.</dd> 
<dt>-u</dt> 
<dd>Use TSS UNICODE encoding for passwords.</dd> 
<dt>-h</dt> 
<dd>Display command usage info.</dd> 
<dt>-v</dt> 
<dd>Display command version info.</dd>
</dl> <h2>BUGS</h2>
<p>Sometimes, when <b>tpm_mkaik</b> is invoked without the -z option, no password prompt appears. As a work around, use <b>tpm_changeownerauth</b> to set the secret to the well known one, generate the key, and then use <b>tpm_changeownerauth</b> to set the secret to its original value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tpm_quote_tools/">tpm_quote_tools</a></b>(8), <b><a href="/docs/linux/man/8-tpm_changeownerauth/">tpm_changeownerauth</a></b>(8)</p>
