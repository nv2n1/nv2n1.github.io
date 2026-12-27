---
title: "mongoc_client_encryption_encrypt_expression(3)"
name: "mongoc_client_encryption_encrypt_expression"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_encrypt_expression/"
description: "mongoc_client_encryption_encrypt_expression – Added in version 1.24.0."
---

<pre><code>bool
mongoc_client_encryption_encrypt_expression (
   mongoc_client_encryption_t *client_encryption,
   const bson_t *expr,
   mongoc_client_encryption_encrypt_opts_t *opts,
   bson_t *expr_out,
   bson_error_t *error);</code></pre><p>Added in version 1.24.0.</p><p>Encrypts a Match Expression or Aggregate Expression to query a range index.</p><p>To query with a Range encrypted payload, use a mongoc_client_t configured with mongoc_auto_encryption_opts_t. The mongoc_auto_encryption_opts_t may be configured to bypass query analysis with mongoc_auto_encryption_opts_set_bypass_query_analysis(). The mongoc_auto_encryption_opts_t must not be configured to bypass automatic encryption with mongoc_auto_encryption_opts_set_bypass_auto_encryption().</p><p>To query with a Range payload, expr must be one of the following forms:</p><dl> 
<dt>1.</dt> 
<dd>A Match Expression of the following form:</dd>
</dl><pre><code>// $gt may also be $gte. $lt may also be $lte.
// Can include one of $gt/$gte/$lt/$lte. It is not required to include both.
{"$and": [{"&lt;field&gt;": {"$gt": "&lt;value1&gt;"}}, {"&lt;field&gt;": {"$lt": "&lt;value2&gt;" }}]}</code></pre><dl> 
<dt>2.</dt> 
<dd>An Aggregation Expression of this form:</dd>
</dl><pre><code>// $gt may also be $gte. $lt may also be $lte
// Can include one of $gt/$gte/$lt/$lte. It is not required to include both.
{"$and": [{"$gt": ["&lt;fieldpath&gt;", "&lt;value1&gt;"]}, {"$lt": ["&lt;fieldpath&gt;", "&lt;value2&gt;"]}]</code></pre><h2>PARAMETERS</h2> <ul> <li><b>client_encryption</b>: A mongoc_client_encryption_t</li> <li><b>expr</b>: The expression to encrypt.</li> <li><b>opts</b>: A mongoc_client_encryption_encrypt_opts_t.</li> <li><b>expr_out</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; for the resulting encrypted expression. <b>expr_out</b> is always initialized (even on failure). Caller must call <b>bson_destroy()</b> &lt;https://www.mongoc.org/libbson/current/bson_destroy.html&gt; to free.</li> <li><b>error</b>: A <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt; set on failure.</li>
</ul><h2>RETURNS</h2>
<p>Returns <b>true</b> if successful. Returns <b>false</b> and sets <b>error</b> otherwise.</p>
<p><b>See also:</b></p> <pre>mongoc_client_encryption_encrypt_opts_t</pre>

<pre>mongoc_client_enable_auto_encryption()</pre>

<pre>mongoc_client_decryption_decrypt()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
