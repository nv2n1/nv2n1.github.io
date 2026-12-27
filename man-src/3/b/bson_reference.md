---
title: "bson_reference(3)"
name: "bson_reference"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_reference/"
description: "bson_reference"
---

<h2>LIBBSON - API</h2>
<p>A Cross Platform BSON Library for C</p>
<p>This site documents the API. For tutorials, guides, and explainers, see MongoDB C Driver &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/&gt;.</p> <h3>Introduction</h3>
<p>libbson builds, parses, and iterates BSON &lt;https://bsonspec.org&gt; documents, the native data format of MongoDB. It also converts BSON to and from JSON, and provides a platform compatibility layer for the MongoDB C Driver &lt;https://www.mongoc.org/&gt;.</p> <h3>API Reference</h3> <h3>bson_t</h3>
<p>BSON Document Abstraction</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
/**
 * bson_empty:
 * @b: a bson_t.
 *
 * Checks to see if @b is an empty BSON document. An empty BSON document is
 * a 5 byte document which contains the length (4 bytes) and a single NUL
 * byte indicating end of fields.
 */
#define bson_empty(b) /* ... */
/**
 * bson_empty0:
 *
 * Like bson_empty() but treats NULL the same as an empty bson_t document.
 */
#define bson_empty0(b) /* ... */
/**
 * bson_clear:
 *
 * Easily free a bson document and set it to NULL. Use like:
 *
 * bson_t *doc = bson_new();
 * bson_clear (&amp;doc);
 * BSON_ASSERT (doc == NULL);
 */
#define bson_clear(bptr) /* ... */
/**
 * BSON_MAX_SIZE:
 *
 * The maximum size in bytes of a BSON document.
 */
#define BSON_MAX_SIZE /* ... */
#define BSON_APPEND_ARRAY(b, key, val) \
   bson_append_array (b, key, (int) strlen (key), val)
#define BSON_APPEND_ARRAY_BEGIN(b, key, child) \
   bson_append_array_begin (b, key, (int) strlen (key), child)
#define BSON_APPEND_BINARY(b, key, subtype, val, len) \
   bson_append_binary (b, key, (int) strlen (key), subtype, val, len)
#define BSON_APPEND_BINARY_UNINIT(b, key, subtype, val, len) \
   bson_append_binary_uninit (b, key, (int) strlen (key), subtype, val, len)
#define BSON_APPEND_BOOL(b, key, val) \
   bson_append_bool (b, key, (int) strlen (key), val)
#define BSON_APPEND_CODE(b, key, val) \
   bson_append_code (b, key, (int) strlen (key), val)
#define BSON_APPEND_CODE_WITH_SCOPE(b, key, val, scope) \
   bson_append_code_with_scope (b, key, (int) strlen (key), val, scope)
#define BSON_APPEND_DBPOINTER(b, key, coll, oid) \
   bson_append_dbpointer (b, key, (int) strlen (key), coll, oid)
#define BSON_APPEND_DOCUMENT_BEGIN(b, key, child) \
   bson_append_document_begin (b, key, (int) strlen (key), child)
#define BSON_APPEND_DOUBLE(b, key, val) \
   bson_append_double (b, key, (int) strlen (key), val)
#define BSON_APPEND_DOCUMENT(b, key, val) \
   bson_append_document (b, key, (int) strlen (key), val)
#define BSON_APPEND_INT32(b, key, val) \
   bson_append_int32 (b, key, (int) strlen (key), val)
#define BSON_APPEND_INT64(b, key, val) \
   bson_append_int64 (b, key, (int) strlen (key), val)
#define BSON_APPEND_MINKEY(b, key) \
   bson_append_minkey (b, key, (int) strlen (key))
#define BSON_APPEND_DECIMAL128(b, key, val) \
   bson_append_decimal128 (b, key, (int) strlen (key), val)
#define BSON_APPEND_MAXKEY(b, key) \
   bson_append_maxkey (b, key, (int) strlen (key))
#define BSON_APPEND_NULL(b, key) bson_append_null (b, key, (int) strlen (key))
#define BSON_APPEND_OID(b, key, val) \
   bson_append_oid (b, key, (int) strlen (key), val)
#define BSON_APPEND_REGEX(b, key, val, opt) \
   bson_append_regex (b, key, (int) strlen (key), val, opt)
#define BSON_APPEND_UTF8(b, key, val) \
   bson_append_utf8 (b, key, (int) strlen (key), val, (int) strlen (val))
#define BSON_APPEND_SYMBOL(b, key, val) \
   bson_append_symbol (b, key, (int) strlen (key), val, (int) strlen (val))
#define BSON_APPEND_TIME_T(b, key, val) \
   bson_append_time_t (b, key, (int) strlen (key), val)
#define BSON_APPEND_TIMEVAL(b, key, val) \
   bson_append_timeval (b, key, (int) strlen (key), val)
#define BSON_APPEND_DATE_TIME(b, key, val) \
   bson_append_date_time (b, key, (int) strlen (key), val)
#define BSON_APPEND_TIMESTAMP(b, key, val, inc) \
   bson_append_timestamp (b, key, (int) strlen (key), val, inc)
#define BSON_APPEND_UNDEFINED(b, key) \
   bson_append_undefined (b, key, (int) strlen (key))
#define BSON_APPEND_VALUE(b, key, val) \
   bson_append_value (b, key, (int) strlen (key), (val))
typedef struct {
   uint32_t flags;       /* Internal flags for the bson_t. */
   uint32_t len;         /* Length of BSON data. */
   uint8_t padding[120]; /* Padding for stack allocation. */
} bson_t;
</pre>
<h3>Description</h3>
<p>The bson_t structure represents a BSON document. This structure manages the underlying BSON encoded buffer. For mutable documents, it can append new data to the document.</p> <h3>Performance Notes</h3>
<p>The bson_t structure attempts to use an inline allocation within the structure to speed up performance of small documents. When this internal buffer has been exhausted, a heap allocated buffer will be dynamically allocated. Therefore, it is essential to call bson_destroy() on allocated documents.</p> <h3>Duplicate Keys</h3>
<p>The BSON specification &lt;https://bsonspec.org&gt; allows BSON documents to have duplicate keys. Documents are stored as an ordered list of key-value pairs. A bson_t may contain duplicate keys. Applications should refrain from generating such documents, because MongoDB server behavior is undefined when a BSON document contains duplicate keys.</p> <h3>Example</h3> 
<pre>static void
create_on_heap (void)
{
   bson_t *b = bson_new ();
   BSON_APPEND_INT32 (b, &quot;foo&quot;, 123);
   BSON_APPEND_UTF8 (b, &quot;bar&quot;, &quot;foo&quot;);
   BSON_APPEND_DOUBLE (b, &quot;baz&quot;, 1.23f);
   bson_destroy (b);
}
</pre>
<h3>bson_t lifetimes</h3>
<p>A bson_t may contain its data directly or may contain pointers to heap-allocated memory. Overwriting an existing bson_t or allowing a stack-allocated bson_t to go out of scope may cause a memory leak. A bson_t should always be destroyed with bson_destroy().</p> <h3>bson_t out parameters</h3>
<p>A bson_t pointer used as an out parameter must point to valid overwritable storage for a new bson_t which must be one of:</p> <dl> 
<dt>1.</dt> 
<dd>Uninitialized storage for a bson_t.</dd> 
<dt>2.</dt> 
<dd>A zero-initialized bson_t object.</dd> 
<dt>3.</dt> 
<dd>A bson_t object initialized with <b>BSON_INITIALIZER</b>.</dd> 
<dt>4.</dt> 
<dd>A bson_t object not created with bson_new() that was destroyed with bson_destroy().</dd>
</dl><p>This can be on the stack:</p> 
<pre>bson_t stack_doc = BSON_INITIALIZER;
example_get_doc (&amp;stack_doc);
bson_destroy (&amp;stack_doc);
</pre>
<p>Or on the heap:</p> 
<pre>bson_t *heap_doc = bson_malloc (sizeof (bson_t));
example_get_doc (heap_doc);
bson_destroy (heap_doc);
bson_free (heap_doc);
</pre>
<p>Omitting bson_destroy() in either case may cause memory leaks.</p>
<p><b>Warning:</b></p> <p>Passing a bson_t pointer obtained from bson_new() as an out parameter will result in a leak of the bson_t struct.</p> 
<pre>bson_t *heap_doc = bson_new ();
example_get_doc (heap_doc);
bson_destroy (heap_doc); // Leaks the `bson_t` struct!
</pre>
<h3>bson_array_builder_t</h3> 
<pre>typedef struct _bson_array_builder_t bson_array_builder_t;
</pre>
<p><b>bson_array_builder_t</b> may be used to build BSON arrays. <b>bson_array_builder_t</b> internally tracks and uses the array index as a key (&quot;0&quot;, &quot;1&quot;, &quot;2&quot;, ...) when appending elements.</p> <h3>Appending an array value</h3> 
<pre>typedef struct _bson_array_builder_t bson_array_builder_t;
bool
bson_append_array_builder_begin (bson_t *bson,
                                 const char *key,
                                 int key_length,
                                 bson_array_builder_t **child);
bool
bson_append_array_builder_end (bson_t *bson, bson_array_builder_t *child);
#define BSON_APPEND_ARRAY_BUILDER_BEGIN(b, key, child) \
  bson_append_array_builder_begin (b, key, (int) strlen (key), child)
