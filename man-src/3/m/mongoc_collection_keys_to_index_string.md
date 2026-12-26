---
title: "mongoc_collection_keys_to_index_string(3)"
name: "mongoc_collection_keys_to_index_string"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_collection_keys_to_index_string/"
description: "mongoc_collection_keys_to_index_string – This function returns the canonical stringification of a given key specification."
---

<pre><code>char *
mongoc_collection_keys_to_index_string (const bson_t *keys);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>keys</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;. This is expected to match the form of the <b>key</b> field in the createIndexes &lt;https://www.mongodb.com/docs/manual/reference/command/createIndexes/&gt; command.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This function returns the canonical stringification of a given key specification. See Manage Collection Indexes &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/manage-collection-indexes/&gt; for example usage.</p>
<p>It is a programming error to call this function on a non-standard index, such one other than a straight index with ascending and descending.</p> <h2>RETURNS</h2>
<p>A string that should be freed with <b>bson_free()</b> &lt;https://www.mongoc.org/libbson/current/bson_free.html&gt;.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
