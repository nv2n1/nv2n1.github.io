---
title: "OSSL_INDICATOR_get_callback(3)"
name: "ossl_indicator_get_callback"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_indicator_get_callback/"
description: "OSSL_INDICATOR_set_callback, OSSL_INDICATOR_get_callback – specify a callback for FIPS indicators"
---

<p>OSSL_INDICATOR_set_callback, OSSL_INDICATOR_get_callback – specify a callback for FIPS indicators</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/indicator.h&gt;
typedef int (OSSL_INDICATOR_CALLBACK)(const char *type, const char *desc,
const OSSL_PARAM params[]);
 void OSSL_INDICATOR_set_callback(OSSL_LIB_CTX *libctx,
                                  OSSL_INDICATOR_CALLBACK *cb);
 void OSSL_INDICATOR_get_callback(OSSL_LIB_CTX *libctx,
                                  OSSL_INDICATOR_CALLBACK **cb);</code></pre><h2>DESCRIPTION</h2>
<p><b>OSSL_INDICATOR_set_callback()</b> sets a user callback <i>cb</i> associated with a <i>libctx</i> that will be called when a non approved FIPS operation is detected.</p>
<p>The user's callback may be triggered multiple times during an algorithm operation to indicate different approved mode checks have failed.</p>
<p>Non approved operations may only occur if the user has deliberately chosen to do so (either by setting a global FIPS configuration option or via an option in an algorithm's operation context).</p>
<p>The user's callback <b>OSSL_INDICATOR_CALLBACK</b> <i>type</i> and <i>desc</i> contain the algorithm type and operation that is not approved. <i>params</i> is not currently used.</p>
<p>If the user callback returns 0, an error will occur in the caller. This can be used for testing purposes.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_INDICATOR_get_callback()</b> returns the callback that has been set via <b>OSSL_INDICATOR_set_callback()</b> for the given library context <i>libctx</i>, or NULL if no callback is currently set.</p> <h2>EXAMPLES</h2>
<p>A simple indicator callback to log non approved FIPS operations</p>

<pre> static int indicator_cb(const char *type, const char *desc,
                         const OSSL_PARAM params[])
 {
     if (type != NULL &amp;&amp; desc != NULL)
         fprintf(stdout, &quot;%s %s is not approved\n&quot;, type, desc);
end:
     /* For Testing purposes you could return 0 here to cause an error */
     return 1;
 }
 OSSL_INDICATOR_set_callback(libctx, indicator_cb);
</pre> <h2>SEE ALSO</h2>
<p><b>openssl-core.h</b>(7), <b>OSSL_PROVIDER-FIPS</b>(7) <b>OSSL_LIB_CTX</b>(3)</p> <h2>HISTORY</h2>
<p>The functions described here were added in OpenSSL 3.4.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