</pre>
<p><b>bson_append_array_builder_begin</b> may be used to append an array as a value. Example:</p> 
<pre>bson_t parent = BSON_INITIALIZER;
bson_array_builder_t *bab;
bson_append_array_builder_begin(&amp;parent, &quot;foo&quot;, 3, &amp;bab);
bson_array_builder_append_int32(bab, 9);
bson_array_builder_append_int32(bab, 8);
bson_array_builder_append_int32(bab, 7);
bson_append_array_builder_end(&amp;parent, bab);
char *str = bson_as_relaxed_extended_json(&amp;parent, NULL);
printf(&quot;%s\n&quot;, str); // Prints: { &quot;foo&quot; : [ 9, 8, 7 ] }
bson_free(str);
bson_destroy(&amp;parent);
</pre>
<h3>Creating a top-level array</h3> 
<pre>bson_array_builder_t * bson_array_builder_new (void);
bool
bson_array_builder_build (bson_array_builder_t *bab, bson_t *out);
void
bson_array_builder_destroy (bson_array_builder_t *bab);
</pre>
<p><b>bson_array_builder_new</b> and <b>bson_array_builder_build</b> may be used to build a top-level BSON array. <b>bson_array_builder_build</b> initializes and moves BSON data to <b>out</b>. The <b>bson_array_builder_t</b> may be reused and will start appending a new array at index &quot;0&quot;:</p>
<p>Example:</p> 
<pre>bson_t out;
bson_array_builder_t *bab = bson_array_builder_new();
bson_array_builder_append_int32(bab, 9);
bson_array_builder_append_int32(bab, 8);
bson_array_builder_append_int32(bab, 7);
bson_array_builder_build(bab, &amp;out);
char *str = bson_array_as_relaxed_extended_json(&amp;out, NULL);
printf(&quot;%s\n&quot;, str); // Prints: [ 9, 8, 7 ]
bson_free(str);
bson_array_builder_destroy(bab);
</pre>
<h3>Appending values to an array</h3>
<p><b>bson_array_builder_append_*</b> functions are provided to append values to a BSON array. The <b>bson_array_builder_append_*</b> functions internally use <b>bson_append_*</b> and provide the array index as a key:</p> 
<pre>bool
bson_array_builder_append_value (bson_array_builder_t *bab,
                                 const bson_value_t *value);
bool
bson_array_builder_append_array (bson_array_builder_t *bab,
                                 const bson_t *array);
bool
bson_array_builder_append_binary (bson_array_builder_t *bab,
                                  bson_subtype_t subtype,
                                  const uint8_t *binary,
                                  uint32_t length);
bool
bson_array_builder_append_binary_uninit (bson_array_builder_t *bab,
                                         bson_subtype_t subtype,
                                         uint8_t **binary,
                                         uint32_t length);
bool
bson_array_builder_append_bool (bson_array_builder_t *bab, bool value);
bool
bson_array_builder_append_code (bson_array_builder_t *bab,
                                const char *javascript);
bool
bson_array_builder_append_code_with_scope (bson_array_builder_t *bab,
                                           const char *javascript,
                                           const bson_t *scope);
bool
bson_array_builder_append_dbpointer (bson_array_builder_t *bab,
                                     const char *collection,
                                     const bson_oid_t *oid);
bool
bson_array_builder_append_double (bson_array_builder_t *bab, double value);
bool
bson_array_builder_append_document (bson_array_builder_t *bab,
                                    const bson_t *value);
bool
bson_array_builder_append_document_begin (bson_array_builder_t *bab,
                                          bson_t *child);
bool
bson_array_builder_append_document_end (bson_array_builder_t *bab,
                                        bson_t *child);
bool
bson_array_builder_append_int32 (bson_array_builder_t *bab, int32_t value);
bool
bson_array_builder_append_int64 (bson_array_builder_t *bab, int64_t value);
bool
bson_array_builder_append_decimal128 (bson_array_builder_t *bab,
                                      const bson_decimal128_t *value);
bool
bson_array_builder_append_iter (bson_array_builder_t *bab,
                                const bson_iter_t *iter);
bool
bson_array_builder_append_minkey (bson_array_builder_t *bab);
bool
bson_array_builder_append_maxkey (bson_array_builder_t *bab);
bool
bson_array_builder_append_null (bson_array_builder_t *bab);
bool
bson_array_builder_append_oid (bson_array_builder_t *bab,
                               const bson_oid_t *oid);
bool
bson_array_builder_append_regex (bson_array_builder_t *bab,
                                 const char *regex,
                                 const char *options);
bool
bson_array_builder_append_regex_w_len (bson_array_builder_t *bab,
                                      const char *regex,
                                      int regex_length,
                                      const char *options);
bool
bson_array_builder_append_utf8 (bson_array_builder_t *bab,
                                const char *value,
                                int length);
#define BSON_APPEND_ARRAY_BUILDER_APPEND_UTF8(b, value) bson_array_builder_append_utf8(b, value, (int)strlen(value))
bool
bson_array_builder_append_symbol (bson_array_builder_t *bab,
                                  const char *value,
                                  int length);
#define BSON_APPEND_ARRAY_BUILDER_APPEND_SYMBOL(b, value) bson_array_builder_append_symbol(b, value, (int)strlen(value))
bool
bson_array_builder_append_time_t (bson_array_builder_t *bab, time_t value);
bool
bson_array_builder_append_timeval (bson_array_builder_t *bab,
                                   struct timeval *value);
bool
bson_array_builder_append_date_time (bson_array_builder_t *bab, int64_t value);
bool
bson_array_builder_append_now_utc (bson_array_builder_t *bab);
bool
bson_array_builder_append_timestamp (bson_array_builder_t *bab,
                                     uint32_t timestamp,
                                     uint32_t increment);
bool
bson_array_builder_append_undefined (bson_array_builder_t *bab);
bool
bson_array_builder_append_array_builder_begin (bson_array_builder_t *bab,
                                               bson_array_builder_t **child);
bool
bson_array_builder_append_array_builder_end (bson_array_builder_t *bab,
                                             bson_array_builder_t *child);
</pre>
<h3>bson_context_t</h3>
<p>BSON OID Generation Context</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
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
bson_context_destroy (bson_context_t *context);
</pre>
<h3>Description</h3>
<p>The bson_context_t structure is context for generation of BSON Object IDs. This context allows overriding behavior of generating ObjectIDs. The flags <b>BSON_CONTEXT_NONE</b>, <b>BSON_CONTEXT_THREAD_SAFE</b>, and <b>BSON_CONTEXT_DISABLE_PID_CACHE</b> are the only ones used. The others have no effect.</p> <h3>Example</h3> 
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
<h3>bson_decimal128_t</h3>
<p>BSON Decimal128 Abstraction</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
#define BSON_DECIMAL128_STRING 43
#define BSON_DECIMAL128_INF &quot;Infinity&quot;
#define BSON_DECIMAL128_NAN &quot;NaN&quot;
typedef struct {
#if BSON_BYTE_ORDER == BSON_LITTLE_ENDIAN
   uint64_t low;
   uint64_t high;
#elif BSON_BYTE_ORDER == BSON_BIG_ENDIAN
   uint64_t high;
   uint64_t low;
#endif
} bson_decimal128_t;
</pre>
<h3>Description</h3>
<p>The bson_decimal128_t structure represents the IEEE-754 Decimal128 data type. The type <b>bson_decimal128_t</b> is an aggregate that contains two <b>uint64_t</b>s, named <b>high</b> and <b>low</b>. The declaration and layout order between them depends on the endian order of the target platform: <b>low</b> will always correspond to the low-order bits of the Decimal128 object, while <b>high</b> corresponds to the high-order bits. The <b>bson_decimal128_t</b> always has a size of sixteen (<b>16</b>), and can be bit-cast to/from a <b>_Decimal128</b>.</p> <h3>Example</h3> 
<pre>#include &lt;bson/bson.h&gt;
#include &lt;stdio.h&gt;
int
main (int argc, char *argv[])
{
   char string[BSON_DECIMAL128_STRING];
   bson_decimal128_t decimal128;
   bson_decimal128_from_string (&quot;100.00&quot;, &amp;decimal128);
   bson_decimal128_to_string (&amp;decimal128, string);
   printf (&quot;Decimal128 value: %s\n&quot;, string);
   return 0;
}
</pre>
<h3>bson_error_t</h3>
<p>BSON Error Encapsulation</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
typedef struct {
   uint32_t domain;
   uint32_t code;
   char message[504];
} bson_error_t;
</pre>
<h3>Description</h3>
<p>The bson_error_t structure is used as an out-parameter to pass error information to the caller. It should be stack-allocated and does not requiring freeing.</p>
<p>See Handling Errors &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libbson/tutorials/errors/&gt;.</p> <h3>Example</h3> 
<pre>bson_reader_t *reader;
bson_error_t error;
reader = bson_reader_new_from_file (&quot;dump.bson&quot;, &amp;error);
if (!reader) {
   fprintf (
      stderr, &quot;ERROR: %d.%d: %s\n&quot;, error.domain, error.code, error.message);
}
</pre>
<h3>bson_iter_t</h3>
<p>BSON Document Iterator</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
#define BSON_ITER_HOLDS_DOUBLE(iter) /* ... */
#define BSON_ITER_HOLDS_UTF8(iter) /* ... */
#define BSON_ITER_HOLDS_DOCUMENT(iter) /* ... */
#define BSON_ITER_HOLDS_ARRAY(iter) /* ... */
#define BSON_ITER_HOLDS_BINARY(iter) /* ... */
#define BSON_ITER_HOLDS_VECTOR(iter) /* ... */
#define BSON_ITER_HOLDS_VECTOR_INT8(iter) /* ... */
#define BSON_ITER_HOLDS_VECTOR_FLOAT32(iter) /* ... */
#define BSON_ITER_HOLDS_VECTOR_PACKED_BIT(iter) /* ... */
#define BSON_ITER_HOLDS_UNDEFINED(iter) /* ... */
#define BSON_ITER_HOLDS_OID(iter) /* ... */
#define BSON_ITER_HOLDS_BOOL(iter) /* ... */
#define BSON_ITER_HOLDS_DATE_TIME(iter) /* ... */
#define BSON_ITER_HOLDS_NULL(iter) /* ... */
#define BSON_ITER_HOLDS_REGEX(iter) /* ... */
#define BSON_ITER_HOLDS_DBPOINTER(iter) /* ... */
#define BSON_ITER_HOLDS_CODE(iter) /* ... */
#define BSON_ITER_HOLDS_SYMBOL(iter) /* ... */
#define BSON_ITER_HOLDS_CODEWSCOPE(iter) /* ... */
#define BSON_ITER_HOLDS_INT32(iter) /* ... */
#define BSON_ITER_HOLDS_TIMESTAMP(iter) /* ... */
#define BSON_ITER_HOLDS_INT64(iter) /* ... */
#define BSON_ITER_HOLDS_DECIMAL128(iter) /* ... */
#define BSON_ITER_HOLDS_MAXKEY(iter) /* ... */
#define BSON_ITER_HOLDS_MINKEY(iter) /* ... */
#define BSON_ITER_HOLDS_INT(iter) \
   (BSON_ITER_HOLDS_INT32 (iter) || BSON_ITER_HOLDS_INT64 (iter))
