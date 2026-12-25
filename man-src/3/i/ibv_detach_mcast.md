---

title: "ibv_detach_mcast(3)"
name: "ibv_detach_mcast"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_detach_mcast/"
description: "ibv_attach_mcast, ibv_detach_mcast – attach and detach a queue pair (QPs) to/from a multicast group"
---

<p>ibv_attach_mcast, ibv_detach_mcast – attach and detach a queue pair (QPs) to/from a multicast group</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
int ibv_attach_mcast(<b>struct</b> ibv_qp *qp, const <b>union</b> ibv_gid *gid, uint16_t lid);
int ibv_detach_mcast(<b>struct</b> ibv_qp *qp, const <b>union</b> ibv_gid *gid, uint16_t lid);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_attach_mcast()</b> attaches the QP <i>qp</i> to the multicast group having MGID <i>gid</i> and MLID <i>lid</i>.</p>
<p><b>ibv_detach_mcast()</b> detaches the QP <i>qp</i> to the multicast group having MGID <i>gid</i> and MLID <i>lid</i>.</p> <h2>RETURN VALUE</h2>
<p><b>ibv_attach_mcast()</b> and <b>ibv_detach_mcast()</b> returns 0 on success, or the value of errno on failure (which indicates the failure reason).</p> <h2>NOTES</h2>
<p>Only QPs of Transport Service Type <b>IBV_QPT_UD</b> may be attached to multicast groups.</p>
<p>If a QP is attached to the same multicast group multiple times, the QP will still receive a single copy of a multicast message.</p>
<p>In order to receive multicast messages, a join request for the multicast group must be sent to the subnet administrator (SA), so that the fabric’s multicast routing is configured to deliver messages to the local port.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_create_qp/">ibv_create_qp</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Dotan Barak <a href="mailto:dotanba@gmail.com">dotanba@gmail.com</a></p>
