---

title: "bson_validate(3)"
name: "bson_validate"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_validate/"
description: "bson_validate – Validates a BSON document by walking through the document and inspecting the keys and values for valid content."
---

<pre><code>bool
bson_validate (const bson_t *bson, bson_validate_flags_t flags, size_t *offset);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>flags</b>: A bitwise-or of all desired bson_validate_flags_t.</li> <li><b>offset</b>: Optional location where the error offset will be written.</li>
</ul><h2>DESCRIPTION</h2>
<p>Validates a BSON document by walking through the document and inspecting the keys and values for valid content.</p>
<p>You can modify how the validation occurs through the use of the <b>flags</b> parameter, see bson_validate_flags_t for details.</p> <h2>RETURNS</h2>
<p>If <b>bson</b> passes the requested validations, returns true. Otherwise, returns false and if <b>offset</b> is non-<i>NULL</i> it will be written with the byte offset in the document where an error was detected.</p>
<p>To get more information about the specific validation failure, use bson_validate_with_error_and_offset() instead.</p>
<p><b>See also:</b></p> <pre>bson_validate_with_error(), bson_validate_with_error_and_offset().</pre>

<pre>bson_visitor_t can be used for custom validation, Example Custom Validation.</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
