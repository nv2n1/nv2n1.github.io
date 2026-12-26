---

title: "bson_value_t(3)"
name: "bson_value_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_value_t/"
description: "BSON Boxed Container Type"
---

<p>BSON Boxed Container Type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bson/bson.h&gt;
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
} bson_value_t;</code></pre><h2>DESCRIPTION</h2>
<p>The bson_value_t structure is a boxed type for encapsulating a runtime determined type.</p> <h2>EXAMPLE</h2> 
<pre>const bson_value_t *value;
value = bson_iter_value (&amp;iter);
if (value-&gt;value_type == BSON_TYPE_INT32) {
   printf (&quot;%d\n&quot;, value-&gt;value.v_int32);
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
