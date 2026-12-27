---
title: "OSSL_PARAM_clear_free(3)"
name: "ossl_param_clear_free"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_param_clear_free/"
description: "OSSL_PARAM_dup, OSSL_PARAM_merge, OSSL_PARAM_free, OSSL_PARAM_clear_free – OSSL_PARAM array copy functions"
---

<p>OSSL_PARAM_dup, OSSL_PARAM_merge, OSSL_PARAM_free, OSSL_PARAM_clear_free – OSSL_PARAM array copy functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/params.h&gt;
 OSSL_PARAM *OSSL_PARAM_dup(const OSSL_PARAM *params);
 OSSL_PARAM *OSSL_PARAM_merge(const OSSL_PARAM *params, const OSSL_PARAM *params1);
 void OSSL_PARAM_free(OSSL_PARAM *params);
 void OSSL_PARAM_clear_free(OSSL_PARAM *params);</code></pre><h2>DESCRIPTION</h2>
<p>Algorithm parameters can be exported/imported from/to providers using arrays of <b>OSSL_PARAM</b>(3). The following utility functions allow the parameters to be duplicated and merged with other <b>OSSL_PARAM</b>(3) to assist in this process.</p>
<p><b>OSSL_PARAM_dup()</b> duplicates the parameter array <i>params</i>. This function does a deep copy of the data.</p>
<p><b>OSSL_PARAM_merge()</b> merges the parameter arrays <i>params</i> and <i>params1</i> into a new parameter array. If <i>params</i> and <i>params1</i> contain values with the same 'key' then the value from <i>params1</i> will replace the <i>param</i> value. This function does a shallow copy of the parameters. Either <i>params</i> or <i>params1</i> may be NULL. The behaviour of the merge is unpredictable if <i>params</i> and <i>params1</i> contain the same key, and there are multiple entries within either array that have the same key.</p>
<p><b>OSSL_PARAM_free()</b> frees the parameter array <i>params</i> that was created using <b>OSSL_PARAM_dup()</b>, <b>OSSL_PARAM_merge()</b> or <b>OSSL_PARAM_BLD_to_param()</b>. If the argument to <b>OSSL_PARAM_free()</b> is NULL, nothing is done.</p>
<p><b>OSSL_PARAM_clear_free()</b> performs the same function as <b>OSSL_PARAM_free()</b> but additionally calls <b>OPENSSL_cleanse()</b> on the contents copied in. Note: only params built via the <b>OSSL_PARAM_dup()</b> or <b>OSSL_PARAM_BLD_to_param()</b> functions will be effectively cleared, parameters built any other way will still be freed but no cleanse operation will be performed.</p> <h2>RETURN VALUES</h2>
<p>The functions <b>OSSL_PARAM_dup()</b> and <b>OSSL_PARAM_merge()</b> return a newly allocated <b>OSSL_PARAM</b>(3) array, or NULL if there was an error. If both parameters are NULL <br/> then NULL is returned.</p> <h2>SEE ALSO</h2>
<p><b>OSSL_PARAM</b>(3), <b>OSSL_PARAM_BLD</b>(3)</p> <h2>HISTORY</h2>
<p>The OSSL_PARAM_dup, OSSL_PARAM_merge and OSSL_PARAM_free functions were added in OpenSSL 3.0. OSSL_PARAM_clear_free was added in OpenSSL 4.0.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