#define BSON_ITER_HOLDS_NUMBER(iter) \
   (BSON_ITER_HOLDS_INT (iter) || BSON_ITER_HOLDS_DOUBLE (iter))
#define BSON_ITER_IS_KEY(iter, key) \
   (0 == strcmp ((key), bson_iter_key ((iter))))
typedef struct {
   /*&lt; private &gt;*/
} bson_iter_t;
</pre>
<h3>Description</h3>
<p>bson_iter_t is a structure used to iterate through the elements of a bson_t. It is meant to be used on the stack and can be discarded at any time as it contains no external allocation. The contents of the structure should be considered private and may change between releases, however the structure size will not change.</p>
<p>The bson_t <i>MUST</i> be valid for the lifetime of the iter and it is an error to modify the bson_t while using the iter.</p> <h3>Examples</h3> 
<pre>bson_iter_t iter;
if (bson_iter_init (&amp;iter, my_bson_doc)) {
   while (bson_iter_next (&amp;iter)) {
      printf (&quot;Found a field named: %s\n&quot;, bson_iter_key (&amp;iter));
   }
}
</pre>

<pre>bson_iter_t iter;
if (bson_iter_init (&amp;iter, my_bson_doc) &amp;&amp; bson_iter_find (&amp;iter, &quot;my_field&quot;)) {
   printf (&quot;Found the field named: %s\n&quot;, bson_iter_key (&amp;iter));
}
</pre>

<pre>bson_iter_t iter;
bson_iter_t sub_iter;
if (bson_iter_init_find (&amp;iter, my_bson_doc, &quot;mysubdoc&quot;) &amp;&amp;
    (BSON_ITER_HOLDS_DOCUMENT (&amp;iter) || BSON_ITER_HOLDS_ARRAY (&amp;iter)) &amp;&amp;
    bson_iter_recurse (&amp;iter, &amp;sub_iter)) {
   while (bson_iter_next (&amp;sub_iter)) {
      printf (&quot;Found key \&quot;%s\&quot; in sub document.\n&quot;, bson_iter_key (&amp;sub_iter));
   }
}
</pre>

<pre>bson_iter_t iter;
if (bson_iter_init (&amp;iter, my_doc) &amp;&amp;
    bson_iter_find_descendant (&amp;iter, &quot;a.b.c.d&quot;, &amp;sub_iter)) {
   printf (&quot;The type of a.b.c.d is: %d\n&quot;, (int) bson_iter_type (&amp;sub_iter));
}
</pre>
<h3>bson_json_reader_t</h3>
<p>Bulk JSON to BSON conversion</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
typedef struct _bson_json_reader_t bson_json_reader_t;
typedef enum {
   BSON_JSON_ERROR_READ_CORRUPT_JS = 1,
   BSON_JSON_ERROR_READ_INVALID_PARAM,
   BSON_JSON_ERROR_READ_CB_FAILURE,
} bson_json_error_code_t;
</pre>
<h3>Description</h3>
<p>The bson_json_reader_t structure is used for reading a sequence of JSON documents and transforming them to bson_t documents.</p>
<p>This can often be useful if you want to perform bulk operations that are defined in a file containing JSON documents.</p>
<p><b>Tip:</b></p> <p>bson_json_reader_t works upon JSON documents formatted in MongoDB extended JSON &lt;https://www.mongodb.com/docs/manual/reference/mongodb-extended-json/&gt; format.</p><h3>Example</h3> 
<pre>/*
 * Copyright 2009-present MongoDB, Inc.
 *
 * Licensed under the Apache License, Version 2.0 (the &quot;License&quot;);
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *   http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an &quot;AS IS&quot; BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
/*
 * This program will print each JSON document contained in the provided files
 * as a BSON string to STDOUT.
 */
#include &lt;bson/bson.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;stdio.h&gt;
int
main (int argc, char *argv[])
{
   bson_json_reader_t *reader;
   bson_error_t error;
   const char *filename;
   bson_t doc = BSON_INITIALIZER;
   int i;
   int b;
   /*
    * Print program usage if no arguments are provided.
    */
   if (argc == 1) {
      fprintf (stderr, &quot;usage: %s FILE...\n&quot;, argv[0]);
      return 1;
   }
   /*
    * Process command line arguments expecting each to be a filename.
    */
   for (i = 1; i &lt; argc; i++) {
      filename = argv[i];
      /*
       * Open the filename provided in command line arguments.
       */
      if (0 == strcmp (filename, &quot;-&quot;)) {
         reader = bson_json_reader_new_from_fd (STDIN_FILENO, false);
      } else {
         if (!(reader = bson_json_reader_new_from_file (filename, &amp;error))) {
            fprintf (
               stderr, &quot;Failed to open \&quot;%s\&quot;: %s\n&quot;, filename, error.message);
            continue;
         }
      }
      /*
       * Convert each incoming document to BSON and print to stdout.
       */
      while ((b = bson_json_reader_read (reader, &amp;doc, &amp;error))) {
         if (b &lt; 0) {
            fprintf (stderr, &quot;Error in json parsing:\n%s\n&quot;, error.message);
            abort ();
         }
         if (fwrite (bson_get_data (&amp;doc), 1, doc.len, stdout) != doc.len) {
            fprintf (stderr, &quot;Failed to write to stdout, exiting.\n&quot;);
            exit (1);
         }
         bson_reinit (&amp;doc);
      }
      bson_json_reader_destroy (reader);
      bson_destroy (&amp;doc);
   }
   return 0;
}
</pre>
<h3>bson_oid_t</h3>
<p>BSON ObjectID Abstraction</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
typedef struct {
   uint8_t bytes[12];
} bson_oid_t;
</pre>
<h3>Description</h3>
<p>The bson_oid_t structure contains the 12-byte ObjectId notation defined by the BSON ObjectID specification &lt;https://www.mongodb.com/docs/manual/reference/object-id/&gt;.</p>
<p>ObjectId is a 12-byte BSON type, constructed using:</p> <ul> <li>a 4-byte value representing the seconds since the Unix epoch (in Big Endian).</li> <li>a 5-byte random value.</li> <li>a 3-byte counter (Big Endian), starting with a random value.</li>
</ul><h3>String Conversion</h3>
<p>You can convert an Object ID to a string using bson_oid_to_string() and back with bson_oid_init_from_string().</p> <h3>Hashing</h3>
<p>A bson_oid_t can be used in hashtables using the function bson_oid_hash() and bson_oid_equal().</p> <h3>Comparing</h3>
<p>A bson_oid_t can be compared to another using bson_oid_compare() for <b>qsort()</b> style comparing and bson_oid_equal() for direct equality.</p> <h3>Validating</h3>
<p>You can validate that a string containing a hex-encoded ObjectID is valid using the function bson_oid_is_valid().</p> <h3>Example</h3> 
<pre>#include &lt;bson/bson.h&gt;
#include &lt;stdio.h&gt;
int
main (int argc, char *argv[])
{
   bson_oid_t oid;
   char str[25];
   bson_oid_init (&amp;oid, NULL);
   bson_oid_to_string (&amp;oid, str);
   printf (&quot;%s\n&quot;, str);
   if (bson_oid_is_valid (str, sizeof str)) {
      bson_oid_init_from_string (&amp;oid, str);
   }
   printf (&quot;The UNIX time was: %u\n&quot;, (unsigned) bson_oid_get_time_t (&amp;oid));
   return 0;
}
</pre>
<h3>bson_reader_t</h3>
<p>Streaming BSON Document Reader</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
typedef struct _bson_reader_t bson_reader_t;
bson_reader_t *
bson_reader_new_from_handle (void *handle,
                             bson_reader_read_func_t rf,
                             bson_reader_destroy_func_t df);
bson_reader_t *
bson_reader_new_from_fd (int fd, bool close_on_destroy);
bson_reader_t *
bson_reader_new_from_file (const char *path, bson_error_t *error);
bson_reader_t *
bson_reader_new_from_data (const uint8_t *data, size_t length);
void
bson_reader_destroy (bson_reader_t *reader);
</pre>
<h3>Description</h3>
<p>bson_reader_t is a structure used for reading a sequence of BSON documents. The sequence can come from a file-descriptor, memory region, or custom callbacks.</p> <h3>Example</h3> 
<pre>/*
 * Copyright 2009-present MongoDB, Inc.
 *
 * Licensed under the Apache License, Version 2.0 (the &quot;License&quot;);
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *   http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an &quot;AS IS&quot; BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
/*
 * This program will print each BSON document contained in the provided files
 * as a JSON string to STDOUT.
 */
