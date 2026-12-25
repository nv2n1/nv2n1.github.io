---

title: "ibv_req_notify_cq(3)"
name: "ibv_req_notify_cq"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_req_notify_cq/"
description: "ibv_req_notify_cq – request completion notification on a completion queue (CQ)"
---

<p>ibv_req_notify_cq – request completion notification on a completion queue (CQ)</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
int ibv_req_notify_cq(<b>struct</b> ibv_cq *cq, int solicited_only);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_req_notify_cq()</b> requests a completion notification on the completion queue (CQ) <i>cq</i>.</p>
<p>Upon the addition of a new CQ entry (CQE) to <i>cq</i>, a completion event will be added to the completion channel associated with the CQ. If the argument <i>solicited_only</i> is zero, a completion event is generated for any new CQE. If <i>solicited_only</i> is non-zero, an event is only generated for a new CQE with that is considered “solicited.” A CQE is solicited if it is a receive completion for a message with the Solicited Event header bit set, or if the status is not successful. All other successful receive completions, or any successful send completion is unsolicited.</p> <h2>RETURN VALUE</h2>
<p><b>ibv_req_notify_cq()</b> returns 0 on success, or the value of errno on failure (which indicates the failure reason).</p> <h2>NOTES</h2>
<p>The request for notification is “one shot.” Only one completion event will be generated for each call to <b>ibv_req_notify_cq()</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_create_comp_channel/">ibv_create_comp_channel</a></b>(3), <b><a href="/docs/linux/man/3-ibv_create_cq/">ibv_create_cq</a></b>(3), <b><a href="/docs/linux/man/3-ibv_get_cq_event/">ibv_get_cq_event</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Dotan Barak <a href="mailto:dotanba@gmail.com">dotanba@gmail.com</a></p>
