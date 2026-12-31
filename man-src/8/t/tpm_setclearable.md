---
title: "tpm_setclearable(8)"
name: "tpm_setclearable"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_setclearable/"
description: "tpm_setclearable – disable TPM clear operations"
---

<p><br/>
TPM Management - tpm_setclearable
</p><h2>NAME</h2>
<p>tpm_setclearable - disable TPM clear operations</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_setclearable [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm_setclearable</b> reports the status of the TPM's flags regarding how the TPM can be cleared. This is the default behavior and also accessible via the <b>--status</b> option. Requesting a report of this status prompts for the owner password. The <b>--owner</b> option requests that the TPM disable clear operations (via the TPM_DisableOwnerClear API) disabling the owner from clearing out the ownership information. This operation prompts for the owner password. This operation is in effect until the current owner is cleared. The <b>--force</b> option (via the TPM_DisableForceClear API) disables using Phyiscal Presence to authorize a clear operation. This operation does not require authorization and will skip the owner password prompt. This operation is only in effect until a reboot.</p>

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
<dd>Report the status of flags regarding how the TPM can be cleared.</dd> 
<dt><b>-o</b>, <b>--owner</b></dt> 
<dd>Disable use of owner authorization for authorizating a clear operation until a new owner exists.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Disable use of Physical Presence for authorizating a clear operation until a reboot has occurred.</dd> 
<dt><b>-z</b>, <b>--well-known</b></dt> 
<dd>Authenticate using 20 bytes of zeros as owner password (the default TSS Well Known Secret), instead of prompting for an owner password.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tpm_version/">tpm_version</a></b>(1), <b><a href="/docs/linux/man/8-tpm_takeownership/">tpm_takeownership</a></b>(8), <b><a href="/docs/linux/man/8-tpm_clear/">tpm_clear</a></b>(8), <b><a href="/docs/linux/man/8-tcsd/">tcsd</a></b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