#include &lt;bson/bson.h&gt;
#include &lt;stdio.h&gt;
int
main (int argc, char *argv[])
{
   bson_reader_t *reader;
   const bson_t *b;
   bson_error_t error;
   const char *filename;
   char *str;
   int i;
   /*
    * Print program usage if no arguments are provided.
    */
   if (argc == 1) {
      fprintf (stderr, &quot;usage: %s [FILE | -]...\nUse - for STDIN.\n&quot;, argv[0]);
      return 1;
   }
   /*
    * Process command line arguments expecting each to be a filename.
    */
   for (i = 1; i &lt; argc; i++) {
      filename = argv[i];
      if (strcmp (filename, &quot;-&quot;) == 0) {
         reader = bson_reader_new_from_fd (STDIN_FILENO, false);
      } else {
         if (!(reader = bson_reader_new_from_file (filename, &amp;error))) {
            fprintf (
               stderr, &quot;Failed to open \&quot;%s\&quot;: %s\n&quot;, filename, error.message);
            continue;
         }
      }
      /*
       * Convert each incoming document to JSON and print to stdout.
       */
      while ((b = bson_reader_read (reader, NULL))) {
         str = bson_as_canonical_extended_json (b, NULL);
         fprintf (stdout, &quot;%s\n&quot;, str);
         bson_free (str);
      }
      /*
       * Cleanup after our reader, which closes the file descriptor.
       */
      bson_reader_destroy (reader);
   }
   return 0;
}
</pre>
<h3>Character and String Routines</h3>
<p>We provide a small number of character and string routines to substitute for those that are not available on all platforms, and routines to make UTF-8 character manipulation convenient.</p> <h3>bson_subtype_t</h3>
<p>Binary Field Subtype</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
typedef enum {
   BSON_SUBTYPE_BINARY = 0x00,
   BSON_SUBTYPE_FUNCTION = 0x01,
   BSON_SUBTYPE_BINARY_DEPRECATED = 0x02,
   BSON_SUBTYPE_UUID_DEPRECATED = 0x03,
   BSON_SUBTYPE_UUID = 0x04,
   BSON_SUBTYPE_MD5 = 0x05,
   BSON_SUBTYPE_COLUMN = 0x07,
   BSON_SUBTYPE_SENSITIVE = 0x08,
   BSON_SUBTYPE_VECTOR = 0x09,
   BSON_SUBTYPE_USER = 0x80,
} bson_subtype_t;
</pre>
<h3>Description</h3>
<p>This enumeration contains the various subtypes that may be used in a binary field. See &lt;http://bsonspec.org&gt; for more information.</p> <h3>Example</h3> 
<pre>bson_t doc = BSON_INITIALIZER;
BSON_APPEND_BINARY (&amp;doc, &quot;binary&quot;, BSON_SUBTYPE_BINARY, data, data_len);
</pre>
<h3>bson_type_t</h3>
<p>BSON Type Enumeration</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
typedef enum {
   BSON_TYPE_EOD = 0x00,
   BSON_TYPE_DOUBLE = 0x01,
   BSON_TYPE_UTF8 = 0x02,
   BSON_TYPE_DOCUMENT = 0x03,
   BSON_TYPE_ARRAY = 0x04,
   BSON_TYPE_BINARY = 0x05,
   BSON_TYPE_UNDEFINED = 0x06,
   BSON_TYPE_OID = 0x07,
   BSON_TYPE_BOOL = 0x08,
   BSON_TYPE_DATE_TIME = 0x09,
   BSON_TYPE_NULL = 0x0A,
   BSON_TYPE_REGEX = 0x0B,
   BSON_TYPE_DBPOINTER = 0x0C,
   BSON_TYPE_CODE = 0x0D,
   BSON_TYPE_SYMBOL = 0x0E,
   BSON_TYPE_CODEWSCOPE = 0x0F,
   BSON_TYPE_INT32 = 0x10,
   BSON_TYPE_TIMESTAMP = 0x11,
   BSON_TYPE_INT64 = 0x12,
   BSON_TYPE_DECIMAL128 = 0x13,
   BSON_TYPE_MAXKEY = 0x7F,
   BSON_TYPE_MINKEY = 0xFF,
} bson_type_t;
</pre>
<h3>Description</h3>
<p>The bson_type_t enumeration contains all of the types from the BSON Specification &lt;http://bsonspec.org&gt;. It can be used to determine the type of a field at runtime.</p> <h3>Example</h3> 
<pre>bson_iter_t iter;
if (bson_iter_init_find (&amp;iter, doc, &quot;foo&quot;) &amp;&amp;
    (BSON_TYPE_INT32 == bson_iter_type (&amp;iter))) {
   printf (&quot;'foo' is an int32.\n&quot;);
}
</pre>
<h3>bson_unichar_t</h3>
<p>Unicode Character Abstraction</p> <h3>Synopsis</h3> 
<pre>typedef uint32_t bson_unichar_t;
</pre>
<h3>Description</h3>
<p>bson_unichar_t provides an abstraction on a single unicode character. It is the 32-bit representation of a character. As UTF-8 can contain multi-byte characters, this should be used when iterating through UTF-8 text.</p> <h3>Example</h3> 
<pre>static void
print_each_char (const char *str)
{
   bson_unichar_t c;
   for (; *str; str = bson_utf8_next_char (str)) {
      c = bson_utf8_get_char (str);
      printf (&quot;The numberic value is %u.\n&quot;, (unsigned) c);
   }
}
</pre>
<h3>bson_validate_flags_t</h3>
<p>Document validation options</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson-types.h&gt;
typedef enum {
  BSON_VALIDATE_NONE = 0,
  BSON_VALIDATE_UTF8 = (1 &lt;&lt; 0),
  BSON_VALIDATE_DOLLAR_KEYS = (1 &lt;&lt; 1),
  BSON_VALIDATE_DOT_KEYS = (1 &lt;&lt; 2),
  BSON_VALIDATE_UTF8_ALLOW_NULL = (1 &lt;&lt; 3),
  BSON_VALIDATE_EMPTY_KEYS = (1 &lt;&lt; 4),
  BSON_VALIDATE_CORRUPT = (1 &lt;&lt; 5),
} bson_validate_flags_t;
</pre>
<h3>Description</h3>
<p><b>bson_validate_flags_t</b> is a set of binary flags which may be combined to specify a level of BSON document validation.</p>
<p>A value of <b>0</b>, <b>false</b>, or <b>BSON_VALIDATE_NONE</b> equivalently requests the minimum applicable level of validation.</p>
<p>In the context of validation APIs bson_validate(), bson_validate_with_error(), and bson_validate_with_error_and_offset() the minimum validation still guarantees that a document can be successfully traversed by bson_iter_visit_all().</p>
<p>Higher level APIs using this type may have different minimum validation levels. For example, <b>libmongoc</b> functions that take <b>bson_validate_flags_t</b> use <b>0</b> to mean the document contents are not visited and malformed headers will not be detected by the client.</p>
<p>Each defined flag aside from <b>BSON_VALIDATE_NONE</b> describes an optional validation feature that may be enabled, alone or in combination with other features:</p> <ul> <li><b>BSON_VALIDATE_NONE</b> Minimum level of validation; in <b>libbson</b>, validates element headers.</li> <li><b>BSON_VALIDATE_UTF8</b> All keys and string values are checked for invalid UTF-8.</li> <li><b>BSON_VALIDATE_UTF8_ALLOW_NULL</b> String values are allowed to have embedded NULL bytes. This has no effect unless <b>BSON_VALIDATE_UTF8</b> is also passed.</li> <li><b>BSON_VALIDATE_DOLLAR_KEYS</b> Prohibit keys that start with <b>$</b> outside of a &quot;DBRef&quot; subdocument.</li> <li><b>BSON_VALIDATE_DOT_KEYS</b> Prohibit keys that contain <b>.</b> anywhere in the string.</li> <li><b>BSON_VALIDATE_EMPTY_KEYS</b> Prohibit zero-length keys.</li> <li><b>BSON_VALIDATE_CORRUPT</b> is not a control flag, but is used as an error code when a validation routine encounters corrupt BSON data.</li>
</ul><p><b>See also:</b></p> <pre>bson_validate(), bson_validate_with_error(), bson_validate_with_error_and_offset().</pre>

<pre>bson_visitor_t can be used for custom validation, Example Custom Validation.</pre>

<h3>bson_value_t</h3>
<p>BSON Boxed Container Type</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
typedef struct _bson_value_t {
   bson_type_t value_type;
   union {
      bson_oid_t v_oid;
      int64_t v_int64;
      int32_t v_int32;
      int8_t v_int8;
      double v_double;
      bool v_bool;
      int64_t v_datetime;
      struct {
         uint32_t timestamp;
         uint32_t increment;
      } v_timestamp;
      struct {
         uint32_t len;
         char *str;
      } v_utf8;
      struct {
         uint32_t data_len;
         uint8_t *data;
      } v_doc;
      struct {
         uint32_t data_len;
         uint8_t *data;
         bson_subtype_t subtype;
      } v_binary;
      struct {
         char *regex;
         char *options;
      } v_regex;
      struct {
         char *collection;
         uint32_t collection_len;
         bson_oid_t oid;
      } v_dbpointer;
      struct {
         uint32_t code_len;
         char *code;
      } v_code;
      struct {
         uint32_t code_len;
         char *code;
         uint32_t scope_len;
         uint8_t *scope_data;
      } v_codewscope;
      struct {
         uint32_t len;
         char *symbol;
      } v_symbol;
      bson_decimal128_t v_decimal128;
   } value;
} bson_value_t;
</pre>
<h3>Description</h3>
<p>The bson_value_t structure is a boxed type for encapsulating a runtime determined type.</p> <h3>Example</h3> 
<pre>const bson_value_t *value;
value = bson_iter_value (&amp;iter);
if (value-&gt;value_type == BSON_TYPE_INT32) {
   printf (&quot;%d\n&quot;, value-&gt;value.v_int32);
}
</pre>
<h3>bson_visitor_t</h3> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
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
   /* normal field with deprecated &quot;Undefined&quot; BSON type */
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
} bson_visitor_t bson_visitor_t;
</pre>
<h3>Description</h3>
<p>The bson_visitor_t structure provides a series of callbacks that can be called while iterating a BSON document. This may simplify the conversion of a bson_t to a higher level language structure.</p>
<p>If the optional callback <b>visit_unsupported_type</b> is set, it is called instead of <b>visit_corrupt</b> in the specific case of an unrecognized field type. (Parsing is aborted in either case.) Use this callback to report an error like &quot;unrecognized type&quot; instead of simply &quot;corrupt BSON&quot;. This future-proofs code that may use an older version of libbson to parse future BSON formats.</p> <h3>Basic Example</h3> 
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
<p>The example below demonstrates how to set your own callbacks to provide information about the location of corrupt or unsupported BSON document entries.</p> <h3>Example Corruption Check</h3> 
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
<p>The example below demonstrates how to use a visitor to validate a BSON document's maximum depth.</p> <h3>Example Custom Validation</h3>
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
<h3>bson_writer_t</h3>
<p>Bulk BSON serialization Abstraction</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
typedef struct _bson_writer_t bson_writer_t;
bson_writer_t *
bson_writer_new (uint8_t **buf,
                 size_t *buflen,
                 size_t offset,
                 bson_realloc_func realloc_func,
                 void *realloc_func_ctx);
