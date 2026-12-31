---
title: "tpm_changeownerauth(8)"
name: "tpm_changeownerauth"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_changeownerauth/"
description: "tpm_changeownerauth – change the authorization data associated with the owner or SRK"
---

<p><br/>
TPM Management - tpm_changeownerauth
</p><h2>NAME</h2>
<p>tpm_changeownerauth - change the authorization data associated with the owner or SRK</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_changeownerauth [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm_changeownerauth</b> allows for changing the authorization data for the TPM owner or the TPM's Storage Root Key (via the TPM_ChangeAuthOwner API). This operation prompts for current password, followed by the new password and a confirmation of the new password. The <b>--owner</b> option changes the TPM owner password and <b>--srk</b> option changes the TPM's SRK password. The <b>--well-known</b> option is used when SRK or owner passwords need to be changed and current owner password is a secret of zeros, <b>--set-well-known</b> option changes current password to a secret of zeros, both options do not work by themselves, they must be used with <b>--owner</b> and <b>--srk</b> options to indicate which of these passwords will be changed.</p>

<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display command usage info.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display command version info.</dd> 
<dt><b>-l</b>, <b>--log</b> [none|error|info|debug]</dt> 
<dd>Set logging level.</dd> 
<dt><b>-u</b>, <b>--unicode</b></dt> 
<dd>Use TSS UNICODE encoding for passwords to comply with applications using TSS popup boxes</dd> 
<dt><b>-o</b>, <b>--owner</b></dt> 
<dd>Change the authorization data for the TPM owner.</dd> 
<dt><b>-s</b>, <b>--srk</b></dt> 
<dd>Change the authorization data for the TPM's Storage Root Key.</dd> 
<dt><b>-g</b>, <b>--original_password_unicode</b></dt> 
<dd>Use TSS UNICODE encoding for original password to comply with applications using TSS popup boxes</dd> 
<dt><b>-n</b>, <b>--new_password_unicode</b></dt> 
<dd>Use TSS UNICODE encoding for new password to comply with applications using TSS popup boxes</dd> 
<dt><b>-z</b>, <b>--well-known</b></dt> 
<dd>Change password to a new one when current owner password is a secret of all zeros (20 bytes of zeros). It must be specified which password (owner, SRK or both) to change</dd> 
<dt><b>-r</b>, <b>--set-well-known</b></dt> 
<dd>Change password to a secret of all zeros (20 bytes of zeros). It must be specified which password (owner, SRK or both) to change</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tpm_version/">tpm_version</a></b>(1), <b><a href="/docs/linux/man/8-tpm_takeownership/">tpm_takeownership</a></b>(8), <b><a href="/docs/linux/man/8-tcsd/">tcsd</a></b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
