---
title: "NCONF_get_section_names(3)"
name: "nconf_get_section_names"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nconf_get_section_names/"
description: "NCONF_new_ex, NCONF_new, NCONF_free, NCONF_default, NCONF_load, NCONF_get0_libctx, NCONF_get_section, NCONF_get_section_names – functionality to Load and parse configuration files manually"
---

<p>NCONF_new_ex, NCONF_new, NCONF_free, NCONF_default, NCONF_load, NCONF_get0_libctx, NCONF_get_section, NCONF_get_section_names – functionality to Load and parse configuration files manually</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/conf.h&gt;
 typedef struct {
     char *section;
     char *name;
     char *value;
 } CONF_VALUE;
 CONF *NCONF_new_ex(OSSL_LIB_CTX *libctx, CONF_METHOD *meth);
 CONF *NCONF_new(CONF_METHOD *meth);
 void NCONF_free(CONF *conf);
 CONF_METHOD *NCONF_default(void);
 int NCONF_load(CONF *conf, const char *file, long *eline);
 OSSL_LIB_CTX *NCONF_get0_libctx(const CONF *conf);
 STACK_OF(CONF_VALUE) *NCONF_get_section(const CONF *conf, const char *name);
 STACK_OF(OPENSSL_CSTRING) *NCONF_get_section_names(const CONF *conf);</code></pre><h2>DESCRIPTION</h2>
<p><b>NCONF_new_ex()</b> creates a new CONF object in heap memory and assigns to it a context <i>libctx</i> that can be used during loading. If the method table <i>meth</i> is set to NULL then the default value of <b>NCONF_default()</b> is used.</p>
<p><b>NCONF_new()</b> is similar to <b>NCONF_new_ex()</b> but sets the <i>libctx</i> to NULL.</p>
<p><b>NCONF_free()</b> frees the data associated with <i>conf</i> and then frees the <i>conf</i> object. If the argument is NULL, nothing is done.</p>
<p><b>NCONF_load()</b> parses the file named <i>filename</i> and adds the values found to <i>conf</i>. If an error occurs <i>file</i> and <i>eline</i> list the file and line that the load failed on if they are not NULL.</p>
<p><b>NCONF_default()</b> gets the default method table for processing a configuration file.</p>
<p><b>NCONF_get0_libctx()</b> gets the library context associated with the <i>conf</i> parameter.</p>
<p><b>NCONF_get_section_names()</b> gets the names of the sections associated with the <i>conf</i> as <b>STACK_OF(OPENSSL_CSTRING)</b> strings. The individual strings are associated with the <i>conf</i> and will be invalid after <i>conf</i> is freed. The returned stack must be freed with <b>sk_OPENSSL_CSTRING_free()</b>.</p>
<p><b>NCONF_get_section()</b> gets the config values associated with the <i>conf</i> from the config section <i>name</i> as <b>STACK_OF(CONF_VALUE)</b> structures. The returned stack is associated with the <i>conf</i> and will be invalid after <i>conf</i> is freed. It must not be freed by the caller.</p> <h2>RETURN VALUES</h2>
<p><b>NCONF_load()</b> returns 1 on success or 0 on error.</p>
<p><b>NCONF_new_ex()</b> and <b>NCONF_new()</b> return a newly created <i>CONF</i> object or NULL if an error occurs.</p> <h2>SEE ALSO</h2>
<p><b>CONF_modules_load_file</b>(3),</p> <h2>HISTORY</h2>
<p><b>NCONF_new_ex()</b>, <b>NCONF_get0_libctx()</b>, and <b>NCONF_get_section_names()</b> were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
