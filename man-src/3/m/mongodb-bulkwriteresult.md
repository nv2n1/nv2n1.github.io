---
title: "MongoDB::BulkWriteResult(3)"
name: "mongodb-bulkwriteresult"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-bulkwriteresult/"
description: "MongoDB::BulkWriteResult – MongoDB bulk write result document"
---

<p>MongoDB::BulkWriteResult – MongoDB bulk write result document</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>SYNOPSIS</h2>
<pre><code>    # returned directly
    my $result = $bulk-&gt;execute;
    # from a WriteError or WriteConcernError
    my $result = $error-&gt;result;
    if ( $result-&gt;acknowledged ) {
        ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class encapsulates the results from a bulk write operation. It may be returned directly from &quot;execute&quot; or it may be in the &quot;result&quot; attribute of a &quot;MongoDB::DatabaseError&quot; subclass like &quot;MongoDB::WriteError&quot; or &quot;MongoDB::WriteConcernError&quot;.</p> <h2>ATTRIBUTES</h2> <h3>inserted_count</h3>
<p>Number of documents inserted</p> <h3>upserted_count</h3>
<p>Number of documents upserted</p> <h3>matched_count</h3>
<p>Number of documents matched for an update or replace operation.</p> <h3>deleted_count</h3>
<p>Number of documents removed</p> <h3>modified_count</h3>
<p>Number of documents actually modified by an update operation. This is not necessarily the same as &quot;matched_count&quot; if the document was not actually modified as a result of the update.</p>
<p>This field is not available from legacy servers before version 2.6. If results are seen from a legacy server (or from a mongos proxying for a legacy server) this attribute will be &quot;undef&quot;.</p>
<p>You can call &quot;has_modified_count&quot; to find out if this attribute is defined or not.</p> <h3>upserted</h3>
<p>An array reference containing information about upserted documents (if any). Each document will have the following fields:</p>
<ul> <li>index — 0-based index indicating which operation failed</li> <li>_id — the object ID of the upserted document</li>
</ul> <h3>upserted_ids</h3>
<p>A hash reference built lazily from &quot;upserted&quot; mapping indexes to object IDs.</p> <h3>inserted</h3>
<p>An array reference containing information about inserted documents (if any). Documents are just as in &quot;upserted&quot;.</p> <h3>inserted_ids</h3>
<p>A hash reference built lazily from &quot;inserted&quot; mapping indexes to object IDs.</p> <h3>write_errors</h3>
<p>An array reference containing write errors (if any). Each error document will have the following fields:</p>
<ul> <li>index — 0-based index indicating which operation failed</li> <li>code — numeric error code</li> <li>errmsg — textual error string</li> <li>op — a representation of the actual operation sent to the server</li>
</ul> <h3>write_concern_errors</h3>
<p>An array reference containing write concern errors (if any). Each error document will have the following fields:</p>
<ul> <li>index — 0-based index indicating which operation failed</li> <li>code — numeric error code</li>
</ul> <h3>op_count</h3>
<p>The number of operations sent to the database.</p> <h3>batch_count</h3>
<p>The number of database commands issued to the server. This will be less than the &quot;op_count&quot; if multiple operations were grouped together.</p> <h2>METHODS</h2> <h3>assert</h3>
<p>Throws an error if write errors or write concern errors occurred.</p> <h3>assert_no_write_error</h3>
<p>Throws a MongoDB::WriteError if &quot;count_write_errors&quot; is non-zero; otherwise returns 1.</p> <h3>assert_no_write_concern_error</h3>
<p>Throws a MongoDB::WriteConcernError if &quot;count_write_concern_errors&quot; is non-zero; otherwise returns 1.</p> <h3>count_write_errors</h3>
<p>Returns the number of write errors</p> <h3>count_write_concern_errors</h3>
<p>Returns the number of write errors</p> <h3>last_code</h3>
<p>Returns the last &quot;code&quot; field from either the list of &quot;write_errors&quot; or &quot;write_concern_errors&quot; or 0 if there are no errors.</p> <h3>last_errmsg</h3>
<p>Returns the last &quot;errmsg&quot; field from either the list of &quot;write_errors&quot; or &quot;write_concern_errors&quot; or the empty string if there are no errors.</p> <h3>last_wtimeout</h3>
<p>True if a write concern timed out or false otherwise.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
