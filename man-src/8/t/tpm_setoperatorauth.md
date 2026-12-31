---
title: "tpm_setoperatorauth(8)"
name: "tpm_setoperatorauth"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_setoperatorauth/"
description: "tpm_setoperatorauth – sets the operator authorization value in the TPM"
---

<p><br/>
TPM Management - tpm_setoperatorauth
</p><h2>NAME</h2>
<p>tpm_setoperatorauth - sets the operator authorization value in the TPM</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_setoperatorauth [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm_setoperatorauth</b> allows setting the operator authorization value in the TPM (via the TPM_SetOperatorAuth API). This operation prompts for the new password and a confirmation of it. The <b>--well-known</b> option tells the API to use the default TSS_WELL_KNOWN_SECRET (a 20-bytes array of zeros) as operator authorization information, instead of prompting for one.</p>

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
<dd>Use the default TSS_WELL_KNOWN_SECRET 20-bytes array of zeros as the operator password.</dd> 
<dt><b>-p</b>, <b>--op_password_unicode</b></dt> 
<dd>Use TSS UNICODE encoding for new operator password to comply with applications using TSS popup boxes  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tpm_version/">tpm_version</a></b>(1), <b><a href="/docs/linux/man/8-tpm_takeownership/">tpm_takeownership</a></b>(8), <b><a href="/docs/linux/man/8-tcsd/">tcsd</a></b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
