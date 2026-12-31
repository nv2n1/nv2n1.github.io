---
title: "tpm_setenable(8)"
name: "tpm_setenable"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_setenable/"
description: "tpm_setenable – change TPM enable states"
---

<p><br/>
TPM Management - tpm_setenable
</p><h2>NAME</h2>
<p>tpm_setenable - change TPM enable states</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_setenable [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm_setenable</b> reports the status of the TPM's flags regarding the enable state of the TPM. This is the default behavior and also accessible via the <b>--status</b> option. Requesting a report of this status prompts for the owner password. The <b>--enable</b> option changes the system's TPM to the enabled state (via the TPM_OwnerSetDisable API). This operation prompts for the owner password and is persistent. The <b>--disable</b> option (via the TPM_OwnerSetDisable API) changes the system's TPM to the disabled state. This operation prompts for the owner password and is persistent. A disabled TPM is essentially off and does not allow a tpm_takeownership to occur. The <b>--force</b> option overrides the owner password prompt and relies on physical presence for the operation authorization (via the TPM_PhysicalEnable and TPM_PhysicalDisable APIs). The <b>--enable</b>, <b>--disable</b>, and <b>--status</b> options are mutually exclusive and the last one on the command line will be carried out.</p>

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
<dd>Report the status of flags regarding the TPM enable states.</dd> 
<dt><b>-e</b>, <b>--enable</b></dt> 
<dd>Make the TPM enabled. Operation is persistent and prompts for owner authorization.</dd> 
<dt><b>-d</b>, <b>--disable</b></dt> 
<dd>Make the TPM disabled. Operation is persistent and prompts for owner authorization.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Overrides the prompt for owner authorization and uses physical presence to authorize the action.</dd> 
<dt><b>-z</b>, <b>--well-known</b></dt> 
<dd>Authenticate using 20 bytes of zeros as owner password (the default TSS Well Known Secret), instead of prompting for an owner password.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tpm_version/">tpm_version</a></b>(1), <b><a href="/docs/linux/man/8-tpm_setpresence/">tpm_setpresence</a></b>(8), <b><a href="/docs/linux/man/8-tpm_takeownership/">tpm_takeownership</a></b>(8), <b><a href="/docs/linux/man/8-tpm_setactive/">tpm_setactive</a></b>(8), <b><a href="/docs/linux/man/8-tcsd/">tcsd</a></b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
