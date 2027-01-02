---
title: "nozzle_close(3)"
name: "nozzle_close"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nozzle_close/"
description: "nozzle_close – deconfigure and destroy a nozzle device"
---

<p>nozzle_close – deconfigure and destroy a nozzle device</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libnozzle.h&gt;
int nozzle_close(
    nozzle_t  nozzle
);</code></pre><h2>DESCRIPTION</h2>
<p>nozzle_close</p>
<p>nozzle - pointer to the nozzle struct to destroy</p> <h2>RETURN VALUE</h2>
<p>0 on success -1 on error and errno is set.</p> <h2>SEE ALSO</h2>
<p><i>nozzle_set_mtu</i>(3), <i>nozzle_get_fd</i>(3), <i>nozzle_get_mtu</i>(3), <i>nozzle_reset_mtu</i>(3), <i>nozzle_set_up</i>(3), <i>nozzle_get_ips</i>(3), <i>nozzle_set_down</i>(3), <i>nozzle_reset_mac</i>(3), <i>nozzle_get_handle_by_name</i>(3), <i>nozzle_run_updown</i>(3), <i>nozzle_open</i>(3), <i>nozzle_del_ip</i>(3), <i>nozzle_get_mac</i>(3), <i>nozzle_set_mac</i>(3), <i>nozzle_get_name_by_handle</i>(3), <i>nozzle_add_ip</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Red Hat, Inc. All rights reserved.</p>
