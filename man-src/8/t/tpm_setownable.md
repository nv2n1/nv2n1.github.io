---
title: "tpm_setownable(8)"
name: "tpm_setownable"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_setownable/"
description: "tpm_setownable – change whether the TPM allows tpm_takeownership operations"
---

<p><br/>
TPM Management - tpm_setownable
</p><h2>NAME</h2>
<p>tpm_setownable - change whether the TPM allows tpm_takeownership operations</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_setownable [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm_setownable</b> reports the status of the TPM's flags regarding if the TPM can be owned. This is the default behavior and also accessible via the <b>--status</b> option. Requesting a report of this status prompts for the owner password. The <b>--allow</b> option sets the system's TPM to allow tpm_takeownership operations (via the TPM_SetOwnerInstall API). This operation requires physical presence. The <b>--prevent</b> option (via the TPM_SetOwnerInstall API) prevents the TPM from accepting tpm_takeownership operations. This operation requires physical presence. These operations are persistent. tpm_takeownership requires the tpm be enabled.</p>

<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display command usage info.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display command version info.</dd> 
<dt><b>-l</b>, <b>--log</b> [none|error|info|debug]</dt> 
<dd>Set logging level.</dd> 
<dt><b>-u</b>, <b>--unicode</b></dt> 
<dd>Use TSS UNICODE encoding for passwords to comply with applications using TSS popup boxes</dd> 
<dt><b>-s</b>, <b>--status</b></dt> 
<dd>Report the status of flags regarding if the TPM can be owned.</dd> 
<dt><b>-a</b>, <b>--allow</b></dt> 
<dd>Allow tpm_takeownership operations.</dd> 
<dt><b>-p</b>, <b>--prevent</b></dt> 
<dd>Prevent tpm_takeownership operations.</dd> 
<dt><b>-z</b>, <b>--well-known</b></dt> 
<dd>Authenticate using 20 bytes of zeros as owner password (the default TSS Well Known Secret), instead of prompting for an owner password.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tpm_version/">tpm_version</a></b>(1), <b><a href="/docs/linux/man/8-tpm_takeownership/">tpm_takeownership</a></b>(8), <b><a href="/docs/linux/man/8-tpm_setpresence/">tpm_setpresence</a></b>(8), <b><a href="/docs/linux/man/8-tpm_setenable/">tpm_setenable</a></b>(8), <b><a href="/docs/linux/man/8-tcsd/">tcsd</a></b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
