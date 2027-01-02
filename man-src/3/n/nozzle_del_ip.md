---
title: "nozzle_del_ip(3)"
name: "nozzle_del_ip"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nozzle_del_ip/"
description: "nozzle_del_ip – equivalent of ip addr del or ifconfig del <ipaddress/prefix>"
---

<p>nozzle_del_ip – equivalent of ip addr del or ifconfig del &lt;ipaddress/prefix&gt;</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libnozzle.h&gt;
int nozzle_del_ip(
    nozzle_t      nozzle,
    const char   *ipaddr,
    const char   *prefix
);</code></pre><h2>DESCRIPTION</h2>
<p>nozzle_del_ip</p>
<p>nozzle - pointer to the nozzle struct</p>
<p>ipaddr - string containing either an IPv4 or an IPv6 address.</p>
<p>prefix - 24, 64 or any valid network prefix for the requested address.</p> <h2>RETURN VALUE</h2>
<p>0 on success -1 on error and errno is set.</p> <h2>SEE ALSO</h2>
<p><i>nozzle_close</i>(3), <i>nozzle_set_mtu</i>(3), <i>nozzle_get_fd</i>(3), <i>nozzle_get_mtu</i>(3), <i>nozzle_reset_mtu</i>(3), <i>nozzle_set_up</i>(3), <i>nozzle_get_ips</i>(3), <i>nozzle_set_down</i>(3), <i>nozzle_reset_mac</i>(3), <i>nozzle_get_handle_by_name</i>(3), <i>nozzle_run_updown</i>(3), <i>nozzle_open</i>(3), <i>nozzle_get_mac</i>(3), <i>nozzle_set_mac</i>(3), <i>nozzle_get_name_by_handle</i>(3), <i>nozzle_add_ip</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Red Hat, Inc. All rights reserved.</p>
