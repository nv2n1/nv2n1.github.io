---
title: "tpm_getquote(8)"
name: "tpm_getquote"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_getquote/"
description: "tpm_getquote – return the signature produced by a TPM quote"
---

<p>tpm_getquote – return the signature produced by a TPM quote</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_getquote [-r HOST] [-p PCR-VALUES-FILE] [-hv] UUID-FILE NONCE-FILE QUOTE-FILE PCRS</code></pre><h2>DESCRIPTION</h2>
<p>The program returns the signature produced by a TPM quote in the file QUOTE-FILE. PCRS is a sequence of integers that specify the Platform Configuration Registers used to produce the signature. The key used for the operation is the one registered under the UUID in UUID-FILE. The nonce used is taken from the file NONCE-FILE.</p>
<dl> 
<dt>-r HOST</dt> 
<dd>Perform operation on remote HOST.</dd> 
<dt>-p PCR-VALUE-FILE</dt> 
<dd>Store the current list of PCR values in PCR-VALUE-FILE.</dd> 
<dt>-h</dt> 
<dd>Display command usage info.</dd> 
<dt>-v</dt> 
<dd>Display command version info.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tpm_quote_tools/">tpm_quote_tools</a></b>(8), <b><a href="/docs/linux/man/8-tpm_loadkey/">tpm_loadkey</a></b>(8), <b><a href="/docs/linux/man/8-tpm_getpcrhash/">tpm_getpcrhash</a></b>(8), <b><a href="/docs/linux/man/8-tpm_verifyquote/">tpm_verifyquote</a></b>(8)</p>
