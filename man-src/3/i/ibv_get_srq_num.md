---

title: "ibv_get_srq_num(3)"
name: "ibv_get_srq_num"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_get_srq_num/"
description: "ibv_get_srq_num – return srq number associated with the given shared receive queue (SRQ)"
---

<p>ibv_get_srq_num – return srq number associated with the given shared receive queue (SRQ)</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
int ibv_get_srq_num(<b>struct</b> ibv_srq *srq, uint32_t *srq_num);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_get_srq_num()</b> return srq number associated with the given XRC shared receive queue The argument <i>srq</i> is an ibv_srq struct, as defined in &lt;infiniband/verbs.h&gt;. <i>srq_num</i> is an output parameter that holds the returned srq number.</p> <h2>RETURN VALUE</h2>
<p><b>ibv_get_srq_num()</b> returns 0 on success, or the value of errno on failure (which indicates the failure reason).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_alloc_pd/">ibv_alloc_pd</a></b>(3), <b><a href="/docs/linux/man/3-ibv_create_srq_ex/">ibv_create_srq_ex</a></b>(3), <b><a href="/docs/linux/man/3-ibv_modify_srq/">ibv_modify_srq</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Yishai Hadas <a href="mailto:yishaih@mellanox.com">yishaih@mellanox.com</a></p>
