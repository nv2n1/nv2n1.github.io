---
title: "hnsdv(7)"
name: "hnsdv"
section: "7"
letter: "h"
url: "/docs/linux/man/7-hnsdv/"
description: "hnsdv – Direct verbs for hns devices"
---

<p>hnsdv – Direct verbs for hns devices</p>
<p>This provides low level access to hns devices to perform direct operations, without general branching performed by libibverbs.</p> <h2>DESCRIPTION</h2>
<p>The libibverbs API is an abstract one. It is agnostic to any underlying provider specific implementation. While this abstraction has the advantage of user applications portability it has a performance penalty. Besides, some provider specific features that are directly facing users are not available through libibverbs. For some applications these demands are more important than portability.</p>
<p>The hns direct verbs API is intended for such applications. It exposes hns specific low level operations, allowing the application to bypass the libibverbs API and enable some hns specific features.</p>
<p>The direct include of hnsdv.h together with linkage to hns library will allow usage of this new interface.</p> <h2>SEE ALSO</h2>
<p><b>verbs</b>(7)</p> <h2>AUTHORS</h2>
<p>Junxian Huang <a href="mailto:huangjunxian6@hisilicon.com">huangjunxian6@hisilicon.com</a></p>
