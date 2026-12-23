---
title: "proc_pid_pagemap(5)"
name: "proc_pid_pagemap"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_pagemap/"
description: "/proc/pid/pagemap – mapping of virtual pages"
---

<p>/proc/pid/pagemap – mapping of virtual pages</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/pagemap</i> (since Linux 2.6.25)</dt> 
<dd>This file shows the mapping of each of the process's virtual pages into physical page frames or swap area. It contains one 64-bit value for each virtual page, with the bits set as follows:</dd>
</dl> <dl> 
<dt>63</dt> 
<dd>If set, the page is present in RAM.</dd> 
<dt>62</dt> 
<dd>If set, the page is in swap space</dd> 
<dt>61 (since Linux 3.5)</dt> 
<dd>The page is a file-mapped page or a shared anonymous page.</dd> 
<dt>60–58 (since Linux 3.11)</dt> 
<dd>Zero</dd> 
<dt>57 (since Linux 5.14)</dt> 
<dd>If set, the page is write-protected through <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2).</dd> 
<dt>56 (since Linux 4.2)</dt> 
<dd>The page is exclusively mapped.</dd> 
<dt>55 (since Linux 3.11)</dt> 
<dd>PTE is soft-dirty (see the kernel source file <i>Documentation/admin-guide/mm/soft-dirty.rst</i>).</dd> 
<dt>54–0</dt> 
<dd>If the page is present in RAM (bit 63), then these bits provide the page frame number, which can be used to index <i>/proc/kpageflags</i> and <i>/proc/kpagecount</i>. If the page is present in swap (bit 62), then bits 4–0 give the swap type, and bits 54–5 encode the swap offset.</dd>
<dd>Before Linux 3.11, bits 60–55 were used to encode the base-2 log of the page size.</dd> 
 
<dd>To employ <i>/proc/</i>pid<i>/pagemap</i> efficiently, use <i>/proc/</i>pid<i>/maps</i> to determine which areas of memory are actually mapped and seek to skip over unmapped regions.</dd> 
 
<dd>The <i>/proc/</i>pid<i>/pagemap</i> file is present only if the <b>CONFIG_PROC_PAGE_MONITOR</b> kernel configuration option is enabled.</dd> 
 
<dd>Permission to access this file is governed by a ptrace access mode <b>PTRACE_MODE_READ_FSCREDS</b> check; see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2).</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
