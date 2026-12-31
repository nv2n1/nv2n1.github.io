---
title: "tpm_setpresence(8)"
name: "tpm_setpresence"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_setpresence/"
description: "tpm_setpresence- change TPM physical presence states or settings"
---

<p><br/>
TPM Management - tpm_setpresence
</p><h2>NAME</h2>
<p>tpm_setpresence- change TPM physical presence states or settings</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_setpresence [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm_setpresence</b> reports the status of the TPM's flags regarding physical presence. This is the default behavior and also accessible via the <b>--status</b> option. Requesting a report of this status prompts for the owner password. The <b>--assert</b> option changes the TPM to the physically present state. The <b>--clear</b> option changes the TPM to the not present state. The <b>--lock</b> option locks the TPM to the current physical presence state for the current boot cycle. The <b>--enable-cmd</b> option allows the TPM to accept local commands to toggle physical presence states. The <b>--disable-cmd</b> option prevents the TPM from accepting local commands to toggle physical presence states. The <b>--enable-hw</b> option allows the TPM to accept hardware signals to toggle physical presence states. The <b>--disable-hw</b> option prevents the TPM from accepting hardware signals to toggle physical presence states. The <b>--set-lifetime-lock</b> option locks the Command and Hardware enablement flags in their current state permenantly. This option can never be undone. The system will attempt to use the owner password to display the current states before preceding unless the <b>--yes</b> option is given to answer yes to all questions. All changes are made with the TSC_Physical Presence API.</p>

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
<dd>Report current physical presence states.</dd> 
<dt><b>-a</b>, <b>--assert</b></dt> 
<dd>Assert that an admin is physically present at the machine.</dd> 
<dt><b>-c</b>, <b>--clear</b></dt> 
<dd>Remove the assertion that an admin is physically present at the machine.</dd> 
<dt><b>--lock</b></dt> 
<dd>Lock the assertions of physical presence in there current states until a reboot.</dd> 
<dt><b>--enable-cmd</b></dt> 
<dd>Allow use of commands to signal an admin is physically present.</dd> 
<dt><b>--disable-cmd</b></dt> 
<dd>Disallow use of commands to signal an admin is physically present.</dd> 
<dt><b>--enable-hw</b></dt> 
<dd>Allow use of hardware signals to signal an admin is physically present.</dd> 
<dt><b>--disable-hw</b></dt> 
<dd>Disallow use of hardware signals to signal an admin is physically present.</dd> 
<dt><b>--set-lifetime-lock</b></dt> 
<dd>Allow no further changes to the flags controling how physical presence can be signaled. This is PERMANENT.</dd> 
<dt><b>-y</b>, <b>--yes</b></dt> 
<dd>Answer yes to all questions. Only applicable with <b>--set-lifetime-lock</b>.</dd> 
<dt><b>-z</b>, <b>--well-known</b></dt> 
<dd>Authenticate using 20 bytes of zeros as owner password (the default TSS Well Known Secret), instead of prompting for an owner password.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tpm_version/">tpm_version</a></b>(1), <b><a href="/docs/linux/man/8-tpm_setenable/">tpm_setenable</a></b>(8), <b><a href="/docs/linux/man/8-tpm_setactive/">tpm_setactive</a></b>(8), <b><a href="/docs/linux/man/8-tpm_setownable/">tpm_setownable</a></b>(8), <b><a href="/docs/linux/man/8-tcsd/">tcsd</a></b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
