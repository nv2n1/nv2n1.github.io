---

title: "bson_subtype_t(3)"
name: "bson_subtype_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_subtype_t/"
description: "Binary Field Subtype"
---

<p>Binary Field Subtype</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bson/bson.h&gt;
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
} bson_subtype_t;</code></pre><h2>DESCRIPTION</h2>
<p>This enumeration contains the various subtypes that may be used in a binary field. See &lt;http://bsonspec.org&gt; for more information.</p> <h2>EXAMPLE</h2> 
<pre>bson_t doc = BSON_INITIALIZER;
BSON_APPEND_BINARY (&amp;doc, &quot;binary&quot;, BSON_SUBTYPE_BINARY, data, data_len);
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
