---
title: "mongoc_client_enable_auto_encryption(3)"
name: "mongoc_client_enable_auto_encryption"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_enable_auto_encryption/"
description: "mongoc_client_enable_auto_encryption – Enable automatic In-Use Encryption on a mongoc_client_t."
---

<pre><code>bool
mongoc_client_enable_auto_encryption (mongoc_client_t *client,
                                      mongoc_auto_encryption_opts_t* opts,
                                      bson_error_t* error);</code></pre><p>Enable automatic In-Use Encryption on a mongoc_client_t. Requires libmongoc to be built with support for In-Use Encryption. See In-Use Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption&gt; for instructions to enable In-Use Encryption in libmongoc.</p><p>Automatic encryption is an enterprise only feature that only applies to operations on a collection. Automatic encryption is not supported for operations on a database or view, and operations that are not bypassed will result in error. To bypass automatic encryption for all operations, bypass automatic encryption with mongoc_auto_encryption_opts_set_bypass_auto_encryption() in opts.</p><p>Automatic encryption requires the authenticated user to have the listCollections privilege action &lt;https://www.mongodb.com/docs/manual/reference/command/listCollections/#dbcmd.listCollections&gt;.</p><p>Enabling automatic encryption reduces the maximum message size and may have a negative performance impact.</p><p>Only applies to a single-threaded mongoc_client_t. To use with client pools, see mongoc_client_pool_enable_auto_encryption().</p><h2>PARAMETERS</h2> <ul> <li><b>client</b>: A mongoc_client_t.</li> <li><b>opts</b>: A required mongoc_auto_encryption_opts_t.</li> <li><b>error</b>: A <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt; which is set on error.</li>
</ul><h2>RETURNS</h2>
<p>True on success. False on error. On error, <b>error</b> is set.</p>
<p><b>See also:</b></p> <pre>mongoc_auto_encryption_opts_t</pre>

<pre>mongoc_client_pool_enable_auto_encryption()</pre>

<pre>In-Use Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption&gt; for libmongoc</pre>

<pre>The MongoDB Manual for Client-Side Field Level Encryption &lt;https://www.mongodb.com/docs/manual/core/security-client-side-encryption/&gt;</pre>

<pre>The MongoDB Manual for Queryable Encryption &lt;https://www.mongodb.com/docs/manual/core/queryable-encryption/&gt;</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
