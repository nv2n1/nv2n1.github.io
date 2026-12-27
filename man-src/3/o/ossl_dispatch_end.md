---
title: "OSSL_DISPATCH_END(3)"
name: "ossl_dispatch_end"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_dispatch_end/"
description: "OSSL_DISPATCH, OSSL_DISPATCH_END – OpenSSL Core type to define a dispatchable function table"
---

<p>OSSL_DISPATCH, OSSL_DISPATCH_END – OpenSSL Core type to define a dispatchable function table</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/core.h&gt;
 typedef struct ossl_dispatch_st OSSL_DISPATCH;
 struct ossl_dispatch_st {
     int function_id;
     void (*function)(void);
 };
 #define OSSL_DISPATCH_END</code></pre><h2>DESCRIPTION</h2>
<p>This type is a tuple of function identity and function pointer. Arrays of this type are passed between the OpenSSL libraries and the providers to describe what functionality one side provides to the other.</p>
<p>Arrays of this type must be terminated with the OSSL_DISPATCH_END macro.</p> <h3><b>OSSL_DISPATCH</b> fields</h3>
<dl> 
<dt><i>function_id</i></dt> 
<dd>OpenSSL defined function identity of the implemented function.</dd> 
<dt><i>function</i></dt> 
<dd>Pointer to the implemented function itself. Despite the generic definition of this field, the implemented function it points to must have a function signature that corresponds to the <i>function_id</i></dd>
</dl>
<p>Available function identities and corresponding function signatures are defined in <b>openssl-core_dispatch.h</b>(7). Furthermore, the chosen function identities and associated function signature must be chosen specifically for the operation that it's intended for, as determined by the intended <b>OSSL_ALGORITHM</b>(3) array.</p>
<p>Any function identity not recognised by the recipient of this type will be ignored. This ensures that providers built with one OpenSSL version in mind will work together with any other OpenSSL version that supports this mechanism.</p> <h2>SEE ALSO</h2>
<p><b>crypto</b>(7), <b>openssl-core_dispatch.h</b>(7), <b>OSSL_ALGORITHM</b>(3)</p> <h2>HISTORY</h2>
<p><b>OSSL_DISPATCH</b> was added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2022-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
