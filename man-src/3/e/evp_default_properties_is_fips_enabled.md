---
title: "EVP_default_properties_is_fips_enabled(3)"
name: "evp_default_properties_is_fips_enabled"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_default_properties_is_fips_enabled/"
description: "EVP_set_default_properties, EVP_default_properties_enable_fips, EVP_default_properties_is_fips_enabled, EVP_get1_default_properties – manage default properties for future algorithm fetches"
---

<p>EVP_set_default_properties, EVP_default_properties_enable_fips, EVP_default_properties_is_fips_enabled, EVP_get1_default_properties – manage default properties for future algorithm fetches</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_set_default_properties(OSSL_LIB_CTX *libctx, const char *propq);
 char *EVP_get1_default_properties(OSSL_LIB_CTX *libctx);
 int EVP_default_properties_enable_fips(OSSL_LIB_CTX *libctx, int enable);
 int EVP_default_properties_is_fips_enabled(OSSL_LIB_CTX *libctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>EVP_set_default_properties()</b> sets the default properties for all future EVP algorithm fetches, implicit as well as explicit. See &quot;ALGORITHM FETCHING&quot; in <b>crypto</b>(7) for information about implicit and explicit fetching.</p>
<p>EVP_set_default_properties stores the properties given with the string <i>propq</i> among the EVP data that's been stored in the library context given with <i>libctx</i> (NULL signifies the default library context).</p>
<p>Any previous default property for the specified library context will be dropped.</p>
<p><b>EVP_get1_default_properties()</b> gets the default properties set for all future EVP algorithm fetches, implicit as well as explicit, for the specific library context.</p>
<p><b>EVP_default_properties_enable_fips()</b> sets the 'fips=yes' to be a default property if <i>enable</i> is non zero, otherwise it clears 'fips' from the default property query for the given <i>libctx</i>. It merges the fips default property query with any existing query strings that have been set via <b>EVP_set_default_properties()</b>.</p>
<p><b>EVP_default_properties_is_fips_enabled()</b> indicates if 'fips=yes' is a default property for the given <i>libctx</i>. This is the default for every <i>libctx</i> on systems that are operaring in FIPS-approved mode.</p> <h2>NOTES</h2>
<p><b>EVP_set_default_properties()</b> and <b>EVP_default_properties_enable_fips()</b> are not thread safe. They are intended to be called only during the initialisation phase of a <i>libctx</i>.</p>
<p><b>EVP_get1_default_properties()</b> is not thread safe. The application must ensure that the context reference is valid and default fetching properties are not being modified by a different thread.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_set_default_properties()</b> and <b>EVP_default_properties_enable_fips()</b> return 1 on success, or 0 on failure. An error is placed on the error stack if a failure occurs.</p>
<p><b>EVP_default_properties_is_fips_enabled()</b> returns 1 if the 'fips=yes' default property is set for the given <i>libctx</i>, otherwise it returns 0.</p>
<p><b>EVP_get1_default_properties()</b> returns allocated memory that must be freed by <b>OPENSSL_free</b>(3) on success and NULL on failure.</p> <h2>SEE ALSO</h2>
<p><b>EVP_MD_fetch</b>(3)</p> <h2>HISTORY</h2>
<p>The functions <b>EVP_set_default_properties()</b>, <b>EVP_default_properties_enable_fips()</b>, <b>EVP_default_properties_is_fips_enabled()</b> were added in OpenSSL 3.0.</p>
<p>The function <b>EVP_get1_default_properties()</b> was added in OpenSSL 3.5.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
