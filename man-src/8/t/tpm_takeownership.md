---
title: "tpm_takeownership(8)"
name: "tpm_takeownership"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_takeownership/"
description: "tpm_takeownership – setup an owner on the TPM"
---

<p><br/>
TPM Management - tpm_takeownership
</p><h2>NAME</h2>
<p>tpm_takeownership - setup an owner on the TPM</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_takeownership [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm_takeownership</b> setup an owner on the system's TPM (via the TPM_TakeOwnership API). This operation requires the TPM to be enabled and can be restricted by tpm_setownable. The command will prompt for owner and SRK passwords and confirmations of these if executed without either of the <b>-well-known</b> options, otherwise, a secret of all zeros is set for the requested password. After the second confirmation, be patient as the command may take awhile.</p>

<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display command usage info.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display command version info.</dd> 
<dt><b>-l</b>, <b>--log</b> [none|error|info|debug]</dt> 
<dd>Set logging level.</dd> 
<dt><b>-u</b>, <b>--unicode</b></dt> 
<dd>Use TSS UNICODE encoding for passwords to comply with applications using TSS popup boxes</dd> 
<dt><b>-y</b>, <b>--owner-well-known</b></dt> 
<dd>Set a secret of all zeros (20 bytes of zeros) as the owner's secret.</dd> 
<dt><b>-z</b>, <b>--srk-well-known</b></dt> 
<dd>Set a secret of all zeros (20 bytes of zeros) as the SRK secret.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tpm_version/">tpm_version</a></b>(1), <b><a href="/docs/linux/man/8-tpm_setownable/">tpm_setownable</a></b>(8), <b><a href="/docs/linux/man/8-tpm_setenable/">tpm_setenable</a></b>(8), <b><a href="/docs/linux/man/8-tcsd/">tcsd</a></b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
