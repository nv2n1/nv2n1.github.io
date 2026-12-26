---
title: "mongoc_ssl_opt_get_default(3)"
name: "mongoc_ssl_opt_get_default"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_ssl_opt_get_default/"
description: "mongoc_ssl_opt_get_default – Returns the default TLS options for the process."
---

<pre><code>const mongoc_ssl_opt_t *
mongoc_ssl_opt_get_default (void);</code></pre><p>Note:</p><p>Though some API names include the term "ssl", the C driver only support TLS protocols, which supersede SSL.</p><h2>RETURNS</h2>
<p>Returns the default TLS options for the process. This should not be modified or freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