void
bson_writer_destroy (bson_writer_t *writer);
</pre>
<h3>Description</h3>
<p>The bson_writer_t API provides an abstraction for serializing many BSON documents to a single memory region. The memory region may be dynamically allocated and re-allocated as more memory is demanded. This can be useful when building network packets from a high-level language. For example, you can serialize a Python Dictionary directly to a single buffer destined for a TCP packet.</p> <h3>Example</h3> 
<pre>#include &lt;bson/bson.h&gt;
int
main (int argc, char *argv[])
{
   bson_writer_t *writer;
   uint8_t *buf = NULL;
   size_t buflen = 0;
   bson_t *doc;
   writer = bson_writer_new (&amp;buf, &amp;buflen, 0, bson_realloc_ctx, NULL);
   for (int i = 0; i &lt; 1000; i++) {
      bson_writer_begin (writer, &amp;doc);
      BSON_APPEND_INT32 (doc, &quot;i&quot;, i);
      bson_writer_end (writer);
   }
   bson_writer_destroy (writer);
   bson_free (buf);
   return 0;
}
</pre>
<h3>System Clock</h3>
<p>BSON Clock Abstraction</p> <h3>Synopsis</h3> 
<pre>int64_t
bson_get_monotonic_time (void);
int
bson_gettimeofday (struct timeval *tv);
</pre>
<h3>Description</h3>
<p>The clock abstraction in Libbson provides a cross-platform way to handle timeouts within the BSON library. It abstracts the differences in implementations of <b>gettimeofday()</b> as well as providing a monotonic (incrementing only) clock in microseconds.</p> <h3>Memory Management</h3>
<p>BSON Memory Abstraction.</p> <h3>Description</h3>
<p>Libbson contains a lightweight memory abstraction to make portability to new platforms easier. Additionally, it helps us integrate with interesting higher-level languages. One caveat, however, is that Libbson is not designed to deal with Out of Memory (OOM) situations. Doing so requires extreme diligence throughout the application stack that has rarely been implemented correctly. This may change in the future. As it stands now, Libbson will <b>abort()</b> under OOM situations.</p>
<p>To aid in language binding integration, Libbson allows for setting a custom memory allocator via bson_mem_set_vtable(). This allocation may be reversed via bson_mem_restore_vtable().</p> <h3>BSON Binary Vector subtype</h3>
<p>In Libbson, we use the term <i>Vector</i> to refer to a data representation for compact storage of uniform elements, defined by the BSON Binary Subtype 9 - Vector &lt;https://github.com/mongodb/specifications/blob/master/source/bson-binary-vector/bson-binary-vector.md&gt; specification.</p>
<p>Libbson includes API support for Vectors:</p> <ul> <li>The <i>view</i> APIs provide an efficient way to access elements of Vector fields that reside within bson_t storage.</li> <li>Integration between <i>views</i> and other Libbson features: append, array builder, iter.</li> <li>Vectors can be converted to and from a plain BSON Array, subject to the specification's type conversion rules.</li>
</ul><p>The specification currently defines three element types, which Libbson interprets as:</p> <ul> <li><b>int8</b>: signed integer elements, equivalent to C <b>int8_t</b>.</li> <li><b>float32</b>: IEEE 754 floating point, 32 bits per element, least-significant byte first. After alignment and byte swapping, elements are equivalent to C <b>float</b>.</li> <li><b>packed_bit</b>: single-bit integer elements, packed most-significant bit first. Accessible in packed form as C <b>uint8_t</b> or as unpacked elements using C <b>bool</b>.</li>
</ul><h3>Vector Views</h3> <h3>bson_vector_int8_view_t</h3>
<p>A reference to mutable non-owned BSON Binary data holding a valid Vector of <b>int8</b> element type.</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
typedef struct bson_vector_int8_view_t {
   /*&lt; private &gt;*/
} bson_vector_int8_view_t;
</pre>
<h3>Description</h3>
<p>bson_vector_int8_view_t is a structure that acts as an opaque reference to a block of memory that has been validated as an <b>int8</b> vector.</p>
<p>It is meant to be passed by value and can be discarded at any time. The contents of the structure should be considered private.</p>
<p>The bson_t <i>MUST</i> be valid for the lifetime of the view and it is an error to modify the bson_t while using the view.</p> <h3>Example</h3> 
<pre>static const int8_t values[] = {1, 2, 3};
const size_t values_count = sizeof values / sizeof values[0];
bson_vector_int8_view_t view;
BSON_ASSERT (BSON_APPEND_VECTOR_INT8_UNINIT (&amp;doc, &quot;vector&quot;, values_count, &amp;view));
BSON_ASSERT (bson_vector_int8_view_write (view, values, values_count, 0));
</pre>
<p><b>See also:</b></p> <pre>bson_append_vector_int8_uninit()
bson_vector_int8_const_view_t</pre>

<h3>bson_vector_int8_const_view_t</h3>
<p>A reference to non-owned const BSON Binary data holding a valid Vector of <b>int8</b> element type.</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
typedef struct bson_vector_int8_const_view_t {
   /*&lt; private &gt;*/
} bson_vector_int8_const_view_t;
</pre>
<h3>Description</h3>
<p>bson_vector_int8_const_view_t is a structure that acts as an opaque const reference to a block of memory that has been validated as an <b>int8</b> vector.</p>
<p>It is meant to be passed by value and can be discarded at any time. The contents of the structure should be considered private.</p>
<p>The bson_t <i>MUST</i> be valid for the lifetime of the view and it is an error to modify the bson_t while using the view.</p> <h3>Example</h3> 
<pre>bson_iter_t iter;
bson_vector_int8_const_view_t view;
if (bson_iter_init_find (&amp;iter, &amp;doc, &quot;vector&quot;) &amp;&amp; bson_vector_int8_const_view_from_iter (&amp;view, &amp;iter)) {
  size_t length = bson_vector_int8_const_view_length (view);
  printf (&quot;Elements in 'vector':\n&quot;);
  for (size_t i = 0; i &lt; length; i++) {
    int8_t element;
    BSON_ASSERT (bson_vector_int8_const_view_read (view, &amp;element, 1, i));
    printf (&quot; [%d] = %d\n&quot;, (int) i, (int) element);
  }
}
</pre>
<p><b>See also:</b></p> <pre>bson_vector_int8_view_t</pre>

<h3>bson_vector_float32_view_t</h3>
<p>A reference to mutable non-owned BSON Binary data holding a valid Vector of <b>float32</b> element type.</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
typedef struct bson_vector_float32_view_t {
   /*&lt; private &gt;*/
} bson_vector_float32_view_t;
</pre>
<h3>Description</h3>
<p>bson_vector_float32_view_t is a structure that acts as an opaque reference to a block of memory that has been validated as a <b>float32</b> vector.</p>
<p>It is meant to be passed by value and can be discarded at any time. The contents of the structure should be considered private.</p>
<p>The bson_t <i>MUST</i> be valid for the lifetime of the view and it is an error to modify the bson_t while using the view.</p> <h3>Example</h3> 
<pre>static const float values[] = {1.0f, 2.0f, 3.0f};
const size_t values_count = sizeof values / sizeof values[0];
bson_vector_float32_view_t view;
BSON_ASSERT (BSON_APPEND_VECTOR_FLOAT32_UNINIT (&amp;doc, &quot;vector&quot;, values_count, &amp;view));
BSON_ASSERT (bson_vector_float32_view_write (view, values, values_count, 0));
</pre>
<p><b>See also:</b></p> <pre>bson_append_vector_float32_uninit()
bson_vector_float32_const_view_t</pre>

<h3>bson_vector_float32_const_view_t</h3>
<p>A reference to non-owned const BSON Binary data holding a valid Vector of <b>float32</b> element type.</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
typedef struct bson_vector_float32_const_view_t {
   /*&lt; private &gt;*/
} bson_vector_float32_const_view_t;
</pre>
<h3>Description</h3>
<p>bson_vector_float32_const_view_t is a structure that acts as an opaque const reference to a block of memory that has been validated as a <b>float32</b> vector.</p>
<p>It is meant to be passed by value and can be discarded at any time. The contents of the structure should be considered private.</p>
<p>The bson_t <i>MUST</i> be valid for the lifetime of the view and it is an error to modify the bson_t while using the view.</p> <h3>Example</h3> 
<pre>bson_iter_t iter;
bson_vector_float32_const_view_t view;
if (bson_iter_init_find (&amp;iter, &amp;doc, &quot;vector&quot;) &amp;&amp; bson_vector_float32_const_view_from_iter (&amp;view, &amp;iter)) {
  size_t length = bson_vector_float32_const_view_length (view);
  printf (&quot;Elements in 'vector':\n&quot;);
  for (size_t i = 0; i &lt; length; i++) {
    float element;
    BSON_ASSERT (bson_vector_float32_const_view_read (view, &amp;element, 1, i));
    printf (&quot; [%d] = %f\n&quot;, (int) i, element);
  }
}
</pre>
<p><b>See also:</b></p> <pre>bson_vector_float32_view_t</pre>

