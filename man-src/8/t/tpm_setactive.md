---
title: "tpm_setactive(8)"
name: "tpm_setactive"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_setactive/"
description: "tpm_setactive – change TPM active states"
---

<p><br/>
TPM Management - tpm_setactive
</p><h2>NAME</h2>
<p>tpm_setactive - change TPM active states</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_setactive [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm_setactive</b> reports the status of the TPM's flags regarding the active state of the TPM. This is the default behavior and also accessible via the <b>--status</b> option. Requesting a report of this status prompts for the owner password. The <b>--active</b> option changes the TPM to the active state (via the TPM_PhysicalSetDeactivated API). This operation requires evidence of physical presence, is persistent and requires a reboot to take effect. The <b>--inactive</b> option (via the TPM_PhysicalSetDeactivated API) changes the TPM to the inactive state. This operation requires evidence of physical presence, is persistent and requires a reboot to take effect. An inactive TPM is essentially off but still allows for a tpm_takeownership to occur. The <b>--temp</b> option causes deactivation (via the TPM_SetTempDeactivated API) to happen immediately but only endure for the current boot cycle. The <b>--status</b>, <b>--active</b>, <b>--inactive</b>, and <b>--temp</b> options are mutually exclusive and the last one on the command line will be carried out.</p>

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
<dd>Report the status of flags regarding the TPM active states.</dd> 
<dt><b>-a</b>, <b>--active</b></dt> 
<dd>Make the TPM active. Operation is persistent, requires phyiscal presence to authorize, and a reboot to take effect.</dd> 
<dt><b>-i</b>, <b>--inactive</b></dt> 
<dd>Make the TPM inactive. Operation is persistent, requires phyiscal presence to authorize, and a reboot to take effect.</dd> 
<dt><b>-t</b>, <b>--temp</b></dt> 
<dd>Makes the TPM inactive for the current boot cycle only.</dd> 
<dt><b>-z</b>, <b>--well-known</b></dt> 
<dd>Authenticate using 20 bytes of zeros as owner password (the default TSS Well Known Secret), instead of prompting for an owner password.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tpm_version/">tpm_version</a></b>(1), <b><a href="/docs/linux/man/8-tpm_setpresence/">tpm_setpresence</a></b>(8), <b><a href="/docs/linux/man/8-tpm_takeownership/">tpm_takeownership</a></b>(8), <b><a href="/docs/linux/man/8-tpm_setenable/">tpm_setenable</a></b>(8), <b><a href="/docs/linux/man/8-tcsd/">tcsd</a></b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
