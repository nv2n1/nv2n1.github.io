---
title: "bson_validate_with_error_and_offset(3)"
name: "bson_validate_with_error_and_offset"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_validate_with_error_and_offset/"
description: "bson_validate_with_error_and_offset – Validates a BSON document by walking through the document and inspecting the keys and values for valid content."
---

<pre><code>bool
bson_validate_with_error_and_offset (const bson_t *bson,
                                     bson_validate_flags_t flags,
                                     size_t *offset,
                                     bson_error_t *error)</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>flags</b>: A bitwise-or of all desired bson_validate_flags_t.</li> <li><b>offset</b>: Optional location where the error offset will be written.</li> <li><b>error</b>: Optional bson_error_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Validates a BSON document by walking through the document and inspecting the keys and values for valid content.</p>
<p>You can modify how the validation occurs through the use of the <b>flags</b> parameter, see bson_validate_flags_t for details.</p> <h2>RETURNS</h2>
<p>If <b>bson</b> passes the requested validations, returns true. Otherwise, returns false and writes each non-<i>NULL</i> output parameter: <b>offset</b> with the byte offset of the detected error and <b>error</b> with the details.</p>
<p>The bson_error_t domain is set to <b>BSON_ERROR_INVALID</b>. Its code is set to one of the <b>bson_validate_flags_t</b> flags indicating which validation failed; for example, if a key contains invalid UTF-8, then the code is set to <b>BSON_VALIDATE_UTF8</b>, but if the basic structure of the BSON document is corrupt, the code is set to <b>BSON_VALIDATE_NONE</b>. The error message is filled out, and gives more detail if possible.</p>
<p><b>See also:</b></p> <pre>bson_validate(), bson_validate_with_error().</pre>

<pre>bson_visitor_t can be used for custom validation, Example Custom Validation.</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
