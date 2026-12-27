---
title: "hnsdv_is_supported(3)"
name: "hnsdv_is_supported"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hnsdv_is_supported/"
description: "hnsdv_is_supported – Check whether an RDMA device implemented by the hns provider"
---

<p>hnsdv_is_supported – Check whether an RDMA device implemented by the hns provider</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/hnsdv.h&gt;</b>
bool hnsdv_is_supported(<b>struct</b> ibv_device *device);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>hnsdv functions may be called only if this function returns true for the RDMA device.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>RDMA device to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if device is implemented by hns provider.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/7-hnsdv/">hnsdv</a>(7)</i></p> <h2>AUTHOR</h2>
<p>Junxian Huang <a href="mailto:huangjunxian6@hisilicon.com">huangjunxian6@hisilicon.com</a></p>
