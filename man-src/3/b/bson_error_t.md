---

title: "bson_error_t(3)"
name: "bson_error_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_error_t/"
description: "BSON Error Encapsulation"
---

<p>BSON Error Encapsulation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bson/bson.h&gt;
typedef struct {
   uint32_t domain;
   uint32_t code;
   char message[504];
} bson_error_t;</code></pre><h2>DESCRIPTION</h2>
<p>The bson_error_t structure is used as an out-parameter to pass error information to the caller. It should be stack-allocated and does not requiring freeing.</p>
<p>See Handling Errors &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libbson/tutorials/errors/&gt;.</p> <h2>EXAMPLE</h2> 
<pre>bson_reader_t *reader;
bson_error_t error;
reader = bson_reader_new_from_file (&quot;dump.bson&quot;, &amp;error);
if (!reader) {
   fprintf (
      stderr, &quot;ERROR: %d.%d: %s\n&quot;, error.domain, error.code, error.message);
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
