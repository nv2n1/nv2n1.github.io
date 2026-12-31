---
title: "tpm_verifyquote(8)"
name: "tpm_verifyquote"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_verifyquote/"
description: "tpm_verifyquote – verify the signature produced by a TPM quote"
---

<p>tpm_verifyquote – verify the signature produced by a TPM quote</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_verifyquote [-hv] PUBKEY-FILE HASH-FILE NONCE-FILE [QUOTE-FILE]</code></pre><h2>DESCRIPTION</h2>
<p>The program verifies the signature produced by a TPM quote in the file QUOTE-FILE, or when absent, the quote read from standard input. The file PUBKEY-FILE contains the public key used to validate the signature. The file HASH-FILE contains the signed data generated using the same key and Platform Configuration Registers used to generate the quote. Critically, the signed data includes the PCR composite hash used to validate that the PCRs contain their expected values. The file NONCE-FILE contains the nonce used to generate the quote.</p>
<dl> 
<dt>-h</dt> 
<dd>Display command usage info.</dd> 
<dt>-v</dt> 
<dd>Display command version info.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tpm_quote_tools/">tpm_quote_tools</a></b>(8), <b><a href="/docs/linux/man/8-tpm_mkaik/">tpm_mkaik</a></b>(8), <b><a href="/docs/linux/man/8-tpm_getpcrhash/">tpm_getpcrhash</a></b>(8), <b><a href="/docs/linux/man/8-tpm_getquote/">tpm_getquote</a></b>(8)</p>
