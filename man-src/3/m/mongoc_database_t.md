---
title: "mongoc_database_t(3)"
name: "mongoc_database_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_database_t/"
description: "MongoDB Database Abstraction"
---

<p>MongoDB Database Abstraction</p> <h2>SYNOPSIS</h2>
<pre><code>typedef struct _mongoc_database_t mongoc_database_t;</code></pre><p>mongoc_database_t provides access to a MongoDB database. This handle is useful for actions a particular database object. It is not a container for mongoc_collection_t structures.</p><p>Read preferences and write concerns are inherited from the parent client. They can be overridden with mongoc_database_set_read_prefs() and mongoc_database_set_write_concern().</p><h2>EXAMPLES</h2> 
<pre>#include &lt;mongoc/mongoc.h&gt;
int
main (int argc, char *argv[])
{
   mongoc_database_t *database;
   mongoc_client_t *client;
   mongoc_init ();
   client = mongoc_client_new (&quot;mongodb://localhost/&quot;);
   database = mongoc_client_get_database (client, &quot;test&quot;);
   mongoc_database_destroy (database);
   mongoc_client_destroy (client);
   mongoc_cleanup ();
   return 0;
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
