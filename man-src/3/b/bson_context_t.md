---

title: "bson_context_t(3)"
name: "bson_context_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_context_t/"
description: "BSON OID Generation Context"
---

<p>BSON OID Generation Context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bson/bson.h&gt;
typedef enum {
  BSON_CONTEXT_NONE = 0,
  BSON_CONTEXT_DISABLE_PID_CACHE = (1 &lt;&lt; 2),
} bson_context_flags_t;
typedef struct _bson_context_t bson_context_t;
bson_context_t *
bson_context_get_default (void);
bson_context_t *
bson_context_new (bson_context_flags_t flags);
void
bson_context_destroy (bson_context_t *context);</code></pre><h2>DESCRIPTION</h2>
<p>The bson_context_t structure is context for generation of BSON Object IDs. This context allows overriding behavior of generating ObjectIDs. The flags <b>BSON_CONTEXT_NONE</b>, <b>BSON_CONTEXT_THREAD_SAFE</b>, and <b>BSON_CONTEXT_DISABLE_PID_CACHE</b> are the only ones used. The others have no effect.</p> <h2>EXAMPLE</h2> 
<pre>#include &lt;bson/bson.h&gt;
int
main (int argc, char *argv[])
{
   bson_context_t *ctx = NULL;
   bson_oid_t oid;
   /* use default context, via bson_context_get_default() */
   bson_oid_init (&amp;oid, NULL);
   /* specify a local context for additional control */
   ctx = bson_context_new (BSON_CONTEXT_NONE);
   bson_oid_init (&amp;oid, ctx);
   bson_context_destroy (ctx);
   return 0;
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
