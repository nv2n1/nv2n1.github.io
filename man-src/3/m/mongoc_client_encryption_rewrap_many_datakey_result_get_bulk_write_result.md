---
title: "mongoc_client_encryption_rewrap_many_datakey_result_get_bulk_write_result(3)"
name: "mongoc_client_encryption_rewrap_many_datakey_result_get_bulk_write_result"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_rewrap_many_datakey_result_get_bulk_write_result/"
description: "mongoc_client_encryption_rewrap_many_datakey_result_get_bulk_write_result – Get the bulk write result set by a successful call to mongoc_client_encryption_rewrap_many_datakey()."
---

<pre><code>const bson_t *
mongoc_client_encryption_rewrap_many_datakey_result_get_bulk_write_result (
   mongoc_client_encryption_rewrap_many_datakey_result_t *result);</code></pre><p>Get the bulk write result set by a successful call to mongoc_client_encryption_rewrap_many_datakey().</p><p>Returns NULL if no bulk write operation was executed or if the bulk write operation was unacknowledged.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>result</b>: A mongoc_client_encryption_rewrap_many_datakey_result_t.</dd>
</dl><h2>RETURNS</h2>
<p>A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; that must not be modified or freed if <b>result</b> is not <b>NULL</b>. Otherwise, returns <b>NULL</b>.</p>
<p><b>See also:</b></p> <pre>mongoc_client_encryption_rewrap_many_datakey()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