<h3>bson_vector_packed_bit_view_t</h3>
<p>A reference to mutable non-owned BSON Binary data holding a valid Vector of <b>packed_bit</b> element type.</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
typedef struct bson_vector_packed_bit_view_t {
   /*&lt; private &gt;*/
} bson_vector_packed_bit_view_t;
</pre>
<h3>Description</h3>
<p>bson_vector_packed_bit_view_t is a structure that acts as an opaque reference to a block of memory that has been validated as a <b>packed_bit</b> vector.</p>
<p>It is meant to be passed by value and can be discarded at any time. The contents of the structure should be considered private.</p>
<p>The bson_t <i>MUST</i> be valid for the lifetime of the view and it is an error to modify the bson_t while using the view.</p> <h3>Example</h3> 
<pre>// Fill a new vector with individual boolean elements
{
    static const bool bool_values[] = {true, false, true, true, false};
    const size_t bool_values_count = sizeof bool_values / sizeof bool_values[0];
    bson_vector_packed_bit_view_t view;
    BSON_ASSERT (BSON_APPEND_VECTOR_PACKED_BIT_UNINIT (&amp;doc, &quot;from_bool&quot;, bool_values_count, &amp;view));
    BSON_ASSERT (bson_vector_packed_bit_view_pack_bool (view, bool_values, bool_values_count, 0));
}
// Fill another new vector with packed bytes
{
    static const uint8_t packed_bytes[] = {0xb0};
    const size_t unused_bits_count = 3;
    const size_t packed_values_count = sizeof packed_bytes * 8 - unused_bits_count;
    bson_vector_packed_bit_view_t view;
    BSON_ASSERT (BSON_APPEND_VECTOR_PACKED_BIT_UNINIT (&amp;doc, &quot;from_packed&quot;, packed_values_count, &amp;view));
    BSON_ASSERT (bson_vector_packed_bit_view_write_packed (view, packed_bytes, sizeof packed_bytes, 0));
}
// Compare both vectors. They match exactly.
{
    bson_iter_t from_bool_iter, from_packed_iter;
    BSON_ASSERT (bson_iter_init_find (&amp;from_bool_iter, &amp;doc, &quot;from_bool&quot;));
    BSON_ASSERT (bson_iter_init_find (&amp;from_packed_iter, &amp;doc, &quot;from_packed&quot;));
    BSON_ASSERT (bson_iter_binary_equal (&amp;from_bool_iter, &amp;from_packed_iter));
}
</pre>
<p><b>See also:</b></p> <pre>bson_append_vector_packed_bit_uninit()
bson_vector_packed_bit_const_view_t</pre>

<h3>bson_vector_packed_bit_const_view_t</h3>
<p>A reference to non-owned const BSON Binary data holding a valid Vector of <b>packed_bit</b> element type.</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
typedef struct bson_vector_packed_bit_const_view_t {
   /*&lt; private &gt;*/
} bson_vector_packed_bit_const_view_t;
</pre>
<h3>Description</h3>
<p>bson_vector_packed_bit_const_view_t is a structure that acts as an opaque const reference to a block of memory that has been validated as a <b>packed_bit</b> vector.</p>
<p>It is meant to be passed by value and can be discarded at any time. The contents of the structure should be considered private.</p>
<p>The bson_t <i>MUST</i> be valid for the lifetime of the view and it is an error to modify the bson_t while using the view.</p> <h3>Example</h3> 
<pre>bson_iter_t iter;
bson_vector_packed_bit_const_view_t view;
if (bson_iter_init_find (&amp;iter, &amp;doc, &quot;vector&quot;) &amp;&amp; bson_vector_packed_bit_const_view_from_iter (&amp;view, &amp;iter)) {
  size_t length = bson_vector_packed_bit_const_view_length (view);
  size_t length_bytes = bson_vector_packed_bit_const_view_length_bytes (view);
  size_t padding = bson_vector_packed_bit_const_view_padding (view);
  printf (&quot;Elements in 'vector':\n&quot;);
  for (size_t i = 0; i &lt; length; i++) {
    bool element;
    BSON_ASSERT (bson_vector_packed_bit_const_view_unpack_bool (view, &amp;element, 1, i));
    printf (&quot; elements[%d] = %d\n&quot;, (int) i, (int) element);
  }
  printf (&quot;Bytes in 'vector': (%d bits unused)\n&quot;, (int) padding);
  for (size_t i = 0; i &lt; length_bytes; i++) {
    uint8_t packed_byte;
    BSON_ASSERT (bson_vector_packed_bit_const_view_read_packed (view, &amp;packed_byte, 1, i));
    printf (&quot; bytes[%d] = 0x%02x\n&quot;, (int) i, (unsigned) packed_byte);
  }
}
</pre>
<p><b>See also:</b></p> <pre>bson_vector_packed_bit_view_t</pre>

<h3>Integration</h3> <dl> 
<dt>•</dt> 
<dd>Allocating Vectors inside bson_t:</dd>
</dl> <h3>bson_append_vector_int8_uninit()</h3> <h3>Synopsis</h3> 
<pre>#define BSON_APPEND_VECTOR_INT8_UNINIT(b, key, count, view) \
   bson_append_vector_int8_uninit (b, key, (int) strlen (key), count, view)
bool
bson_append_vector_int8_uninit (bson_t *bson,
                                const char *key,
                                int key_length,
                                size_t element_count,
                                bson_vector_int8_view_t *view_out);
</pre>
<h3>Parameters</h3> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>element_count</b>: Number of elements to allocate space for.</li> <li><b>view_out</b>: Receives a bson_vector_int8_view_t with uninitialized elements.</li>
</ul><h3>Description</h3>
<p>Appends a new field to <b>bson</b> by allocating a Vector with the indicated number of <b>int8</b> elements. The elements will be uninitialized. On success, the caller must write every element in the Vector if the resulting bson_t is to be used.</p>
<p>The view written to <b>*view_out</b> is only valid until <b>bson</b> is otherwise modified or freed.</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX.</p> <h3>bson_append_vector_float32_uninit()</h3> <h3>Synopsis</h3> 
<pre>#define BSON_APPEND_VECTOR_FLOAT32_UNINIT(b, key, count, view) \
   bson_append_vector_float32_uninit (b, key, (int) strlen (key), count, view)
bool
bson_append_vector_float32_uninit (bson_t *bson,
                                   const char *key,
                                   int key_length,
                                   size_t element_count,
                                   bson_vector_float32_view_t *view_out);
</pre>
<h3>Parameters</h3> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>element_count</b>: Number of elements to allocate space for.</li> <li><b>view_out</b>: Receives a bson_vector_float32_view_t with uninitialized elements.</li>
</ul><h3>Description</h3>
<p>Appends a new field to <b>bson</b> by allocating a Vector with the indicated number of <b>float32</b> elements. The elements will be uninitialized. On success, the caller must write every element in the Vector if the resulting bson_t is to be used.</p>
<p>The view written to <b>*view_out</b> is only valid until <b>bson</b> is otherwise modified or freed.</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX.</p> <h3>bson_append_vector_packed_bit_uninit()</h3> <h3>Synopsis</h3> 
<pre>#define BSON_APPEND_VECTOR_PACKED_BIT_UNINIT(b, key, count, view) \
   bson_append_vector_packed_bit_uninit (b, key, (int) strlen (key), count, view)
bool
bson_append_vector_packed_bit_uninit (bson_t *bson,
                                      const char *key,
                                      int key_length,
                                      size_t element_count,
                                      bson_vector_packed_bit_view_t *view_out);
</pre>
<h3>Parameters</h3> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>element_count</b>: Number of elements to allocate space for.</li> <li><b>view_out</b>: Receives a bson_vector_packed_bit_view_t with uninitialized elements.</li>
</ul><h3>Description</h3>
<p>Appends a new field to <b>bson</b> by allocating a Vector with the indicated number of <b>packed_bit</b> elements. The elements will be uninitialized. On success, the caller must write every element in the Vector if the resulting bson_t is to be used.</p>
<p>The view written to <b>*view_out</b> is only valid until <b>bson</b> is otherwise modified or freed.</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX.</p>
<dl> 
<dt>•</dt> 
<dd>Accessing an existing Vector via bson_iter_t:</dd>
</dl> 
<pre>#define BSON_ITER_HOLDS_VECTOR(iter) /* ... */
#define BSON_ITER_HOLDS_VECTOR_INT8(iter) /* ... */
#define BSON_ITER_HOLDS_VECTOR_FLOAT32(iter) /* ... */
#define BSON_ITER_HOLDS_VECTOR_PACKED_BIT(iter) /* ... */
</pre>
<h3>Array Conversion</h3> <dl> 
<dt>•</dt> 
<dd>Polymorphic array-from-vector:</dd>
</dl> <h3>bson_append_array_from_vector()</h3> <h3>Synopsis</h3> 
<pre>#define BSON_APPEND_ARRAY_FROM_VECTOR(b, key, iter) \
   bson_append_array_from_vector (b, key, (int) strlen (key), iter)
bool
bson_append_array_from_vector (bson_t *bson,
                               const char *key,
                               int key_length,
                               const bson_iter_t *iter);
</pre>
<h3>Parameters</h3> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>iter</b>: A bson_iter_t pointing to any supported BSON Binary Vector subtype field.</li>
</ul><h3>Description</h3>
<p>Converts the Vector pointed to by <b>iter</b> into a plain BSON Array, written to <b>bson</b> under the name <b>key</b>.</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX, or if <b>iter</b> doesn't point to a valid recognized Vector type.</p>
<p><b>See also:</b></p> <pre>bson_array_builder_append_vector_elements()</pre>

<dl> 
<dt>•</dt> 
<dd>Type specific array-from-vector:</dd>
</dl> <h3>bson_append_array_from_vector_int8()</h3> <h3>Synopsis</h3> 
<pre>#define BSON_APPEND_ARRAY_FROM_VECTOR_INT8(b, key, view) \
   bson_append_array_from_vector_int8 (b, key, (int) strlen (key), view)
