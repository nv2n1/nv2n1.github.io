---
title: "tpm_getpcrhash(8)"
name: "tpm_getpcrhash"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_getpcrhash/"
description: "tpm_getpcrhash – return the signed data produced by a TPM quote"
---

<p>tpm_getpcrhash – return the signed data produced by a TPM quote</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_getpcrhash [-r HOST] [-hv] UUID-FILE HASH-FILE PCR-VALUE-FILE PCRS</code></pre><h2>DESCRIPTION</h2>
<p>The program returns the signed data produced by a TPM quote in the file HASH-FILE and the list of Platform Configuration Register values in the file PCR-VALUE-FILE. PCRS is a sequence of integers that specify the Platform Configuration Registers used to produce the signed data. The key used for the operation is the one registered under the UUID in UUID-FILE. The nonce used while quoting is unpredictable. The nonce field in the signed data is ignored when using the signed data to verify a quote.</p>
<dl> 
<dt>-r HOST</dt> 
<dd>Perform operation on remote HOST.</dd> 
<dt>-h</dt> 
<dd>Display command usage info.</dd> 
<dt>-v</dt> 
<dd>Display command version info.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tpm_quote_tools/">tpm_quote_tools</a></b>(8), <b><a href="/docs/linux/man/8-tpm_loadkey/">tpm_loadkey</a></b>(8), <b><a href="/docs/linux/man/8-tpm_getquote/">tpm_getquote</a></b>(8), <b><a href="/docs/linux/man/8-tpm_verifyquote/">tpm_verifyquote</a></b>(8), <b>tpm_updateprchash</b>(8)</p>
