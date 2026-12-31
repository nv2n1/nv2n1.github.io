---
title: "tpm_getpubek(8)"
name: "tpm_getpubek"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_getpubek/"
description: "tpm_getpubek – display the public portion of the TPM's Endorsement Key"
---

<p><br/>
TPM Management - tpm_getpubek
</p><h2>NAME</h2>
<p>tpm_getpubek - display the public portion of the TPM's Endorsement Key</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_getpubek [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm_getpubek</b> requests the TPM's public portion of the Endorsement Key (via the TPM_ReadPubek API). This operation can be restricted to require owner authorization, in that case the command will prompt for the owner password and request the data. The key information is output on a successful call.</p>

<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display command usage info.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display command version info.</dd> 
<dt><b>-l</b>, <b>--log</b> [none|error|info|debug]</dt> 
<dd>Set logging level.</dd> 
<dt><b>-u</b>, <b>--unicode</b></dt> 
<dd>Use TSS UNICODE encoding for passwords to comply with applications using TSS popup boxes</dd> 
<dt><b>-z</b>, <b>--well-known</b></dt> 
<dd>Authenticate using 20 bytes of zeros as owner password (the default TSS Well Known Secret), instead of prompting for an owner password.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tpm_version/">tpm_version</a></b>(1), <b><a href="/docs/linux/man/8-tpm_takeownership/">tpm_takeownership</a></b>(8), <b><a href="/docs/linux/man/8-tpm_restrictpubek/">tpm_restrictpubek</a></b>(8), <b><a href="/docs/linux/man/8-tpm_createek/">tpm_createek</a></b>(8), <b><a href="/docs/linux/man/8-tcsd/">tcsd</a></b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
