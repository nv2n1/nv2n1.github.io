---
title: "efadv(7)"
name: "efadv"
section: "7"
letter: "e"
url: "/docs/linux/man/7-efadv/"
description: "efadv – Direct verbs for efa devices"
---

<p>efadv – Direct verbs for efa devices</p>
<p>This provides low level access to efa devices to perform direct operations, without general branching performed by libibverbs.</p> <h2>DESCRIPTION</h2>
<p>The libibverbs API is an abstract one. It is agnostic to any underlying provider specific implementation. While this abstraction has the advantage of user applications portability, it has a performance penalty. For some applications optimizing performance is more important than portability.</p>
<p>The efa direct verbs API is intended for such applications. It exposes efa specific low level operations, allowing the application to bypass the libibverbs API.</p>
<p>The direct include of efadv.h together with linkage to efa library will allow usage of this new interface.</p> <h2>SEE ALSO</h2>
<p><b>verbs</b>(7)</p> <h2>AUTHORS</h2>
<p>Gal Pressman <a href="mailto:galpress@amazon.com">galpress@amazon.com</a></p>
