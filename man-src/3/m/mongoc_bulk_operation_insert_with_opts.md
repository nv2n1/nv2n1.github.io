---
title: "mongoc_bulk_operation_insert_with_opts(3)"
name: "mongoc_bulk_operation_insert_with_opts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulk_operation_insert_with_opts/"
description: "mongoc_bulk_operation_insert_with_opts – Queue an insert of a single document into a bulk operation."
---

<pre><code>bool
mongoc_bulk_operation_insert_with_opts (mongoc_bulk_operation_t *bulk,
                                        const bson_t *document,
                                        const bson_t *opts,
                                        bson_error_t *error); /* OUT */</code></pre><p>Queue an insert of a single document into a bulk operation. The insert is not performed until mongoc_bulk_operation_execute() is called.</p><h2>PARAMETERS</h2> <ul> <li><b>bulk</b>: A mongoc_bulk_operation_t.</li> <li><b>document</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><p><b>opts</b> may be NULL or a BSON document with additional command options:</p> <dl> 
<dt>•</dt> 
<dd><b>validate</b>: Construct a bitwise-or of all desired <b>bson_validate_flags_t</b> &lt;https://www.mongoc.org/libbson/current/bson_validate_flags_t.html&gt;. Set to <b>false</b> to skip client-side validation of the provided BSON documents.</dd>
</dl><h2>ERRORS</h2>
<p>Operation errors are propagated via mongoc_bulk_operation_execute(), while argument validation errors are reported by the <b>error</b> argument.</p> <h2>RETURNS</h2>
<p>Returns true on success, and false if passed invalid arguments.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