bool
bson_append_array_from_vector_int8 (bson_t *bson,
                                    const char *key,
                                    int key_length,
                                    bson_vector_int8_const_view_t view);
</pre>
<h3>Parameters</h3> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>view</b>: A bson_vector_int8_const_view_t pointing to validated <b>int8</b> BSON Binary Vector subtype data.</li>
</ul><h3>Description</h3>
<p>Converts the Vector pointed to by <b>view</b> into a plain BSON Array, written to <b>bson</b> under the name <b>key</b>.</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX.</p>
<p><b>See also:</b></p> <pre>bson_array_builder_append_vector_int8_elements()</pre>

<h3>bson_append_array_from_vector_float32()</h3> <h3>Synopsis</h3> 
<pre>#define BSON_APPEND_ARRAY_FROM_VECTOR_FLOAT32(b, key, view) \
   bson_append_array_from_vector_float32 (b, key, (int) strlen (key), view)
bool
bson_append_array_from_vector_float32 (bson_t *bson,
                                       const char *key,
                                       int key_length,
                                       bson_vector_float32_const_view_t view);
</pre>
<h3>Parameters</h3> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>view</b>: A bson_vector_float32_const_view_t pointing to validated <b>float32</b> BSON Binary Vector subtype data.</li>
</ul><h3>Description</h3>
<p>Converts the Vector pointed to by <b>view</b> into a plain BSON Array, written to <b>bson</b> under the name <b>key</b>.</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX.</p>
<p><b>See also:</b></p> <pre>bson_array_builder_append_vector_float32_elements()</pre>

<h3>bson_append_array_from_vector_packed_bit()</h3> <h3>Synopsis</h3> 
<pre>#define BSON_APPEND_ARRAY_FROM_VECTOR_PACKED_BIT(b, key, view) \
   bson_append_array_from_vector_packed_bit (b, key, (int) strlen (key), view)
bool
bson_append_array_from_vector_packed_bit (bson_t *bson,
                                          const char *key,
                                          int key_length,
                                          bson_vector_packed_bit_const_view_t view);
</pre>
<h3>Parameters</h3> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>view</b>: A bson_vector_packed_bit_const_view_t pointing to validated <b>packed_bit</b> BSON Binary Vector subtype data.</li>
</ul><h3>Description</h3>
<p>Converts the Vector pointed to by <b>view</b> into a plain BSON Array, written to <b>bson</b> under the name <b>key</b>.</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX.</p>
<p><b>See also:</b></p> <pre>bson_array_builder_append_vector_packed_bit_elements()</pre>

<dl> 
<dt>•</dt> 
<dd>Using bson_array_builder_t for array-from-vector:</dd>
</dl> <h3>bson_array_builder_append_vector_int8_elements()</h3> <h3>Synopsis</h3> 
<pre>bool
bson_array_builder_append_vector_int8_elements (bson_array_builder_t *builder,
                                                bson_vector_int8_const_view_t view);
</pre>
<h3>Parameters</h3> <ul> <li><b>builder</b>: A valid bson_array_builder_t.</li> <li><b>view</b>: A bson_vector_int8_const_view_t pointing to validated <b>int8</b> BSON Binary Vector subtype data.</li>
</ul><h3>Description</h3>
<p>Converts the Vector pointed to by <b>view</b> into elements of a plain BSON Array, written to <b>builder</b>. Every element will be losslessly extended from <b>int8_t</b> to <b>int32_t</b>.</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX.</p>
<p><b>See also:</b></p> <pre>bson_append_array_from_vector()
bson_array_builder_append_vector_elements()</pre>

<h3>bson_array_builder_append_vector_float32_elements()</h3> <h3>Synopsis</h3> 
<pre>bool
bson_array_builder_append_vector_float32_elements (bson_array_builder_t *builder,
                                                   bson_vector_float32_const_view_t view);
</pre>
<h3>Parameters</h3> <ul> <li><b>builder</b>: A valid bson_array_builder_t.</li> <li><b>view</b>: A bson_vector_float32_const_view_t pointing to validated <b>float32</b> BSON Binary Vector subtype data.</li>
</ul><h3>Description</h3>
<p>Converts the Vector pointed to by <b>view</b> into elements of a plain BSON Array, written to <b>builder</b>. Every element will be converted from <b>float</b> to <b>double</b> precision.</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX.</p>
<p><b>See also:</b></p> <pre>bson_append_array_from_vector()
bson_array_builder_append_vector_elements()</pre>

<h3>bson_array_builder_append_vector_packed_bit_elements()</h3> <h3>Synopsis</h3> 
<pre>bool
bson_array_builder_append_vector_packed_bit_elements (bson_array_builder_t *builder,
                                                      bson_vector_packed_bit_const_view_t view);
</pre>
<h3>Parameters</h3> <ul> <li><b>builder</b>: A valid bson_array_builder_t.</li> <li><b>view</b>: A bson_vector_packed_bit_const_view_t pointing to validated <b>packed_bit</b> BSON Binary Vector subtype data.</li>
</ul><h3>Description</h3>
<p>Converts the Vector pointed to by <b>view</b> into elements of a plain BSON Array, written to <b>builder</b>. Every element will be <b>0</b> or <b>1</b> written as a <b>BSON_TYPE_INT32</b>.</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX.</p>
<p><b>See also:</b></p> <pre>bson_append_array_from_vector()
bson_array_builder_append_vector_elements()</pre>

<h3>bson_array_builder_append_vector_elements()</h3> <h3>Synopsis</h3> 
<pre>bool
bson_array_builder_append_vector_elements (bson_array_builder_t *builder,
                                           const bson_iter_t *iter);
</pre>
<h3>Parameters</h3> <ul> <li><b>builder</b>: A valid bson_array_builder_t.</li> <li><b>iter</b>: A bson_iter_t pointing to any supported BSON Binary Vector subtype field.</li>
</ul><h3>Description</h3>
<p>Converts the Vector pointed to by <b>iter</b> into elements of a plain BSON Array, written to <b>builder</b>. This conversion is polymorphic: A converted element type will be chosen based on the type of the input Vector. For details, see the type-specific versions of this function.</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX, or if <b>iter</b> doesn't point to a valid recognized Vector type.</p>
<p><b>See also:</b></p> <pre>bson_append_array_from_vector()
bson_array_builder_append_vector_int8_elements()
bson_array_builder_append_vector_float32_elements()
bson_array_builder_append_vector_packed_bit_elements()</pre>

<dl> 
<dt>•</dt> 
<dd>Type specific vector-from-array:</dd>
</dl> <h3>bson_append_vector_int8_from_array()</h3> <h3>Synopsis</h3> 
<pre>#define BSON_APPEND_VECTOR_INT8_FROM_ARRAY(b, key, iter, err) \
   bson_append_vector_int8_from_array (b, key, (int) strlen (key), iter, err)
bool
bson_append_vector_int8_from_array (bson_t *bson,
                                    const char *key,
                                    int key_length,
                                    const bson_iter_t *iter,
                                    bson_error_t *error);
</pre>
<h3>Parameters</h3> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>iter</b>: A bson_iter_t referencing array elements that will be converted.</li> <li><b>error</b>: Optional bson_error_t for detail about conversion failures.</li>
</ul><h3>Description</h3>
<p>Appends a new field to <b>bson</b> by converting an Array to a Vector of <b>int8</b> elements.</p>
<p>For the conversion to succeed, every item in the Array must be an integer (<b>BSON_TYPE_INT32</b> or <b>BSON_TYPE_INT64</b>) in the range <b>INT8_MIN</b> (-128) through <b>INT8_MAX</b> (127) inclusive. If any element has an incorrect type or an out-of-range value, the conversion fails with an <b>error</b> message providing details, and no changes are made to <b>bson</b>.</p>
<p>The provided <b>iter</b> must be positioned just prior to the first element of the BSON Array. If your input is a bare BSON Array, set up <b>iter</b> using bson_iter_init(). If the input is within a document field, use bson_iter_recurse().</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. On error, returns <b>false</b> and writes additional error information to <b>error</b> without modifying <b>bson</b>. The error will have a <b>domain</b> of <b>BSON_ERROR_VECTOR</b> and a <b>code</b> from bson_vector_error_code_t.</p> <h3>bson_append_vector_float32_from_array()</h3> <h3>Synopsis</h3> 
<pre>#define BSON_APPEND_VECTOR_FLOAT32_FROM_ARRAY(b, key, iter, err) \
   bson_append_vector_float32_from_array (b, key, (int) strlen (key), iter, err)
bool
bson_append_vector_float32_from_array (bson_t *bson,
                                       const char *key,
                                       int key_length,
                                       const bson_iter_t *iter,
                                       bson_error_t *error);
</pre>
<h3>Parameters</h3> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>iter</b>: A bson_iter_t referencing array elements that will be converted.</li> <li><b>error</b>: Optional bson_error_t for detail about conversion failures.</li>
</ul><h3>Description</h3>
<p>Appends a new field to <b>bson</b> by converting an Array to a Vector of <b>float32</b> elements.</p>
<p>For the conversion to succeed, every item in the Array must be double-precision floating point number. (<b>BSON_TYPE_DOUBLE</b>)</p>
<p>The provided <b>iter</b> must be positioned just prior to the first element of the BSON Array. If your input is a bare BSON Array, set up <b>iter</b> using bson_iter_init(). If the input is within a document field, use bson_iter_recurse().</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. On error, returns <b>false</b> and writes additional error information to <b>error</b> without modifying <b>bson</b>. The error will have a <b>domain</b> of <b>BSON_ERROR_VECTOR</b> and a <b>code</b> from bson_vector_error_code_t.</p> <h3>bson_append_vector_packed_bit_from_array()</h3> <h3>Synopsis</h3> 
<pre>#define BSON_APPEND_VECTOR_PACKED_BIT_FROM_ARRAY(b, key, iter, err) \
   bson_append_vector_packed_bit_from_array (b, key, (int) strlen (key), iter, err)
