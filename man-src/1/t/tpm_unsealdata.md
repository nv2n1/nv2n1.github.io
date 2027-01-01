---
title: "tpm_unsealdata(1)"
name: "tpm_unsealdata"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tpm_unsealdata/"
description: "tpm_unsealdata – unseal input data with the SRK of the system's TPM"
---

<p><br/>
TPM Management - tpm_unsealdata
</p><h2>NAME</h2>
<p>tpm_unsealdata - unseal input data with the SRK of the system's TPM</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_unsealdata [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm_unsealdata</b> unseals sensitive data that was sealed the SRK of the system's TPM.</p>

<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display command usage info.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display command version info.</dd> 
<dt><b>-l</b>, <b>--log</b> [none|error|info|debug]</dt> 
<dd>Set logging level.</dd> 
<dt><b>-i</b>, <b>--infile FILE</b></dt> 
<dd>File containing data to unseal.</dd> 
<dt><b>-o</b>, <b>--outfile FILE</b></dt> 
<dd>Filename to write unsealed data to. Default is STDOUT.</dd> 
<dt><b>-z</b>, <b>--well-known</b></dt> 
<dd>Use TSS_WELL_KNOWN_SECRET (20 zero bytes) as the SRK password. You will not be prompted for the SRK password with this option.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tpm_sealdata/">tpm_sealdata</a></b>(1), <b><a href="/docs/linux/man/3-tpmunsealfile/">tpmUnsealFile</a></b>(3)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
