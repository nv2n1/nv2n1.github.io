---
title: "mongoc_find_and_modify_opts_get_max_time_ms(3)"
name: "mongoc_find_and_modify_opts_get_max_time_ms"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_find_and_modify_opts_get_max_time_ms/"
description: "mongoc_find_and_modify_opts_get_max_time_ms – Returns the \"maxTimeMS\" value set with mongoc_find_and_modify_opts_set_max_time_ms()."
---

<pre><code>uint32_t
mongoc_find_and_modify_opts_get_max_time_ms (
   const mongoc_find_and_modify_opts_t *opts);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>opts</b>: A mongoc_find_and_modify_opts_t.</dd>
</dl><h2>RETURNS</h2>
<p>Returns the &quot;maxTimeMS&quot; value set with mongoc_find_and_modify_opts_set_max_time_ms().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
