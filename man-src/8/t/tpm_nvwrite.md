---
title: "tpm_nvwrite(8)"
name: "tpm_nvwrite"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_nvwrite/"
description: "tpm_nvwrite"
---

<p>tpm_nvwrite</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_nvwrite [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm_nvwrite</b> writes data to an NVRAM area. The user must provide the index of the NVRAM area as well as the data to write into the NVRAM area. Optionally an offset into the NVRAM area can be given where the writing of the data is to start. Similarly the use may provide the number of bytes to write into the NVRAM area. Some NVRAM areas only allow write sizes of zero, i.e., NVRAM area index 0. If the NVRAM area has permission bits set that require owner or NVRAM area authentication, then the password must be provided via the password option.</p>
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
<dd>Depending on what type of authentication is required for the NVRAM area, this must either be the NVRAM area or owner password. <p>A password may be directly provided for example by using '--password=password' or -ppassword. If no password is provided then the program will prompt the user for the password.</p> </dd> 
<dt><b>-i, --index</b> (optional parameter)</dt> 
<dd>The index of the NVRAM area. The parameter may either be a decimal number or a hexadecimal number starting with '0x'.</dd> 
<dt><b>-s, --size</b></dt> 
<dd>The number of bytes to write to the NVRAM area. This parameter may be used to truncating the data that are for example read from a file. The parameter may either be a decimal number or a hexadecimal number starting with '0x'.</dd> 
<dt><b>-n, --offset</b> (optional parameter)</dt> 
<dd>The offset into the NVRAM area where to start writing. The parameter may either be a decimal number or a hexadecimal number starting with '0x'.</dd> 
<dt><b>-f, --filename</b> (optional parameter)</dt> 
<dd>The name of a file from which to read data and copy them into the NVRAM area.</dd> 
<dt><b>-d, --data</b> (optional parameter)</dt> 
<dd>The data to write into the NVRAM area passed in the command line.</dd> 
<dt><b>-m, --fill-value</b> (optional parameter)</dt> 
<dd>The byte to fill the NVRAM area with.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tpm_nvdefine/">tpm_nvdefine</a></b>(8), <b><a href="/docs/linux/man/8-tpm_nvinfo/">tpm_nvinfo</a></b>(8), <b><a href="/docs/linux/man/8-tpm_nvread/">tpm_nvread</a></b>(8), <b><a href="/docs/linux/man/8-tpm_nvrelease/">tpm_nvrelease</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
