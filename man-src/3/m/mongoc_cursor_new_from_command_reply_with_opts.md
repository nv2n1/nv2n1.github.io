---
title: "mongoc_cursor_new_from_command_reply_with_opts(3)"
name: "mongoc_cursor_new_from_command_reply_with_opts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_cursor_new_from_command_reply_with_opts/"
description: "mongoc_cursor_new_from_command_reply_with_opts – Some MongoDB commands return a \"cursor\" document."
---

<pre><code>mongoc_cursor_t *
mongoc_cursor_new_from_command_reply_with_opts (mongoc_client_t *client,
                                                bson_t *reply,
                                                const bson_t *opts);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>client</b>: A mongoc_client_t.</li> <li><b>reply</b>: The reply to a command, such as &quot;aggregate&quot;, &quot;find&quot;, or &quot;listCollections&quot;, that returns a cursor document. The reply is destroyed by <b>mongoc_cursor_new_from_command_reply_with_opts</b> and must not be accessed afterward.</li> <li><b>opts</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;.</li>
</ul><p><b>opts</b> may be NULL or a BSON document with additional options, which have the same meaning for this function as for mongoc_collection_find_with_opts():</p> <ul> <li><b>awaitData</b></li> <li><b>batchSize</b></li> <li><b>limit</b></li> <li><b>maxAwaitTimeMS</b></li> <li><b>serverId</b></li> <li><b>sessionId</b></li> <li><b>skip</b></li> <li><b>tailable</b></li>
</ul><h2>DESCRIPTION</h2>
<p>Some MongoDB commands return a &quot;cursor&quot; document. For example, given an &quot;aggregate&quot; command:</p> 
<pre>{ &quot;aggregate&quot; : &quot;collection&quot;, &quot;pipeline&quot; : [], &quot;cursor&quot; : {}}
</pre>
<p>The server replies:</p> 
<pre>{
   &quot;cursor&quot; : {
      &quot;id&quot; : 1234,
      &quot;ns&quot; : &quot;db.collection&quot;,
      &quot;firstBatch&quot; : [ ]
   },
   &quot;ok&quot; : 1
}
</pre>
<p><b>mongoc_cursor_new_from_command_reply_with_opts</b> is a low-level function that initializes a mongoc_cursor_t from such a reply.</p>
<p>When synthesizing a completed cursor response that has no more batches (i.e. with cursor id 0), <b>serverId</b> may be 0. If the cursor response is not completed (i.e. with non-zero cursor id), pass the <b>serverId</b> of the server used to create the cursor.</p>
<p>Use this function only for building a language driver that wraps the C Driver. When writing applications in C, higher-level functions such as mongoc_collection_aggregate() are more appropriate, and ensure compatibility with a range of MongoDB versions.</p> <h2>RETURNS</h2>
<p>A mongoc_cursor_t. On failure, the cursor's error is set. Check for failure with mongoc_cursor_error().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
