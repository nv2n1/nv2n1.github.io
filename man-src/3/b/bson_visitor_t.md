---

title: "bson_visitor_t(3)"
name: "bson_visitor_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_visitor_t/"
description: "bson_visitor_t – The bson_visitor_t structure provides a series of callbacks that can be called while iterating a BSON document."
---

<pre><code>#include &lt;bson/bson.h&gt;
typedef struct {
   /* run before / after descending into a document */
   bool (*visit_before) (const bson_iter_t *iter, const char *key, void *data);
   bool (*visit_after) (const bson_iter_t *iter, const char *key, void *data);
   /* corrupt BSON, or unsupported type and visit_unsupported_type not set */
   void (*visit_corrupt) (const bson_iter_t *iter, void *data);
   /* normal bson field callbacks */
   bool (*visit_double) (const bson_iter_t *iter,
                         const char *key,
                         double v_double,
                         void *data);
   bool (*visit_utf8) (const bson_iter_t *iter,
                       const char *key,
                       size_t v_utf8_len,
                       const char *v_utf8,
                       void *data);
   bool (*visit_document) (const bson_iter_t *iter,
                           const char *key,
                           const bson_t *v_document,
                           void *data);
   bool (*visit_array) (const bson_iter_t *iter,
                        const char *key,
                        const bson_t *v_array,
                        void *data);
   bool (*visit_binary) (const bson_iter_t *iter,
                         const char *key,
                         bson_subtype_t v_subtype,
                         size_t v_binary_len,
                         const uint8_t *v_binary,
                         void *data);
   /* normal field with deprecated "Undefined" BSON type */
   bool (*visit_undefined) (const bson_iter_t *iter,
                            const char *key,
                            void *data);
   bool (*visit_oid) (const bson_iter_t *iter,
                      const char *key,
                      const bson_oid_t *v_oid,
                      void *data);
   bool (*visit_bool) (const bson_iter_t *iter,
                       const char *key,
                       bool v_bool,
                       void *data);
   bool (*visit_date_time) (const bson_iter_t *iter,
                            const char *key,
                            int64_t msec_since_epoch,
                            void *data);
   bool (*visit_null) (const bson_iter_t *iter, const char *key, void *data);
   bool (*visit_regex) (const bson_iter_t *iter,
                        const char *key,
                        const char *v_regex,
                        const char *v_options,
                        void *data);
   bool (*visit_dbpointer) (const bson_iter_t *iter,
                            const char *key,
                            size_t v_collection_len,
                            const char *v_collection,
                            const bson_oid_t *v_oid,
                            void *data);
   bool (*visit_code) (const bson_iter_t *iter,
                       const char *key,
                       size_t v_code_len,
                       const char *v_code,
                       void *data);
   bool (*visit_symbol) (const bson_iter_t *iter,
                         const char *key,
                         size_t v_symbol_len,
                         const char *v_symbol,
                         void *data);
   bool (*visit_codewscope) (const bson_iter_t *iter,
                             const char *key,
                             size_t v_code_len,
                             const char *v_code,
                             const bson_t *v_scope,
                             void *data);
   bool (*visit_int32) (const bson_iter_t *iter,
                        const char *key,
                        int32_t v_int32,
                        void *data);
   bool (*visit_timestamp) (const bson_iter_t *iter,
                            const char *key,
                            uint32_t v_timestamp,
                            uint32_t v_increment,
                            void *data);
   bool (*visit_int64) (const bson_iter_t *iter,
                        const char *key,
                        int64_t v_int64,
                        void *data);
   bool (*visit_maxkey) (const bson_iter_t *iter, const char *key, void *data);
   bool (*visit_minkey) (const bson_iter_t *iter, const char *key, void *data);
   /* if set, called instead of visit_corrupt when an apparently valid BSON
    * includes an unrecognized field type (reading future version of BSON) */
   void (*visit_unsupported_type) (const bson_iter_t *iter,
                                   const char *key,
                                   uint32_t type_code,
                                   void *data);
   bool (*visit_decimal128) (const bson_iter_t *iter,
                             const char *key,
                             const bson_decimal128_t *v_decimal128,
                             void *data);
   void *padding[7];
} bson_visitor_t bson_visitor_t;</code></pre><h2>DESCRIPTION</h2>
<p>The bson_visitor_t structure provides a series of callbacks that can be called while iterating a BSON document. This may simplify the conversion of a bson_t to a higher level language structure.</p>
<p>If the optional callback <b>visit_unsupported_type</b> is set, it is called instead of <b>visit_corrupt</b> in the specific case of an unrecognized field type. (Parsing is aborted in either case.) Use this callback to report an error like &quot;unrecognized type&quot; instead of simply &quot;corrupt BSON&quot;. This future-proofs code that may use an older version of libbson to parse future BSON formats.</p> <h2>BASIC EXAMPLE</h2> 
<pre>#include &lt;bson/bson.h&gt;
#include &lt;stdio.h&gt;
static bool
my_visit_before (const bson_iter_t *iter, const char *key, void *data)
{
   int *count = (int *) data;
   (*count)++;
   /* returning true stops further iteration of the document */
   return false;
}
static void
count_fields (bson_t *doc)
{
   bson_visitor_t visitor = {0};
   bson_iter_t iter;
   int count = 0;
   visitor.visit_before = my_visit_before;
   if (bson_iter_init (&amp;iter, doc)) {
      bson_iter_visit_all (&amp;iter, &amp;visitor, &amp;count);
   }
   printf (&quot;Found %d fields.\n&quot;, count);
}
</pre>
<p>The example below demonstrates how to set your own callbacks to provide information about the location of corrupt or unsupported BSON document entries.</p> <h2>EXAMPLE CORRUPTION CHECK</h2> 
<pre>#include &lt;bson/bson.h&gt;
#include &lt;stdio.h&gt;
typedef struct {
   ssize_t *err_offset;
} my_state_t;
static void
my_visit_corrupt (const bson_iter_t *iter, void *data)
{
   *(((my_state_t *) data)-&gt;err_offset) = iter-&gt;off;
}
static void
my_visit_unsupported_type (const bson_iter_t *iter,
                           const char *key,
                           uint32_t type_code,
                           void *data)
{
   *(((my_state_t *) data)-&gt;err_offset) = iter-&gt;off;
}
static void
find_error_location (bson_t *doc)
{
   bson_visitor_t visitors = {0};
   bson_iter_t iter;
   my_state_t state;
   ssize_t err_offset = -1;
   visitors.visit_corrupt = my_visit_corrupt;
   visitors.visit_unsupported_type = my_visit_unsupported_type;
   /* provide additional visitors as needed based on your requirements */
   state.err_offset = &amp;err_offset;
   if (!bson_iter_init (&amp;iter, doc)) {
      printf (&quot;Could not initialize iterator!&quot;);
      exit (1);
   }
   if (bson_iter_visit_all (&amp;iter, &amp;visitors, &amp;state) ||
       err_offset != -1) {
      printf (&quot;Found error at offset %d.\n&quot;, err_offset);
   } else {
      printf (&quot;BSON document had no errors.\n&quot;);
   }
}
</pre>
<p>The example below demonstrates how to use a visitor to validate a BSON document's maximum depth.</p> <h2>EXAMPLE CUSTOM VALIDATION</h2>
<p>bson-check-depth.c</p> 
<pre>/* Reports the maximum nested depth of a BSON document. */
#include &lt;bson/bson.h&gt;
#include &lt;assert.h&gt;
#include &lt;inttypes.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
typedef struct {
   uint32_t depth;
   uint32_t max_depth;
   bool valid;
} check_depth_t;
bool
_check_depth_document(const bson_iter_t *iter, const char *key, const bson_t *v_document, void *data);
static const bson_visitor_t check_depth_funcs = {
   NULL,
   NULL,
   NULL,
   NULL,
   NULL,
   _check_depth_document,
   _check_depth_document,
   NULL,
};
bool
_check_depth_document(const bson_iter_t *iter, const char *key, const bson_t *v_document, void *data)
{
   check_depth_t *state = (check_depth_t *)data;
   bson_iter_t child;
   BSON_UNUSED(iter);
   BSON_UNUSED(key);
   if (!bson_iter_init(&amp;child, v_document)) {
      fprintf(stderr, &quot;corrupt\n&quot;);
      return true; /* cancel */
   }
   state-&gt;depth++;
   if (state-&gt;depth &gt; state-&gt;max_depth) {
      state-&gt;valid = false;
      return true; /* cancel */
   }
   bson_iter_visit_all(&amp;child, &amp;check_depth_funcs, state);
   state-&gt;depth--;
   return false; /* continue */
}
void
check_depth(const bson_t *bson, uint32_t max_depth)
{
   bson_iter_t iter;
   check_depth_t state = {0};
   if (!bson_iter_init(&amp;iter, bson)) {
      fprintf(stderr, &quot;corrupt\n&quot;);
   }
   state.valid = true;
   state.max_depth = max_depth;
   _check_depth_document(&amp;iter, NULL, bson, &amp;state);
   if (!state.valid) {
      printf(&quot;document exceeds maximum depth of %&quot; PRIu32 &quot;\n&quot;, state.max_depth);
   } else {
      char *as_json = bson_as_canonical_extended_json(bson, NULL);
      printf(&quot;document %s &quot;, as_json);
      printf(&quot;is valid\n&quot;);
      bson_free(as_json);
   }
}
int
main(int argc, char **argv)
{
   bson_reader_t *bson_reader;
   const bson_t *bson;
   bool reached_eof;
   bson_error_t error;
   if (argc != 3) {
      fprintf(stderr, &quot;usage: %s FILE MAX_DEPTH\n&quot;, argv[0]);
      fprintf(stderr, &quot;Checks that the depth of the BSON contained in FILE\n&quot;);
      fprintf(stderr, &quot;does not exceed MAX_DEPTH\n&quot;);
   }
   const char *const filename = argv[1];
   const int max_depth = atoi(argv[2]);
   bson_reader = bson_reader_new_from_file(filename, &amp;error);
   if (!bson_reader) {
      printf(&quot;could not read %s: %s\n&quot;, filename, error.message);
      return 1;
   }
   BSON_ASSERT(max_depth &gt;= 0 &amp;&amp; (uint64_t)max_depth &lt;= UINT32_MAX);
   while ((bson = bson_reader_read(bson_reader, &amp;reached_eof))) {
      check_depth(bson, (uint32_t)max_depth);
   }
   if (!reached_eof) {
      printf(&quot;error reading BSON\n&quot;);
   }
   bson_reader_destroy(bson_reader);
   return 0;
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
