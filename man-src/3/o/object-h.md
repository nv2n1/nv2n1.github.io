---
title: "Object.h(3)"
name: "object-h"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-h/"
description: "include/Zycore/Object.h"
---

<p>include/Zycore/Object.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Zycore/Status.h&gt;
#include &lt;Zycore/Types.h&gt;</code></pre><h3>Typedefs</h3><pre><code>typedef void(* ZyanMemberProcedure) (void *object)
typedef void(* ZyanConstMemberProcedure) (const void *object)
typedef ZyanStatus(* ZyanMemberFunction) (void *object)
typedef ZyanStatus(* ZyanConstMemberFunction) (const void *object)</code></pre><h2>Detailed Description</h2>
<p>Defines some generic object-related datatypes.</p> <h2>Typedef Documentation</h2> <h3>typedef <b>ZyanStatus</b>(* ZyanConstMemberFunction) (const void *object)</h3>
<p>Defines the <b>ZyanConstMemberFunction</b><b> function prototype.</b></p>

<p><b>Parameters</b></p>
<p><i>object</i> A pointer to the object.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3>typedef void(* ZyanConstMemberProcedure) (const void *object)</h3>
<p>Defines the <b>ZyanConstMemberProcedure</b><b> function prototype.</b></p>

<p><b>Parameters</b></p>
<p><i>object</i> A pointer to the object.</p> <h3>typedef <b>ZyanStatus</b>(* ZyanMemberFunction) (void *object)</h3>
<p>Defines the <b>ZyanMemberFunction</b><b> function prototype.</b></p>

<p><b>Parameters</b></p>
<p><i>object</i> A pointer to the object.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3>typedef void(* ZyanMemberProcedure) (void *object)</h3>
<p>Defines the <b>ZyanMemberProcedure</b><b> function prototype.</b></p>

<p><b>Parameters</b></p>
<p><i>object</i> A pointer to the object.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Zycore from the source code.</p>
