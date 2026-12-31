---
title: "tpm_nvdefine(8)"
name: "tpm_nvdefine"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_nvdefine/"
description: "tpm_nvdefine"
---

<p>tpm_nvdefine</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_nvdefine [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm_nvdefine</b> defines a new NVRAM area at the given index and of given size. The user has to provide the permissions that control access to the NVRAM area.</p>
<p>Owner authentication is necessary once the NVRAM area 0xFFFFFFFF has been defined. The owner password may be provided on the command line using the owner password option.</p>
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
<dt><b>-z, --data-well-known</b></dt> 
<dd>Use a secret of all zeros (20 bytes of zeros) as the NVRAM area's secret.</dd> 
<dt><b>-o, --pwdo</b> (optional parameter)</dt> 
<dd>The owner password. <p>A password may be directly provided for example by using '--pwdo=password' or '-opassword'. If no password is provided with this option then the program will prompt the user for the password.</p> </dd> 
<dt><b>-a, --pwda</b> (optional parameter)</dt> 
<dd>The NVRAM area password. <p>A password may be directly provided for example by using '--pwda=password' or '-apassword'. If no password is provided with this option then the program will prompt the user for the password.</p> </dd> 
<dt><b>-i, --index</b></dt> 
<dd>The index of the NVRAM area. The parameter must either be a decimal number or a hexadecimal number starting with '0x'. <p>To select the NVRAM area with index 0x100, the command line parameter should be '-i 0x100' or '--index 0x100'.</p> </dd> 
<dt><b>-s, --size</b></dt> 
<dd>The size of the NVRAM area. The parameter must either be a decimal number or a hexadecimal number starting with '0x'.</dd> 
<dt><b>-r, --rpcsr</b></dt> 
<dd>PCRs to seal the NVRAM area to for reading (use multiple times)</dd> 
<dt><b>-w, --wpcrs</b></dt> 
<dd>PCRs to seal the NVRAM area to for writing (use multiple times)</dd> 
<dt><b>-f, --filename</b></dt> 
<dd>File containing PCR info for the NVRAM area.</dd> 
<dt><b>-p, --permissions</b></dt> 
<dd>The access permissions associated with the NVRAM area. The parameter must either be a decimal number or a hexadecimal number staring with '0x'. It is possible to logically 'or' numbers or strings. The following strings are supported:</dd>
</dl> <dl> 
<dt><b>AUTHREAD</b></dt> 
<dd>Reading requires NVRAM area authorization.</dd> 
<dt><b>AUTHWRITE</b></dt> 
<dd>Writing requires NVRAM area authorization.</dd> 
<dt><b>PPREAD</b></dt> 
<dd>Reading requires physical presence.</dd> 
<dt><b>PPWRITE</b></dt> 
<dd>Writing requires physical presence.</dd> 
<dt><b>OWNERREAD</b></dt> 
<dd>Reading requires owner authorization.</dd> 
<dt><b>OWNERWRITE</b></dt> 
<dd>Writing requires owner authorization.</dd> 
<dt><b>GLOBALLOCK</b></dt> 
<dd>A write to index 0 locks the NVRAM area until the next TPM_Startup(ST_CLEAR)</dd> 
<dt><b>READ_STCLEAR</b></dt> 
<dd>A read with size 0 on the same index prevents further reading until the next TPM_Startup(ST_CLEAR)</dd> 
<dt><b>WRITE_STCLEAR</b></dt> 
<dd>A write with size 0 to the same index prevents further writing until the next TPM_Startup(ST_CLEAR)</dd> 
<dt><b>WRITEDEFINE</b></dt> 
<dd>A write with size 0 to the same index locks the NVRAM area permanently</dd> 
<dt><b>WRITEALL</b></dt> 
<dd>The value must be written in a single operation</dd>
</dl> <p>An example of a permission parameter is:</p>
<p>--permissions=&quot;OWNERREAD|OWNERWRITE&quot;</p> <dl> 
<dt><b></b></dt> 

</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tpm_nvread/">tpm_nvread</a></b>(8), <b><a href="/docs/linux/man/8-tpm_nvwrite/">tpm_nvwrite</a></b>(8), <b><a href="/docs/linux/man/8-tpm_nvrelease/">tpm_nvrelease</a></b>(8), <b><a href="/docs/linux/man/8-tpm_nvinfo/">tpm_nvinfo</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
