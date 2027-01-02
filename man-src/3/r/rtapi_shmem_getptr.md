---
title: "rtapi_shmem_getptr(3)"
name: "rtapi_shmem_getptr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_shmem_getptr/"
description: "rtapi_shmem – Functions for managing shared memory blocks"
---

<p>rtapi_shmem – Functions for managing shared memory blocks</p>
 <h2>SYNTAX</h2>
<p> <br/> int rtapi_shmem_new(int <i>key</i>, int <i>module_id</i>, unsigned long int <i>size</i>)</p>

<p> <br/> int rtapi_shmem_delete(int <i>shmem_id</i>, int <i>module_id</i>)</p>

<p> <br/> int rtapi_shmem_getptr(int <i>shmem_id</i>, void ** <i>ptr</i>)</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>key</i><b></b></dt> 
<dd>Identifies the memory block. Key must be nonzero. All modules wishing to use the same memory must use the same key.  </dd> 
<dt><i>module_id</i><b></b></dt> 
<dd>Module identifier returned by a prior call to <b>rtapi_init</b>.  </dd> 
<dt><i>size</i><b></b></dt> 
<dd>The desired size of the shared memory block, in bytes  </dd> 
<dt><i>ptr</i><b></b></dt> 
<dd>The pointer to the shared memory block. Note that the block may be mapped at a different address for different modules.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>rtapi_shmem_new</b> allocates a block of shared memory. <i>key</i> identifies the memory block, and must be non-zero. All modules wishing to access the same memory must use the same key. <i>module_id</i> is the ID of the module that is making the call (see rtapi_init). The block will be at least <i>size</i> bytes, and may be rounded up. Allocating many small blocks may be very wasteful. When a particular block is allocated for the first time, the contents are zeroed. Subsequent allocations of the same block by other modules or processes will not touch the contents of the block. Applications can use those bytes to see if they need to initialize the block, or if another module already did so. On success, it returns a positive integer ID, which is used for all subsequent calls dealing with the block. On failure it returns a negative error code.</p>
<p><b>rtapi_shmem_delete</b> frees the shared memory block associated with <i>shmem_id</i>. <i>module_id</i> is the ID of the calling module. Returns a status code.</p>
<p><b>rtapi_shmem_getptr</b> sets <i>*ptr</i> to point to shared memory block associated with <i>shmem_id</i>.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p><b>rtapi_shmem_getptr</b> may be called from non-realtime code, init/cleanup code, or realtime tasks.</p>
<p><b>rtapi_shmem_new</b> and <b>rtapi_shmem_dete</b> may not be called from realtime tasks.</p>
