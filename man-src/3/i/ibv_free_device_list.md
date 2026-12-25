---

title: "ibv_free_device_list(3)"
name: "ibv_free_device_list"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_free_device_list/"
description: "ibv_get_device_list, ibv_free_device_list – get and release list of available RDMA devices"
---

<p>ibv_get_device_list, ibv_free_device_list – get and release list of available RDMA devices</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
<b>struct</b> ibv_device **ibv_get_device_list(int *num_devices);
void ibv_free_device_list(<b>struct</b> ibv_device **list);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_get_device_list()</b> returns a NULL-terminated array of RDMA devices currently available. The argument <i>num_devices</i> is optional; if not NULL, it is set to the number of devices returned in the array.</p>
<p><b>ibv_free_device_list()</b> frees the array of devices <i>list</i> returned by <b>ibv_get_device_list()</b>.</p> <h2>RETURN VALUE</h2>
<p><b>ibv_get_device_list()</b> returns the array of available RDMA devices, or sets <i>errno</i> and returns NULL if the request fails. If no devices are found then <i>num_devices</i> is set to 0, and non-NULL is returned.</p>
<p><b>ibv_free_device_list()</b> returns no value.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EPERM</b></dt> 
<dd>Permission denied.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>No kernel support for RDMA.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to complete the operation.</dd>
</dl> <h2>NOTES</h2>
<p>Client code should open all the devices it intends to use with <b>ibv_open_device()</b> before calling <b>ibv_free_device_list()</b>. Once it frees the array with <b>ibv_free_device_list()</b>, it will be able to use only the open devices; pointers to unopened devices will no longer be valid.</p>
<p>Setting the environment variable <b>IBV_SHOW_WARNINGS</b> will cause warnings to be emitted to stderr if a kernel verbs device is discovered, but no corresponding userspace driver can be found for it.</p> <h2>STATIC LINKING</h2>
<p>If <b>libibverbs</b> is statically linked to the application then all provider drivers must also be statically linked. The library will not load dynamic providers when static linking is used.</p>
<p>To link the providers set the <b>RDMA_STATIC_PROVIDERS</b> define to the comma separated list of desired providers when compiling the application. The special keyword `all' will statically link all supported <b>libibverbs</b> providers.</p>
<p>This is intended to be used along with <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a>(1)</b> to setup the proper flags for <b>libibverbs</b> linking.</p>
<p>If this is not done then <b>ibv_get_device_list</b> will always return an empty list.</p>
<p>Using only dynamic linking for <b>libibverbs</b> applications is strongly recommended.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_fork_init/">ibv_fork_init</a></b>(3), <b><a href="/docs/linux/man/3-ibv_get_device_guid/">ibv_get_device_guid</a></b>(3), <b><a href="/docs/linux/man/3-ibv_get_device_name/">ibv_get_device_name</a></b>(3), <b>ibv_get_device_index</b>(3), <b><a href="/docs/linux/man/3-ibv_open_device/">ibv_open_device</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Dotan Barak <a href="mailto:dotanba@gmail.com">dotanba@gmail.com</a></p>
