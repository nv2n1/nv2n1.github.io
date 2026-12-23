---
title: "proc_sys(5)"
name: "proc_sys"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_sys/"
description: "/proc/sys/ – system information, and sysctl pseudo-filesystem"
---

<p>/proc/sys/ – system information, and sysctl pseudo-filesystem</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/sys/</i></dt> 
<dd>This directory (present since Linux 1.3.57) contains a number of files and subdirectories corresponding to kernel variables. These variables can be read and in some cases modified using the <i>/proc</i> filesystem, and the (deprecated) <b><a href="/docs/linux/man/2-sysctl/">sysctl</a></b>(2) system call.</dd>
<dd>String values may be terminated by either '\0' or '\n'.</dd> 
 
<dd>Integer and long values may be written either in decimal or in hexadecimal notation (e.g., 0x3FFF). When writing multiple integer or long values, these may be separated by any of the following whitespace characters: ' ', '\t', or '\n'. Using other separators leads to the error <b>EINVAL</b>.</dd> 
 
<dd>See also:</dd></dl> <dl> 
<dt><b>proc_sys_abi</b>(5)</dt> 
 
<dt><b>proc_sys_debug</b>(5)</dt> 
 
<dt><b>proc_sys_dev</b>(5)</dt> 
 
<dt><b>proc_sys_fs</b>(5)</dt> 
 
<dt><b>proc_sys_kernel</b>(5)</dt> 
 
<dt><b>proc_sys_net</b>(5)</dt> 
 
<dt><b>proc_sys_net_ipv4</b>(5)</dt> 
 
<dt><b>proc_sys_proc</b>(5)</dt> 
 
<dt><b>proc_sys_sunrpc</b>(5)</dt> 
 
<dt><b>proc_sys_user</b>(5)</dt> 
 
<dt><b>proc_sys_vm</b>(5)</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
