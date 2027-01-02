---
title: "nozzle_get_ips(3)"
name: "nozzle_get_ips"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nozzle_get_ips/"
description: "nozzle_get_ips – retrieve the list of all configured ips for a given interface"
---

<p>nozzle_get_ips – retrieve the list of all configured ips for a given interface</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libnozzle.h&gt;
int nozzle_get_ips(
    const nozzle_t       nozzle,
    struct nozzle_ip   **nozzle_ip
);</code></pre><h2>DESCRIPTION</h2>
<p>nozzle_get_ips</p>
<p>nozzle - pointer to the nozzle struct</p>
<p>nozzle_ip - pointer to the head of a list of nozzle_ip structs. The last IP will have next = NULL. nozzle_ip can be NULL if there are no IP addresses associated with this nozzle device. <b>DO NOT</b> free those structs as they are used internally for IP address tracking.</p> <h2>STRUCTURES</h2>
<pre>Info about an IP address on a nozzle interface as returned from nozzle_get_ips 
<b></b>
<b>struct nozzle_ip {</b>
<b></b>
<b></b>
<b>    </b><b>char     </b><b></b><i>ipaddr[IPADDR_CHAR_MAX+1]</i><b>;</b>  /* The IP address */
<b></b>
<b>    </b><b>char     </b><b></b><i>prefix[PREFIX_CHAR_MAX+1]</i><b>;</b>  /* Prefix - eg &quot;24&quot; */
<b></b>
<b>    </b><b>int      </b><b></b><i>domain</i><b>;</b>                     /* AF_INET or AF_INET6 */
<b></b>
<b>    </b><b>struct   </b><b></b><i>next</i><b>;</b>                       /* Pointer to next struct or NULL */
};
<b></b></pre> <h2>RETURN VALUE</h2>
<p>0 on success -1 on error and errno is set.</p> <h2>SEE ALSO</h2>
<p><i>nozzle_close</i>(3), <i>nozzle_set_mtu</i>(3), <i>nozzle_get_fd</i>(3), <i>nozzle_get_mtu</i>(3), <i>nozzle_reset_mtu</i>(3), <i>nozzle_set_up</i>(3), <i>nozzle_set_down</i>(3), <i>nozzle_reset_mac</i>(3), <i>nozzle_get_handle_by_name</i>(3), <i>nozzle_run_updown</i>(3), <i>nozzle_open</i>(3), <i>nozzle_del_ip</i>(3), <i>nozzle_get_mac</i>(3), <i>nozzle_set_mac</i>(3), <i>nozzle_get_name_by_handle</i>(3), <i>nozzle_add_ip</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Red Hat, Inc. All rights reserved.</p>
