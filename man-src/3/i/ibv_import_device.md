---
title: "ibv_import_device(3)"
name: "ibv_import_device"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_import_device/"
description: "ibv_import_device – import a device from a given command FD"
---

<p>ibv_import_device – import a device from a given command FD</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
<b>struct</b> ibv_context *ibv_import_device(int cmd_fd);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_import_device()</b> returns an <i>ibv_context</i> pointer that is associated with the given <i>cmd_fd</i>.</p>
<p>The <i>cmd_fd</i> is obtained from the ibv_context cmd_fd member, which must be dup’d (eg by dup(), SCM_RIGHTS, etc) before being passed to ibv_import_device().</p>
<p>Once the <i>ibv_context</i> usage has been ended <i>ibv_close_device()</i> should be called. This call may cleanup whatever is needed/opposite of the import including closing the command FD.</p> <h2>RETURN VALUE</h2>
<p><b>ibv_import_device()</b> returns a pointer to the allocated RDMA context, or NULL if the request fails.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_open_device/">ibv_open_device</a></b>(3), <b><a href="/docs/linux/man/3-ibv_close_device/">ibv_close_device</a></b>(3),</p> <h2>AUTHOR</h2>
<p>Yishai Hadas <a href="mailto:yishaih@mellanox.com">yishaih@mellanox.com</a></p>