bool
bson_append_vector_packed_bit_from_array (bson_t *bson,
                                          const char *key,
                                          int key_length,
                                          const bson_iter_t *iter,
                                          bson_error_t *error);
</pre>
<h3>Parameters</h3> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>iter</b>: A bson_iter_t referencing array elements that will be converted.</li> <li><b>error</b>: Optional bson_error_t for detail about conversion failures.</li>
</ul><h3>Description</h3>
<p>Appends a new field to <b>bson</b> by converting an Array to a Vector of <b>packed_bit</b> elements.</p>
<p>For the conversion to succeed, every item in the Array must be either an integer (<b>BSON_TYPE_INT32</b> or <b>BSON_TYPE_INT64</b>) with the values <b>0</b> or <b>1</b>, or boolean (<b>BSON_TYPE_BOOL</b>). If any element has an incorrect type or an out-of-range value, the conversion fails with an <b>error</b> message providing details, and no changes are made to <b>bson</b>.</p>
<p>The provided <b>iter</b> must be positioned just prior to the first element of the BSON Array. If your input is a bare BSON Array, set up <b>iter</b> using bson_iter_init(). If the input is within a document field, use bson_iter_recurse().</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. On error, returns <b>false</b> and writes additional error information to <b>error</b> without modifying <b>bson</b>. The error will have a <b>domain</b> of <b>BSON_ERROR_VECTOR</b> and a <b>code</b> from bson_vector_error_code_t. <br/> <br/>
</p> <h3>Additional Definitions</h3> <dl> 
<dt>•</dt> 
<dd>Binary subtype:</dd>
</dl> 
<pre>typedef enum {
  BSON_SUBTYPE_VECTOR = 0x09,
  /* ... */
} bson_subtype_t;
</pre>
<dl> 
<dt>•</dt> 
<dd>Byte length of the Vector header:</dd>
</dl> 
<pre>// Length of the required header for BSON_SUBTYPE_VECTOR, in bytes
#define BSON_VECTOR_HEADER_LEN 2
</pre>
<dl> 
<dt>•</dt> 
<dd>Byte length for a Vector with specific element type and count:</dd>
</dl> <h3>bson_vector_int8_binary_data_length()</h3>
<p>Calculate the size of a BSON Binary field that would be needed to store a Vector with the indicated number of <b>int8</b> elements.</p> <h3>Synopsis</h3> 
<pre>uint32_t
bson_vector_int8_binary_data_length (size_t element_count);
</pre>
<h3>Parameters</h3> <dl> 
<dt>•</dt> 
<dd><b>element_count</b>: Number of elements, as a <b>size_t</b>.</dd>
</dl><h3>Description</h3>
<p>Checks <b>element_count</b> against the maximum representable size, and calculates the required Binary size.</p> <h3>Returns</h3>
<p>On success, returns the required Binary size as a <b>uint32_t</b> greater than or equal to <b>BSON_VECTOR_HEADER_LEN</b>. This length includes the 2-byte Vector header, but not the Binary subtype header or any other BSON headers. If the <b>element_count</b> is too large to represent, returns 0.</p> <h3>bson_vector_float32_binary_data_length()</h3>
<p>Calculate the size of a BSON Binary field that would be needed to store a Vector with the indicated number of <b>float32</b> elements.</p> <h3>Synopsis</h3> 
<pre>uint32_t
bson_vector_float32_binary_data_length (size_t element_count);
</pre>
<h3>Parameters</h3> <dl> 
<dt>•</dt> 
<dd><b>element_count</b>: Number of elements, as a <b>size_t</b>.</dd>
</dl><h3>Description</h3>
<p>Checks <b>element_count</b> against the maximum representable size, and calculates the required Binary size.</p> <h3>Returns</h3>
<p>On success, returns the required Binary size as a <b>uint32_t</b> greater than or equal to <b>BSON_VECTOR_HEADER_LEN</b>. This length includes the 2-byte Vector header, but not the Binary subtype header or any other BSON headers. If the <b>element_count</b> is too large to represent, returns 0.</p> <h3>bson_vector_packed_bit_binary_data_length()</h3>
<p>Calculate the size of a BSON Binary field that would be needed to store a Vector with the indicated number of <b>packed_bit</b> elements.</p> <h3>Synopsis</h3> 
<pre>uint32_t
bson_vector_packed_bit_binary_data_length (size_t element_count);
</pre>
<h3>Parameters</h3> <dl> 
<dt>•</dt> 
<dd><b>element_count</b>: Number of single-bit elements, as a <b>size_t</b>.</dd>
</dl><h3>Description</h3>
<p>Checks <b>element_count</b> against the maximum representable size, and calculates the required Binary size.</p> <h3>Returns</h3>
<p>On success, returns the required Binary size as a <b>uint32_t</b> greater than or equal to <b>BSON_VECTOR_HEADER_LEN</b>. This length includes the 2-byte Vector header, but not the Binary subtype header or any other BSON headers. If the <b>element_count</b> is too large to represent, returns 0.</p>
<dl> 
<dt>•</dt> 
<dd>Errors:</dd>
</dl> 
<pre>// Error &quot;domain&quot;
#define BSON_ERROR_VECTOR 4
</pre>
<h3>bson_vector_error_code_t</h3>
<p>BSON Error codes for BSON Binary Vector subtype operations that could fail in multiple ways.</p> <h3>Synopsis</h3> 
<pre>#define BSON_ERROR_VECTOR 4
typedef enum {
  BSON_VECTOR_ERROR_ARRAY_ELEMENT_TYPE = 1,
  BSON_VECTOR_ERROR_ARRAY_ELEMENT_VALUE = 2,
  BSON_VECTOR_ERROR_ARRAY_KEY = 3,
  BSON_VECTOR_ERROR_MAX_SIZE = 4,
} bson_vector_error_code_t;
</pre>
<h3>Description</h3>
<p>The error <b>code</b> values in <b>bson_vector_error_code_t</b> apply to bson_error_t values with a <b>category</b> of <b>BSON_ERROR_CATEGORY</b> and a <b>domain</b> of <b>BSON_ERROR_VECTOR</b>.</p> <ul> <li><b>BSON_VECTOR_ERROR_ARRAY_ELEMENT_TYPE</b>: An element was encountered with incorrect type. Location and type details in <b>message</b>.</li> <li><b>BSON_VECTOR_ERROR_ARRAY_ELEMENT_VALUE</b>: An element was encountered with out-of-range value. Location and value details in <b>message</b>.</li> <li><b>BSON_VECTOR_ERROR_ARRAY_KEY</b>: An input BSON Array did not contain the expected numeric key value. Expected and actual keys in <b>message</b>.</li> <li><b>BSON_VECTOR_ERROR_MAX_SIZE</b>: The BSON maximum document size would be exceeded. Equivalent to a failure from <b>bson_append_*</b> functions that do not return an <b>error</b>.</li>
</ul><h3>Libbson Versioning</h3>
<p>Versioning Macros and Functions</p> <h3>Macros</h3>
<p>The following preprocessor macros can be used to perform various checks based on the version of the library you are compiling against. This may be useful if you only want to enable a feature on a certain version of the library.</p> <h3>Synopsis</h3> 
<pre>#define BSON_CHECK_VERSION(major, minor, micro)
#define BSON_MAJOR_VERSION (1)
#define BSON_MINOR_VERSION (4)
#define BSON_MICRO_VERSION (1)
#define BSON_VERSION_S &quot;1.4.1&quot;
#define BSON_VERSION_HEX                                  \
   (BSON_MAJOR_VERSION &lt;&lt; 24 | BSON_MINOR_VERSION &lt;&lt; 16 | \
    BSON_MICRO_VERSION &lt;&lt; 8)
</pre>
<p>Only compile a block on Libbson 1.1.0 and newer.</p> 
<pre>#if BSON_CHECK_VERSION(1, 1, 0)
static void
do_something (void)
{
}
#endif
</pre>
<h3>Libbson Legacy Extended JSON</h3>
<p>libbson can produce a non-portable Legacy Extended JSON format.</p>
<p><b>Warning:</b></p> <p>Use of the Legacy Extended JSON format is discouraged. Prefer Canonical Extended JSON or Relaxed Extended JSON for portability.</p><p>MongoDB Extended JSON (v2) &lt;https://www.mongodb.com/docs/manual/reference/mongodb-extended-json/&gt; describes the preferred Relaxed Extended JSON format and Canonical Extended Formats</p>
<p>libbson's Legacy Extended JSON format matches Relaxed Extended JSON with the following exceptions. Notation is borrowed from MongoDB Extended JSON (v2) &lt;https://www.mongodb.com/docs/manual/reference/mongodb-extended-json/&gt;:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Type</td> <td>Legacy Extended JSON</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Binary</td> <td>0.0 3.5 { &quot;$binary&quot;: &quot;&lt;payload&gt;&quot;, &quot;$type&quot;: &quot;&lt;t&gt;&quot; } 168u 168u</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Date</td> <td>0.0 3.5 { &quot;$date&quot; : &quot;&lt;millis&gt;&quot; } 168u 168u</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Regular Expression</td> <td>0.0 3.5 { &quot;$regex&quot; : &quot;&lt;regexPattern&gt;&quot;, &quot;$options&quot; : &quot;&lt;options&gt;&quot; } 168u 168u</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">DBPointer (deprecated)</td> <td>0.0 3.5 { &quot;$ref&quot; : &quot;&lt;collection namespace&gt;&quot;, &quot;$id&quot; : &quot;&lt;ObjectId bytes&gt;&quot; } 168u 168u</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Symbol (deprecated)</td> <td>0.0 3.5 &quot;&lt;string&gt;&quot; 168u 168u</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Double infinity</td> <td><b>infinity</b> or <b>inf</b> without quotes. Implementation defined. Produces invalid JSON.</td> </tr> <tr> <td style="border-right-style: solid;">Double NaN</td> <td><b>nan</b> or <b>nan(n-char-sequence)</b>. Implementation defined. Produces invalid JSON.</td> </tr>
</table> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
