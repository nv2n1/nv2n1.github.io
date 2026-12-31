---
title: "tpm_revokeek(8)"
name: "tpm_revokeek"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_revokeek/"
description: "tpm_revokeek – revokes the Endorsement Key Pair of the TPM"
---

<p><br/>
TPM Management - tpm_revokeek
</p><h2>NAME</h2>
<p>tpm_revokeek - revokes the Endorsement Key Pair of the TPM</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_revokeek [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm_revokeek</b> clears the TPM revocable Endorsement Key Pair (via the TPM_RevokeEndorsementKey API). This command erases all counters (except the base one), erases the Ek, the SRK, the owner auth and any NVRAM locked to the owner auth. It does not touch the delegation tables or other NVRAM.</p>

<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display command usage info.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display command version info.</dd> 
<dt><b>-l</b>, <b>--log</b> [none|error|info|debug]</dt> 
<dd>Set logging level.</dd> 
<dt><b>-i</b>, <b>--infile</b> [input file]</dt> 
<dd>Specifies the file that contains the authorization information required to revoke the Ek (secret data generated during the revocable Ek creation process). Only the first 20 bytes of this file are used and the remaining ones are ignored.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tpm_version/">tpm_version</a></b>(1), <b><a href="/docs/linux/man/8-tpm_createek/">tpm_createek</a></b>(8), <b><a href="/docs/linux/man/8-tpm_getpubek/">tpm_getpubek</a></b>(8), <b><a href="/docs/linux/man/8-tcsd/">tcsd</a></b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
