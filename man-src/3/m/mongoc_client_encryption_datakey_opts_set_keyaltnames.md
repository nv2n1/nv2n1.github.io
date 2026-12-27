---
title: "mongoc_client_encryption_datakey_opts_set_keyaltnames(3)"
name: "mongoc_client_encryption_datakey_opts_set_keyaltnames"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_datakey_opts_set_keyaltnames/"
description: "mongoc_client_encryption_datakey_opts_set_keyaltnames – Sets a list of alternate name strings that can be used to identify a data key."
---

<pre><code>void
mongoc_client_encryption_datakey_opts_set_keyaltnames (
   mongoc_client_encryption_datakey_opts_t *opts,
   char **keyaltnames,
   uint32_t keyaltnames_count);</code></pre><p>Sets a list of alternate name strings that can be used to identify a data key. Key alternate names must be unique.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_client_encryption_datakey_opts_t</li> <li><b>keyaltnames</b>: An array of strings.</li> <li><b>keyaltnames_count</b>: The number of strings in <b>keyaltnames</b>.</li>
</ul><p><b>See also:</b></p> <pre>mongoc_client_encryption_encrypt_opts_set_keyaltname()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
