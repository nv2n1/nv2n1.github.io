---
title: "BIO_set_next(3)"
name: "bio_set_next"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_set_next/"
description: "BIO_push, BIO_pop, BIO_set_next – add and remove BIOs from a chain"
---

<p>BIO_push, BIO_pop, BIO_set_next – add and remove BIOs from a chain</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 BIO *BIO_push(BIO *b, BIO *next);
 BIO *BIO_pop(BIO *b);
 void BIO_set_next(BIO *b, BIO *next);</code></pre><h2>DESCRIPTION</h2>
<p><b>BIO_push()</b> pushes <i>b</i> on <i>next</i>. If <i>b</i> is NULL the function does nothing and returns <i>next</i>. Otherwise it prepends <i>b</i>, which may be a single BIO or a chain of BIOs, to <i>next</i> (unless <i>next</i> is NULL). It then makes a control call on <i>b</i> and returns <i>b</i>.</p>
<p><b>BIO_pop()</b> removes the BIO <i>b</i> from any chain it is part of. If <i>b</i> is NULL the function does nothing and returns NULL. Otherwise it makes a control call on <i>b</i> and returns the next BIO in the chain, or NULL if there is no next BIO. The removed BIO becomes a single BIO with no association with the original chain, it can thus be freed or be made part of a different chain.</p>
<p><b>BIO_set_next()</b> replaces the existing next BIO in a chain with the BIO pointed to by <i>next</i>. The new chain may include some of the same BIOs from the old chain or it may be completely different.</p> <h2>NOTES</h2>
<p>The names of these functions are perhaps a little misleading. <b>BIO_push()</b> joins two BIO chains whereas <b>BIO_pop()</b> deletes a single BIO from a chain, the deleted BIO does not need to be at the end of a chain.</p>
<p>The process of calling <b>BIO_push()</b> and <b>BIO_pop()</b> on a BIO may have additional consequences (a control call is made to the affected BIOs). Any effects will be noted in the descriptions of individual BIOs.</p> <h2>RETURN VALUES</h2>
<p><b>BIO_push()</b> returns the head of the chain, which usually is <i>b</i>, or <i>next</i> if <i>b</i> is NULL.</p>
<p><b>BIO_pop()</b> returns the next BIO in the chain, or NULL if there is no next BIO.</p> <h2>EXAMPLES</h2>
<p>For these examples suppose <i>md1</i> and <i>md2</i> are digest BIOs, <i>b64</i> is a base64 BIO and <i>f</i> is a file BIO.</p>
<p>If the call:</p>

<pre> BIO_push(b64, f);
</pre>
<p>is made then the new chain will be <i>b64-f</i>. After making the calls</p>

<pre> BIO_push(md2, b64);
 BIO_push(md1, md2);
</pre>
<p>the new chain is <i>md1-md2-b64-f</i>. Data written to <i>md1</i> will be digested by <i>md1</i> and <i>md2</i>, base64 encoded, and finally written to <i>f</i>.</p>
<p>It should be noted that reading causes data to pass in the reverse direction, that is data is read from <i>f</i>, base64 decoded, and digested by <i>md2</i> and then <i>md1</i>.</p>
<p>The call:</p>

<pre> BIO_pop(md2);
</pre>
<p>will return <i>b64</i> and the new chain will be <i>md1-b64-f</i>. Data can be written to and read from <i>md1</i> as before, except that <i>md2</i> will no more be applied.</p> <h2>SEE ALSO</h2>
<p><b>bio</b>(7)</p> <h2>HISTORY</h2>
<p>The <b>BIO_set_next()</b> function was added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
