---

title: "ibv_get_pkey_index(3)"
name: "ibv_get_pkey_index"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_get_pkey_index/"
description: "ibv_get_pkey_index – obtain the index in the P_Key table of a P_Key"
---

<p>ibv_get_pkey_index – obtain the index in the P_Key table of a P_Key</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
int ibv_get_pkey_index(<b>struct</b> ibv_context *context,
                       uint8_t port_num,
                       __be16 pkey);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Every InfiniBand HCA maintains a P_Key table for each of its ports that is indexed by an integer and with a P_Key in each element. Certain InfiniBand data structures that work with P_Keys expect a P_Key index, e.g. <b>struct ibv_qp_attr</b> and <b>struct</b> <b>ib_mad_addr</b>. Hence the function <b>ibv_get_pkey_index()</b> that accepts a P_Key in network byte order and that returns an index in the P_Key table as result.</p> <h2>RETURN VALUE</h2>
<p><b>ibv_get_pkey_index()</b> returns the P_Key index on success, and -1 on error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_open_device/">ibv_open_device</a></b>(3), <b><a href="/docs/linux/man/3-ibv_query_device/">ibv_query_device</a></b>(3), <b><a href="/docs/linux/man/3-ibv_query_gid/">ibv_query_gid</a></b>(3), <b><a href="/docs/linux/man/3-ibv_query_pkey/">ibv_query_pkey</a></b>(3), <b><a href="/docs/linux/man/3-ibv_query_port/">ibv_query_port</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Bart Van Assche <a href="mailto:bvanassche@acm.org">bvanassche@acm.org</a></p>
