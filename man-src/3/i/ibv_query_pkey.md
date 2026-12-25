---

title: "ibv_query_pkey(3)"
name: "ibv_query_pkey"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_query_pkey/"
description: "ibv_query_pkey – query an InfiniBand port’s P_Key table"
---

<p>ibv_query_pkey – query an InfiniBand port’s P_Key table</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
int ibv_query_pkey(<b>struct</b> ibv_context *context,
                   uint8_t port_num,
                   int index,
                   uint16_t *pkey);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_query_pkey()</b> returns the P_Key value (in network byte order) in entry <i>index</i> of port <i>port_num</i> for device context <i>context</i> through the pointer <i>pkey</i>.</p> <h2>RETURN VALUE</h2>
<p><b>ibv_query_pkey()</b> returns 0 on success, and -1 on error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_open_device/">ibv_open_device</a></b>(3), <b><a href="/docs/linux/man/3-ibv_query_device/">ibv_query_device</a></b>(3), <b><a href="/docs/linux/man/3-ibv_query_gid/">ibv_query_gid</a></b>(3), <b><a href="/docs/linux/man/3-ibv_query_port/">ibv_query_port</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Dotan Barak <a href="mailto:dotanba@gmail.com">dotanba@gmail.com</a></p>
