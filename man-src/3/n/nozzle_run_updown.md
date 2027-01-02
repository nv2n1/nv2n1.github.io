---
title: "nozzle_run_updown(3)"
name: "nozzle_run_updown"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nozzle_run_updown/"
description: "nozzle_run_updown – execute updown commands associated with a nozzle device."
---

<p>nozzle_run_updown – execute updown commands associated with a nozzle device.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libnozzle.h&gt;
int nozzle_run_updown(
    const nozzle_t  nozzle,
    uint8_t         action,
    char          **exec_string
);</code></pre><h2>DESCRIPTION</h2>
<p>nozzle_run_updown</p>
<p>nozzle - pointer to the nozzle struct</p>
<p>action - pre-up.d / up.d / down.d / post-down.d (see defines above)</p>
<p>exec_string - pointers to string to record executing action stdout/stderr. The string is malloc'ed, the caller needs to free the buffer. If the script generates no output this string might be NULL.</p>
<p>It is the application responsibility to call helper scripts before or after creating/destroying interfaces or IP addresses.</p> <h2>RETURN VALUE</h2>
<p>0 on success -1 on error and errno is set (sanity checks and internal calls. -2 on error from executing the shell scripts, and no errno is set.</p> <h2>SEE ALSO</h2>
<p><i>nozzle_close</i>(3), <i>nozzle_set_mtu</i>(3), <i>nozzle_get_fd</i>(3), <i>nozzle_get_mtu</i>(3), <i>nozzle_reset_mtu</i>(3), <i>nozzle_set_up</i>(3), <i>nozzle_get_ips</i>(3), <i>nozzle_set_down</i>(3), <i>nozzle_reset_mac</i>(3), <i>nozzle_get_handle_by_name</i>(3), <i>nozzle_open</i>(3), <i>nozzle_del_ip</i>(3), <i>nozzle_get_mac</i>(3), <i>nozzle_set_mac</i>(3), <i>nozzle_get_name_by_handle</i>(3), <i>nozzle_add_ip</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Red Hat, Inc. All rights reserved.</p>
