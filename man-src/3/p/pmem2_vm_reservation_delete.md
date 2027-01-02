---
title: "pmem2_vm_reservation_delete(3)"
name: "pmem2_vm_reservation_delete"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_vm_reservation_delete/"
description: "pmem2_vm_reservation_new(), pmem2_vm_reservation_delete() – creates or deletes an instance of virtual memory reservation"
---

<p><b>pmem2_vm_reservation_new</b>(), <b>pmem2_vm_reservation_delete</b>() - creates or deletes an instance of virtual memory reservation</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
struct pmem2_vm_reservation;
int pmem2_vm_reservation_new(struct pmem2_vm_reservation **rsv_ptr,
        void *addr, size_t size);
int pmem2_vm_reservation_delete(struct pmem2_vm_reservation **rsv_ptr);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_vm_reservation_new</b>() function creates a new blank mapping in the virtual address space of the calling process. Reservation serves as a placeholder of a given size on which sources can be mapped.</p>
<p>For the function to succeed, the <i>addr</i> must be either aligned to an appropriate allocation granularity or <b>NULL</b>, the size always has to be aligned to an appropriate OS allocation granularity.</p>
<p><b>libpmem2</b>(7) library chooses the largest page alignment for the reservation based on <i>size</i>. If the chosen alignment is different than the OS allocation granularity, then the underlying size of the reservation can be bigger than the value presented to the user. Largest page alignment functionality is limited to POSIX systems.</p>
<p>If the <b>pmem2_vm_reservation_new</b>() succeeds in creating a reservation, it instantiates a new <b>struct pmem2_vm_reservation</b> object describing the reservation. The pointer to this object is stored in the user-provided variable via the <i>rsv_ptr</i> pointer. If the function fails, an appropriate error value will be returned. For a list of possible return values please see RETURN VALUE</p>
<p>After instantiating an object via the <b>pmem2_vm_reservation_new</b>() function, it may be disposed of using the <b>pmem2_vm_reservation_delete</b>() function.</p>
<p>The <b>pmem2_vm_reservation_delete</b>() function destroys the object describing the reservation and unmaps virtual memory region the *struct pmem2_vm_reservation** had assigned during the initialization. For the delete function to succeed, it is required that the reservation passed via the <i>rsv_ptr</i> pointer does not contain any mappings.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_vm_reservation_new</b>() and <b>pmem2_vm_reservation_delete</b>() functions return 0 on success or a negative error code on failure.</p>
<p>The function returns 0 on success or a negative error code on failure.</p> <h2>ERRORS</h2>
<p>The <b>pmem2_vm_reservation_new</b>() function can fail with the following errors:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_ADDRESS_UNALIGNED</b> - argument <i>addr</i> is not aligned to the appropriate allocation granularity.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_MAPPING_EXISTS</b> - mapping already exists in the range (<i>addr</i>, <i>addr</i> + <i>size</i>).</dd>
</dl>
<p>It can also return <b>-EAGAIN</b>, <b>-ENOMEM</b> from the underlying <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) function and <b>-ENOMEM</b> in case of insufficient memory to allocate an instance of <i>struct</i> <i>pmem2_vm_reservation</i>.</p>
<p>The <b>pmem2_vm_reservation_delete</b>() function can fail with the following errors:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_RESERVATION_NOT_EMPTY</b> - reservation contains mappings.</dd>
</dl>
<p>It can also return errors from the underlying <b><a href="/docs/linux/man/2-munmap/">munmap</a></b>(2) function.</p> <h2>SEE ALSO</h2>
<p><b>pmem2_config_set_vm_reservation</b>(3), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
