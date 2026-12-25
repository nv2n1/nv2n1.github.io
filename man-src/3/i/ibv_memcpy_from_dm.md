---

title: "ibv_memcpy_from_dm(3)"
name: "ibv_memcpy_from_dm"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_memcpy_from_dm/"
description: "ibv_alloc_dm, ibv_free_dm, ibv_memcpy_to/from_dm – allocate or free a device memory buffer (DMs) and perform memory copy to or from it"
---

<p>ibv_alloc_dm, ibv_free_dm, ibv_memcpy_to/from_dm – allocate or free a device memory buffer (DMs) and perform memory copy to or from it</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/verbs.h&gt;
struct ibv_dm *ibv_alloc_dm(struct ibv_context *context,
                            struct ibv_alloc_dm_attr *attr);
int ibv_free_dm(struct ibv_dm *dm);</code></pre><h2>DESCRIPTION</h2>
<p><b>ibv_alloc_dm()</b> allocates a device memory buffer for the RDMA device context <i>context.</i> The argument <i>attr</i> is a pointer to an ibv_alloc_dm_attr struct, as defined in &lt;infiniband/verbs.h&gt;.</p>
<p><b>ibv_free_dm()</b> free the device memory buffer <i>dm.</i></p>

<pre>struct ibv_alloc_dm_attr {
size_t length;			/* Length of desired device memory buffer */
uint32_t log_align_req;		/* Log base 2 of address alignment requirement */
uint32_t comp_mask;		/* Compatibility mask that defines which of the following variables are valid */
};
Address alignment may be required in cases where RDMA atomic operations will be performed using the device memory.</pre>
<pre>In such cases, the user may specify the device memory start address alignment using the log_align_req parameter</pre>
<pre>in the allocation attributes struct.</pre> <h2>Accessing an allocated device memory</h2>
<pre>In order to perform a write/read memory access to an allocated device memory, a user could use the ibv_memcpy_to_dm
and ibv_memcpy_from_dm calls respectively.

<b>int ibv_memcpy_to_dm(struct ibv_dm </b><i>*dm</i><b>, uint64_t </b><i>dm_offset</i><b>,</b>
<b>                     void </b><i>*host_addr</i><b>, size_t </b><i>length</i><b>);</b>

<b>int ibv_memcpy_from_dm(void </b><i>*host_addr</i><b>, struct ibv_dm </b><i>*dm</i><b>,</b>
<b>			    uint64_t </b><i>dm_offset</i><b>, size_t </b><i>length</i><b>);</b>

<i>dm_offest</i>
is the byte offset from the beginning of the allocated device memory buffer to access.

<i>host_addr</i>
is the host memory buffer address to access.

<i>length</i>
is the copy length in bytes.

</pre> <h2>Device memory registration</h2>
<pre>User may register the allocated device memory as a memory region and use the lkey/rkey inside sge when posting receive
or sending work request. This type of MR is defined as zero based and therefore any reference to it (specifically in sge)
is done with a byte offset from the beginning of the region.

This type of registration is done using ibv_reg_dm_mr.

<b>struct ibv_mr* ibv_reg_dm_mr(struct ibv_pd </b><i>*pd</i><b>, struct ibv_dm </b><i>*dm</i><b>, uint64_t </b><i>dm_offset</i><b>,</b>
<b>                  size_t </b><i>length</i><b>, uint32_t </b><i>access</i><b>);</b>

<i>pd</i>
the associated pd for this registration.

<i>dm</i>
the associated dm for this registration.

<i>dm_offest</i>
is the byte offset from the beginning of the allocated device memory buffer to register.

<i>length</i>
the memory length to register.

<i>access</i>
mr access flags (Use enum ibv_access_flags). For this type of registration, user must set the IBV_ACCESS_ZERO_BASED
flag.
</pre> <h2>RETURN VALUE</h2>
<p><b>ibv_alloc_dm()</b> returns a pointer to an ibv_dm struct or NULL if the request fails. The output dm contains the handle which could be used by user to import this device memory.</p>
<p><b>ibv_free_dm()</b> returns 0 on success, or the value of errno on failure (which indicates the failure reason).</p>
<p><b>ibv_reg_dm_mr()</b> returns a pointer to an ibv_mr struct on success or NULL if request fails.</p>
<p><b>ibv_memcpy_to_dm()/ibv_memcpy_from_dm()</b> returns 0 on success or the failure reason value on failure.</p> <h2>NOTES</h2>
<p><b>ibv_alloc_dm()</b> may fail if device has no more free device memory left, where the maximum amount of allocated memory is provided by the <i>max_dm_size attribute in</i> <i>ibv_device_attr_ex struct.</i> <b>ibv_free_dm()</b> may fail if any other resources (such as an MR) is still associated with the DM being freed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_query_device_ex/">ibv_query_device_ex</a></b>(3),</p> <h2>AUTHORS</h2>
<dl> 
<dt>Ariel Levkovich &lt;lariel@mellanox.com&gt;</dt> 

</dl>
