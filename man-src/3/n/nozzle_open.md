---
title: "nozzle_open(3)"
name: "nozzle_open"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nozzle_open/"
description: "nozzle_open – create a new tap device on the system."
---

<p>nozzle_open – create a new tap device on the system.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libnozzle.h&gt;
nozzle_t nozzle_open(
    char         *devname,
    size_t        devname_size,
    const char   *updownpath
);</code></pre><h2>DESCRIPTION</h2>
<p>nozzle_open</p>
<p>devname - pointer to device name of at least size IFNAMSIZ. if the dev strlen is 0, then the system will assign a name automatically. if a string is specified, the system will try to create a device with the specified name. NOTE: on FreeBSD the tap device names can only be tapX where X is a number from 0 to 255. On Linux such limitation does not apply. The name must be unique to the system. If an interface with the same name is already configured on the system, an error will be returned.</p>
<p>devname_size - length of the buffer provided in dev (has to be at least IFNAMSIZ).</p>
<p>updownpath - nozzle supports the typical filesystem structure to execute actions for: down.d post-down.d pre-up.d up.d in the form of: updownpath/&lt;action&gt;/&lt;interface_name&gt; updownpath specifies where to find those directories on the filesystem and it must be an absolute path.</p> <h2>RETURN VALUE</h2>
<p>nozzle_open returns a pointer to a nozzle struct on success NULL on error and errno is set.</p> <h2>SEE ALSO</h2>
<p><i>nozzle_close</i>(3), <i>nozzle_set_mtu</i>(3), <i>nozzle_get_fd</i>(3), <i>nozzle_get_mtu</i>(3), <i>nozzle_reset_mtu</i>(3), <i>nozzle_set_up</i>(3), <i>nozzle_get_ips</i>(3), <i>nozzle_set_down</i>(3), <i>nozzle_reset_mac</i>(3), <i>nozzle_get_handle_by_name</i>(3), <i>nozzle_run_updown</i>(3), <i>nozzle_del_ip</i>(3), <i>nozzle_get_mac</i>(3), <i>nozzle_set_mac</i>(3), <i>nozzle_get_name_by_handle</i>(3), <i>nozzle_add_ip</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Red Hat, Inc. All rights reserved.</p>
