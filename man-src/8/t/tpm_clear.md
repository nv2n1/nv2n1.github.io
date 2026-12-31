---
title: "tpm_clear(8)"
name: "tpm_clear"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_clear/"
description: "tpm_clear – return the TPM to the default state (unowned, disabled, inactive)"
---

<p><br/>
TPM Management - tpm_clear
</p><h2>NAME</h2>
<p>tpm_clear - return the TPM to the default state (unowned, disabled, inactive)</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_clear [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm_clear</b> requests that the system's TPM perform a clear (via the TPM_OwnerClear API) wiping out all ownership information, in effect invalidaing all keys and data tied to the TPM, as well as disabling and deactivating the TPM. This operation will prompt for the owner password. The <b>--force</b> option relies on Phyiscal Presence to authorize the command (via the TPM_ForceClear API) skipping the owner password prompt. The TPM OwnerClear API can be disabled until the current owner is cleared, requiring use of the <b>--force</b> with tpm_setclearable command. The TPM_ForceClear API can be disabled for the current boot cycle with the tpm_setclearable command. This command requires a reboot to complete the operation.</p>

<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display command usage info.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display command version info.</dd> 
<dt><b>-l</b>, <b>--log</b> [none|error|info|debug]</dt> 
<dd>Set logging level.</dd> 
<dt><b>-u</b>, <b>--unicode</b></dt> 
<dd>Use TSS UNICODE encoding for passwords to comply with applications using TSS popup boxes</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Rely on Physical Presence for authorization; therefore, do not prompt for owner password.</dd> 
<dt><b>-z</b>, <b>--well-known</b></dt> 
<dd>Authenticate using 20 bytes of zeros as owner password (the default TSS Well Known Secret), instead of prompting for an owner password.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tpm_version/">tpm_version</a></b>(1), <b><a href="/docs/linux/man/8-tpm_takeownership/">tpm_takeownership</a></b>(8), <b><a href="/docs/linux/man/8-tpm_setclearable/">tpm_setclearable</a></b>(8), <b><a href="/docs/linux/man/8-tpm_setactive/">tpm_setactive</a></b>(8), <b><a href="/docs/linux/man/8-tpm_setenable/">tpm_setenable</a></b>(8), <b><a href="/docs/linux/man/8-tcsd/">tcsd</a></b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
