---
title: "BIO_set_shutdown(3)"
name: "bio_set_shutdown"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_set_shutdown/"
description: "BIO_set_data, BIO_get_data, BIO_set_init, BIO_get_init, BIO_set_shutdown, BIO_get_shutdown – functions for managing BIO state information"
---

<p>BIO_set_data, BIO_get_data, BIO_set_init, BIO_get_init, BIO_set_shutdown, BIO_get_shutdown – functions for managing BIO state information</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 void BIO_set_data(BIO *a, void *ptr);
 void *BIO_get_data(BIO *a);
 void BIO_set_init(BIO *a, int init);
 int BIO_get_init(BIO *a);
 void BIO_set_shutdown(BIO *a, int shut);
 int BIO_get_shutdown(BIO *a);</code></pre><h2>DESCRIPTION</h2>
<p>These functions can be used when implementing a custom BIO.</p>
<p>The <b>BIO_set_data()</b> function associates the custom data pointed to by <b>ptr</b> with the BIO. This data can subsequently be retrieved via a call to <b>BIO_get_data()</b>. This can be used by custom BIOs for storing implementation specific information.</p>
<p>The <b>BIO_set_init()</b> function sets the value of the BIO's &quot;init&quot; flag to indicate whether initialisation has been completed for this BIO or not. A nonzero value indicates that initialisation is complete, whilst zero indicates that it is not. Often initialisation will complete during initial construction of the BIO. For some BIOs however, initialisation may not complete until after additional steps have occurred (for example through calling custom ctrls). The <b>BIO_get_init()</b> function returns the value of the &quot;init&quot; flag.</p>
<p>The <b>BIO_set_shutdown()</b> and <b>BIO_get_shutdown()</b> functions set and get the state of this BIO's shutdown (i.e. BIO_CLOSE) flag. If set then the underlying resource is also closed when the BIO is freed.</p> <h2>WARNINGS</h2>
<p>Do not use <b>BIO_set_data()</b>, <b>BIO_get_data()</b>, <b>BIO_set_init()</b>, <b>BIO_get_init()</b>, outside the implementation of a custom BIO. Calling <b>BIO_set_data()</b> on an existing BIO implementation with data that it does not expect will lead to unexpected results.</p> <h2>RETURN VALUES</h2>
<p><b>BIO_get_data()</b> returns a pointer to the implementation specific custom data associated with this BIO, or NULL if none has been set.</p>
<p><b>BIO_get_init()</b> returns the state of the BIO's init flag.</p>
<p><b>BIO_get_shutdown()</b> returns the stat of the BIO's shutdown (i.e. BIO_CLOSE) flag.</p> <h2>SEE ALSO</h2>
<p><b>bio</b>(7), <b>BIO_meth_new</b>(3)</p> <h2>HISTORY</h2>
<p>The functions described here were added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
