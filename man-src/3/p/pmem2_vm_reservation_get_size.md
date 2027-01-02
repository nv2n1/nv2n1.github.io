---
title: "pmem2_vm_reservation_get_size(3)"
name: "pmem2_vm_reservation_get_size"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_vm_reservation_get_size/"
description: "pmem2_vm_reservation_get_size() – reads virtual memory reservation size"
---

<p><b>pmem2_vm_reservation_get_size</b>() - reads virtual memory reservation size</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
size_t pmem2_vm_reservation_get_size(struct pmem2_vm_reservation *rsv);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_vm_reservation_get_size</b>() function reads size of the created virtual memory reservation. The <i>rsv</i> parameter points to the structure describing virtual memory reservation created using the <b>pmem2_vm_reservation_new</b>(3) function.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_vm_reservation_get_size</b>() function returns a size of the virtual reservation area.</p> <h2>SEE ALSO</h2>
<p><b>pmem2_vm_reservation_new</b>(3), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
