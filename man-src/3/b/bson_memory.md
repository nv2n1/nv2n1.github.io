---
title: "bson_memory(3)"
name: "bson_memory"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_memory/"
description: "BSON Memory Abstraction."
---

<p>BSON Memory Abstraction.</p> <h2>DESCRIPTION</h2>
<p>Libbson contains a lightweight memory abstraction to make portability to new platforms easier. Additionally, it helps us integrate with interesting higher-level languages. One caveat, however, is that Libbson is not designed to deal with Out of Memory (OOM) situations. Doing so requires extreme diligence throughout the application stack that has rarely been implemented correctly. This may change in the future. As it stands now, Libbson will <b>abort()</b> under OOM situations.</p>
<p>To aid in language binding integration, Libbson allows for setting a custom memory allocator via bson_mem_set_vtable(). This allocation may be reversed via bson_mem_restore_vtable().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
