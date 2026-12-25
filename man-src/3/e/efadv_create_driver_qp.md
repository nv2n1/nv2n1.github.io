---

title: "efadv_create_driver_qp(3)"
name: "efadv_create_driver_qp"
section: "3"
letter: "e"
url: "/docs/linux/man/3-efadv_create_driver_qp/"
description: "efadv_create_driver_qp – Create EFA specific Queue Pair # SYNOPSIS"
---

<p>efadv_create_driver_qp – Create EFA specific Queue Pair # SYNOPSIS</p>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/efadv.h&gt;</b>
<b>struct</b> ibv_qp *efadv_create_driver_qp(<b>struct</b> ibv_pd *ibvpd,
                                      <b>struct</b> ibv_qp_init_attr *attr,
                                      uint32_t driver_qp_type);
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>efadv_create_driver_qp()</b> Create device-specific Queue Pairs.</p>
<p>Scalable Reliable Datagram (SRD) transport provides reliable out-of-order delivery, transparently utilizing multiple network paths to reduce network tail latency. Its interface is similar to UD, in particular it supports message size up to MTU, with error handling extended to support reliable communication.</p>
<dl> 
<dt><i>driver_qp_type</i></dt> 
<dd>The type of QP to be created:</dd>
</dl>
<p>EFADV_QP_DRIVER_TYPE_SRD: Create an SRD QP.</p> <h2>RETURN VALUE</h2>
<p>efadv_create_driver_qp() returns a pointer to the created QP, or NULL if the request fails.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-efadv/">efadv</a></b>(7)</p> <h2>AUTHORS</h2>
<p>Gal Pressman <a href="mailto:galpress@amazon.com">galpress@amazon.com</a></p>
