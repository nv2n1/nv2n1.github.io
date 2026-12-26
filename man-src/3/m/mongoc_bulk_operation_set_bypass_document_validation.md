---
title: "mongoc_bulk_operation_set_bypass_document_validation(3)"
name: "mongoc_bulk_operation_set_bypass_document_validation"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulk_operation_set_bypass_document_validation/"
description: "mongoc_bulk_operation_set_bypass_document_validation – Will bypass document validation for all operations part of this bulk."
---

<pre><code>void
mongoc_bulk_operation_set_bypass_document_validation (
   mongoc_bulk_operation_t *bulk, bool bypass);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bulk</b>: A mongoc_bulk_operation_t.</li> <li><b>bypass</b>: A boolean.</li>
</ul><h2>DESCRIPTION</h2>
<p>Will bypass document validation for all operations part of this bulk.</p>
<p><b>See also:</b></p> <pre>Bulk Operation Bypassing Document Validation &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/bulk/#bulk-operation-bypassing-document-validation&gt;</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
