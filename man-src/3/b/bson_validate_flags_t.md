---
title: "bson_validate_flags_t(3)"
name: "bson_validate_flags_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_validate_flags_t/"
description: "Document validation options"
---

<p>Document validation options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bson/bson-types.h&gt;
typedef enum {
  BSON_VALIDATE_NONE = 0,
  BSON_VALIDATE_UTF8 = (1 &lt;&lt; 0),
  BSON_VALIDATE_DOLLAR_KEYS = (1 &lt;&lt; 1),
  BSON_VALIDATE_DOT_KEYS = (1 &lt;&lt; 2),
  BSON_VALIDATE_UTF8_ALLOW_NULL = (1 &lt;&lt; 3),
  BSON_VALIDATE_EMPTY_KEYS = (1 &lt;&lt; 4),
  BSON_VALIDATE_CORRUPT = (1 &lt;&lt; 5),
} bson_validate_flags_t;</code></pre><h2>DESCRIPTION</h2>
<p><b>bson_validate_flags_t</b> is a set of binary flags which may be combined to specify a level of BSON document validation.</p>
<p>A value of <b>0</b>, <b>false</b>, or <b>BSON_VALIDATE_NONE</b> equivalently requests the minimum applicable level of validation.</p>
<p>In the context of validation APIs bson_validate(), bson_validate_with_error(), and bson_validate_with_error_and_offset() the minimum validation still guarantees that a document can be successfully traversed by bson_iter_visit_all().</p>
<p>Higher level APIs using this type may have different minimum validation levels. For example, <b>libmongoc</b> functions that take <b>bson_validate_flags_t</b> use <b>0</b> to mean the document contents are not visited and malformed headers will not be detected by the client.</p>
<p>Each defined flag aside from <b>BSON_VALIDATE_NONE</b> describes an optional validation feature that may be enabled, alone or in combination with other features:</p> <ul> <li><b>BSON_VALIDATE_NONE</b> Minimum level of validation; in <b>libbson</b>, validates element headers.</li> <li><b>BSON_VALIDATE_UTF8</b> All keys and string values are checked for invalid UTF-8.</li> <li><b>BSON_VALIDATE_UTF8_ALLOW_NULL</b> String values are allowed to have embedded NULL bytes. This has no effect unless <b>BSON_VALIDATE_UTF8</b> is also passed.</li> <li><b>BSON_VALIDATE_DOLLAR_KEYS</b> Prohibit keys that start with <b>$</b> outside of a &quot;DBRef&quot; subdocument.</li> <li><b>BSON_VALIDATE_DOT_KEYS</b> Prohibit keys that contain <b>.</b> anywhere in the string.</li> <li><b>BSON_VALIDATE_EMPTY_KEYS</b> Prohibit zero-length keys.</li> <li><b>BSON_VALIDATE_CORRUPT</b> is not a control flag, but is used as an error code when a validation routine encounters corrupt BSON data.</li>
</ul><p><b>See also:</b></p> <pre>bson_validate(), bson_validate_with_error(), bson_validate_with_error_and_offset().</pre>

<pre>bson_visitor_t can be used for custom validation, Example Custom Validation.</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
