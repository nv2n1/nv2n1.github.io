---
title: "pmem2_config_set_vm_reservation(3)"
name: "pmem2_config_set_vm_reservation"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_config_set_vm_reservation/"
description: "pmem2_config_set_vm_reservation() – sets the pmem2_vm_reservation structure basing on the values in the pmem2_config structure"
---

<p><b>pmem2_config_set_vm_reservation</b>() - sets the pmem2_vm_reservation structure basing on the values in the pmem2_config structure</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
struct pmem2_config;
struct pmem2_vm_reservation;
int pmem2_config_set_vm_reservation(struct pmem2_config *config,
        struct pmem2_vm_reservation *rsv, size_t rsv_offset);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_config_set_vm_reservation</b>() function sets the virtual memory reservation and an offset to be used during a mapping. <i>rsv</i> should be already initialized. Please see <b>pmem2_vm_reservation_new</b>(3) for details. <i>rsv_offset</i> marks the offset in the reservation for the mapping.</p> <h2>RETURN VALUE</h2>
<p><b>pmem2_config_set_vm_reservation</b>() function always returns 0.</p> <h2>SEE ALSO</h2>
<p><b>pmem2_vm_reservation_new</b>(3), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
