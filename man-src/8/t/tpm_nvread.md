---
title: "tpm_nvread(8)"
name: "tpm_nvread"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_nvread/"
description: "tpm_nvread"
---

<p>tpm_nvread</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_nvread [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm_nvread</b> reads data from an NVRAM area and either displays them or writes them into a file. The user must provide the index of the NVRAM area. If the user provided the number of bytes to read then this will be the maximum number of bytes that will be read from the NVRAM area, otherwise the whole NVRAM area will be read. Some NVRAM areas only allow read sizes of zero, i.e., NVRAM area with index 0. Optionally an offset into the NVRAM area can be given where the reading of the data is to start. If the NVRAM area has permission bits set that require owner or NVRAM area authentication, then the password must be provided via the password option.</p>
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
<dt><b>-z, --well-known</b></dt> 
<dd>Use a secret of all zeros (20 bytes of zeros) as either the NVRAM area or owner secret.</dd> 
<dt><b>-p, --password</b></dt> 
<dd>Depending on what type of authentication is required for the NVRAM area, this must either be the NVRAM area or owner password. <p>A password may be directly provided for example by using '--password=password' or '-ppassword'. If no password is provided then the program will prompt the user for the password.</p> </dd> 
<dt><b>-i, --index</b></dt> 
<dd>The index of the NVRAM area. The parameter may either be a decimal number or a hexadecimal number starting with '0x'.</dd> 
<dt><b>-s, --size</b></dt> 
<dd>The number of bytes to read from the NVRAM area. The parameter may either be a decimal number or a hexadecimal number starting with '0x'.</dd> 
<dt><b>-n, --offset</b> (optional parameter)</dt> 
<dd>The offset into the NVRAM area from where to start reading. The parameter may either be a decimal number or a hexadecimal number starting with '0x'.</dd> 
<dt><b>-f, --filename</b> (optional parameter)</dt> 
<dd>The name of a file the read data will be written into. If no filename is given the data will be printed to stdout.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tpm_nvdefine/">tpm_nvdefine</a></b>(8), <b><a href="/docs/linux/man/8-tpm_nvinfo/">tpm_nvinfo</a></b>(8), <b><a href="/docs/linux/man/8-tpm_nvrelease/">tpm_nvrelease</a></b>(8), <b><a href="/docs/linux/man/8-tpm_nvwrite/">tpm_nvwrite</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
