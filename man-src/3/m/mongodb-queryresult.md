---
title: "MongoDB::QueryResult(3)"
name: "mongodb-queryresult"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-queryresult/"
description: "MongoDB::QueryResult – An iterator for Mongo query results"
---

<p>MongoDB::QueryResult – An iterator for Mongo query results</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>SYNOPSIS</h2>
<pre><code>    $cursor = $coll-&gt;find( $filter );
    $result = $cursor-&gt;result;
    while ( $doc = $result-&gt;next ) {
        process_doc($doc)
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class defines an iterator against a query result. It automatically fetches additional results from the originating mongod/mongos server on demand.</p>
<p>For backwards compatibility reasons, MongoDB::Cursor encapsulates query parameters and generates a &quot;MongoDB::QueryResult&quot; object on demand. All iterators on &quot;MongoDB::Cursor&quot; delegate to &quot;MongoDB::QueryResult&quot; object.</p>
<p>Retrieving this object and iterating on it directly will be slightly more efficient.</p> <h2>USAGE</h2> <h3>Error handling</h3>
<p>Unless otherwise explicitly documented, all methods throw exceptions if an error occurs. The error types are documented in MongoDB::Error.</p>
<p>To catch and handle errors, the Try::Tiny and Safe::Isa modules are recommended:</p> <h3>Cursor destruction</h3>
<p>When a &quot;MongoDB::QueryResult&quot; object is destroyed, a cursor termination request will be sent to the originating server to free server resources.</p> <h3>Multithreading</h3>
<p><b>NOTE</b>: Per threads documentation, use of Perl threads is discouraged by the maintainers of Perl and the MongoDB Perl driver does not test or provide support for use with threads.</p>
<p>Iterators are cloned in threads, but not reset. Iterating from multiple threads will give unpredictable results. Only iterate from a single thread.</p> <h2>METHODS</h2> <h3>has_next</h3>
<pre>    if ( $response-&gt;has_next ) {
        ...
    }
</pre>
<p>Returns true if additional documents are available. This will attempt to get another batch of documents from the server if necessary.</p> <h3>next</h3>
<pre>    while ( $doc = $result-&gt;next ) {
        process_doc($doc)
    }
</pre>
<p>Returns the next document or &quot;undef&quot; if the server cursor is exhausted.</p> <h3>batch</h3>
<pre>  while ( @batch = $result-&gt;batch ) {
    for $doc ( @batch ) {
      process_doc($doc);
    }
  }
</pre>
<p>Returns the next batch of documents or an empty list if the server cursor is exhausted.</p> <h3>all</h3>
<pre>    @docs = $result-&gt;all;
</pre>
<p>Returns all documents as a list.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
