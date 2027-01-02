---
title: "pmem2_vm_reservation_extend(3)"
name: "pmem2_vm_reservation_extend"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_vm_reservation_extend/"
description: "pmem2_vm_reservation_extend(), pmem2_vm_reservation_shrink() – extends and shrinks existing virtual memory reservation"
---

<p><b>pmem2_vm_reservation_extend</b>(), <b>pmem2_vm_reservation_shrink</b>() - extends and shrinks existing virtual memory reservation</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
struct pmem2_vm_reservation;
int pmem2_vm_reservation_extend(struct pmem2_vm_reservation *rsv, size_t size);
int pmem2_vm_reservation_shrink(struct pmem2_vm_reservation *rsv, size_t offset,
        size_t size);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_vm_reservation_extend</b>() function extends an existing virtual memory reservation by the given <i>size</i>. For the function to succeed the size has to be aligned to an appropriate allocation granularity.</p>
<p>If the <b>pmem2_vm_reservation_extend</b>() succeeds in extending a reservation, it provides placeholder virtual memory range that starts from an address at the end of the old reservation. Mappings made to the reservation before extending are preserved.</p>
<p>The <b>pmem2_vm_reservation_shrink</b>() function shrinks the reservation by a region specified by <i>offset</i> into the reservation and the <i>size</i>. For the function to succeed the <i>size</i> and <i>offset</i> variables have to be aligned to an appropriate allocation granularity. The region formed by <i>offset</i> and <i>size</i> has to belong to the reservation, be empty and it needs to cover the beginning or the end of the reservation. Shrinking reservation from the middle or shrinking the whole reservation is not supported.</p>
<p>If the <b>pmem2_vm_reservation_shrink</b>() succeeds in shrinking a reservation, it releases placeholder virtual memory range that was designated by <i>offset</i> and <i>size</i> variables. Mappings made to the reservation before shrinking are preserved.</p>
<p>If either of those functions fails, reservation will be left as it was and appropriate error value will be returned.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_vm_reservation_extend</b>() and <b>pmem2_vm_reservation_shrink</b>() functions return 0 on success or a negative error code on failure.</p> <h2>ERRORS</h2>
<p>The <b>pmem2_vm_reservation_extend</b>() function can fail with the following errors:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_MAPPING_EXISTS</b> - the range that the reservation would be extended by is already occupied by an existing mapping.</dd>
</dl>
<p>It can also return <b>-EAGAIN</b>, <b>-ENOMEM</b> from the underlying <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) function.</p>
<p>The <b>pmem2_vm_reservation_shrink</b>() function can fail with the following errors:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_OFFSET_UNALIGNED</b> - provided offset isn’t aligned to an appropriate allocation granularity.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_LENGTH_UNALIGNED</b> - provided size isn’t aligned to an appropriate allocation granularity.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_OFFSET_OUT_OF_RANGE</b> - provided offset is out of reservation range available to be shrunk.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_LENGTH_OUT_OF_RANGE</b> - provided size is out of reservation range available to be shrunk.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_NOSUPP</b> - interval designated by <i>offset</i> and <i>size</i> variables covers only the middle or the whole reservation range.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_VM_RESERVATION_NOT_EMPTY</b> - interval designated by <i>offset</i> and <i>size</i> variable is not empty.</dd>
</dl>
<p>It can also return <b>-EAGAIN</b> and <b>-ENOMEM</b> from the underlying <b><a href="/docs/linux/man/2-munmap/">munmap</a></b>(2) function.</p> <h2>SEE ALSO</h2>
<p><b>pmem2_vm_reservation_new</b>(3), <b>pmem2_config_set_vm_reservation</b>(3), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
