---
title: "tpm_nvrelease(8)"
name: "tpm_nvrelease"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_nvrelease/"
description: "tpm_nvrelease"
---

<p>tpm_nvrelease</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_nvrelease [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm_nvrelease</b> releases an NVRAM area. The user must provide the index of the NVRAM area. If owner authentication is required then the user must provide the owner password.</p>
<p>Note that some areas cannot be released since they are permanent. Others can be release only after a reboot of the system.</p>
<p>The following options are supported:</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display command usage info.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Display command version info.</dd> 
<dt><b>-l, --log [none|error|info|debug]</b></dt> 
<dd>Set logging level.</dd> 
<dt><b>-u, --unicode</b></dt> 
<dd>Use TSS UNICODE encoding for passwords to comply with applications using TSS popup boxes</dd> 
<dt><b>-y, --owner-well-known</b></dt> 
<dd>Use a secret of all zeros (20 bytes of zeros) as the owner's secret.</dd> 
<dt><b>-o, --pwdo</b></dt> 
<dd>The owner password. <p>A password may be directly provided for example by using '--pwdo=password' or '-opassword'. If no password is provided with this option then the program will prompt the user for the password.</p> </dd> 
<dt><b>-i, --index</b></dt> 
<dd>The index of the NVRAM area that is to be released. The parameter may either be a decimal number or a hexadecimal number starting with '0x'.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tpm_nvdefine/">tpm_nvdefine</a></b>(8), <b><a href="/docs/linux/man/8-tpm_nvinfo/">tpm_nvinfo</a></b>(8), <b><a href="/docs/linux/man/8-tpm_nvread/">tpm_nvread</a></b>(8), <b><a href="/docs/linux/man/8-tpm_nvwrite/">tpm_nvwrite</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
