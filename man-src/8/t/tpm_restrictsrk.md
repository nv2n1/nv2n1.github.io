---
title: "tpm_restrictsrk(8)"
name: "tpm_restrictsrk"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_restrictsrk/"
description: "tpm_restrictsrk – restrict the ability to access the Storage Root Key"
---

<p><br/>
TPM Management - tpm_restrictsrk
</p><h2>NAME</h2>
<p>tpm_restrictsrk - restrict the ability to access the Storage Root Key</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_restrictsrk [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm_restrictsrk</b> reports the status of who can access the Storage Root Key. This is the default behavior and also available with the <b>--status</b> option. This operation will be in effect until the owner is cleared and prompts for the owner passord. With the <b>--restrict</b> option, the ability to access the Storage Root Key is resticted to the owner. The command prompts for the owner password to complete the operation. The <b>--allow</b> and <b>--restrict</b> options are mutually exclusive and the last one on the command line will be carried out.</p>

<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display command usage info.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display command version info.</dd> 
<dt><b>-l</b>, <b>--log</b> [none|error|info|debug]</dt> 
<dd>Set logging level.</dd> 
<dt><b>-u</b>, <b>--unicode</b></dt> 
<dd>Use TSS UNICODE encoding for passwords to comply with applications using TSS popup boxes</dd> 
<dt><b>-a</b>, <b>--allow</b></dt> 
<dd>Allow SRK read access using SRK auth</dd> 
<dt><b>-s</b>, <b>--status</b></dt> 
<dd>Display the status of who can access the Storage Root Key</dd> 
<dt><b>-r</b>, <b>--restrict</b></dt> 
<dd>Restrict SRK read to owner only</dd> 
<dt><b>-z</b>, <b>--well-known</b></dt> 
<dd>Authenticate using 20 bytes of zeros as owner password (the default TSS Well Known Secret), instead of prompting for an owner password.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tpm_version/">tpm_version</a></b>(1), <b><a href="/docs/linux/man/8-tpm_takeownership/">tpm_takeownership</a></b>(8), <b><a href="/docs/linux/man/8-tcsd/">tcsd</a></b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
