---

title: "ibv_resize_cq(3)"
name: "ibv_resize_cq"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_resize_cq/"
description: "ibv_resize_cq – resize a completion queue (CQ)"
---

<p>ibv_resize_cq – resize a completion queue (CQ)</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
int ibv_resize_cq(<b>struct</b> ibv_cq *cq, int cqe);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_resize_cq()</b> resizes the completion queue (CQ) <i>cq</i> to have at least <i>cqe</i> entries. <i>cqe</i> must be at least the number of unpolled entries in the CQ <i>cq</i>. If <i>cqe</i> is a valid value less than the current CQ size, <b>ibv_resize_cq()</b> may not do anything, since this function is only guaranteed to resize the CQ to a size at least as big as the requested size.</p> <h2>RETURN VALUE</h2>
<p><b>ibv_resize_cq()</b> returns 0 on success, or the value of errno on failure (which indicates the failure reason).</p> <h2>NOTES</h2>
<p><b>ibv_resize_cq()</b> may assign a CQ size greater than or equal to the requested size. The cqe member of <i>cq</i> will be updated to the actual size.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_create_cq/">ibv_create_cq</a></b>(3), <b><a href="/docs/linux/man/3-ibv_destroy_cq/">ibv_destroy_cq</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Dotan Barak <a href="mailto:dotanba@gmail.com">dotanba@gmail.com</a></p>
