---
title: "tpm_createek(8)"
name: "tpm_createek"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_createek/"
description: "tpm_createek – create an Endorsement Key Pair on the TPM"
---

<p><br/>
TPM Management - tpm_createek
</p><h2>NAME</h2>
<p>tpm_createek - create an Endorsement Key Pair on the TPM</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_createek [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm_createek</b> creates and Endorsement Key Pair on the TPM (via the TPM_CreateEndorsementKeyPair API). This should rarely be required as the Endorsement Key is normally installed as part of manufacturing. However, you might need to run this command once if commands such as tpm_getpubek are returning error code 35 from the TPM layer.</p>

<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display command usage info.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display command version info.</dd> 
<dt><b>-l</b>, <b>--log</b> [none|error|info|debug]</dt> 
<dd>Set logging level.  </dd>
</dl> <h2>OPTIONS VALID ONLY FOR TPM VERSION 1.2</h2>
<dl> 
<dt><b>-r</b>, <b>--revocable</b></dt> 
<dd>Creates a <b>revocable</b> key pair instead of non-revocable one. Requires secret data (either <b>-g</b> <b>-o</b> or <b>-i</b> - see below).</dd> 
<dt><b>-i</b>, <b>--infile</b> [input file]</dt> 
<dd>Specifies the file that contains the secret data used as revoke data do the new revocable EK pair. Only the first 20 bytes of this file are used and the remaining ones are ignored.</dd> 
<dt><b>-g</b>, <b>--generate-secret</b></dt> 
<dd>Generates a random 20 bytes value that is used as the EK pair revocable secret data. Requires <b>-o</b> (see below).</dd> 
<dt><b>-o</b>, <b>--outfile</b> [output file]</dt> 
<dd>Specifies the file to write the generated revocable secret data to, for further use.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tpm_version/">tpm_version</a></b>(1), <b><a href="/docs/linux/man/8-tpm_getpubek/">tpm_getpubek</a></b>(8), <b><a href="/docs/linux/man/8-tcsd/">tcsd</a></b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
