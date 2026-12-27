---
title: "bson_vector_error_code_t(3)"
name: "bson_vector_error_code_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_vector_error_code_t/"
description: "BSON Error codes for BSON Binary Vector subtype operations that could fail in multiple ways."
---

<p>BSON Error codes for BSON Binary Vector subtype operations that could fail in multiple ways.</p> <h2>SYNOPSIS</h2>
<pre><code>#define BSON_ERROR_VECTOR 4
typedef enum {
  BSON_VECTOR_ERROR_ARRAY_ELEMENT_TYPE = 1,
  BSON_VECTOR_ERROR_ARRAY_ELEMENT_VALUE = 2,
  BSON_VECTOR_ERROR_ARRAY_KEY = 3,
  BSON_VECTOR_ERROR_MAX_SIZE = 4,
} bson_vector_error_code_t;</code></pre><h2>DESCRIPTION</h2>
<p>The error <b>code</b> values in <b>bson_vector_error_code_t</b> apply to bson_error_t values with a <b>category</b> of <b>BSON_ERROR_CATEGORY</b> and a <b>domain</b> of <b>BSON_ERROR_VECTOR</b>.</p> <ul> <li><b>BSON_VECTOR_ERROR_ARRAY_ELEMENT_TYPE</b>: An element was encountered with incorrect type. Location and type details in <b>message</b>.</li> <li><b>BSON_VECTOR_ERROR_ARRAY_ELEMENT_VALUE</b>: An element was encountered with out-of-range value. Location and value details in <b>message</b>.</li> <li><b>BSON_VECTOR_ERROR_ARRAY_KEY</b>: An input BSON Array did not contain the expected numeric key value. Expected and actual keys in <b>message</b>.</li> <li><b>BSON_VECTOR_ERROR_MAX_SIZE</b>: The BSON maximum document size would be exceeded. Equivalent to a failure from <b>bson_append_*</b> functions that do not return an <b>error</b>.</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
