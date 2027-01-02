---
title: "MongoDB::InsertManyResult(3)"
name: "mongodb-insertmanyresult"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-insertmanyresult/"
description: "MongoDB::InsertManyResult – MongoDB single insert result object"
---

<p>MongoDB::InsertManyResult – MongoDB single insert result object</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>SYNOPSIS</h2>
<pre><code>    my $result = $coll-&gt;insert( $document );
    if ( $result-&gt;acknowledged ) {
        ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class encapsulates the result from the insertion of a single document.</p> <h2>ATTRIBUTES</h2> <h3>inserted_count</h3>
<p>The number of documents inserted.</p> <h3>inserted</h3>
<p>An array reference containing information about inserted documents (if any). Documents are just as in &quot;upserted&quot;.</p> <h3>inserted_ids</h3>
<p>A hash reference built lazily from &quot;inserted&quot; mapping indexes to object IDs.</p> <h2>METHODS</h2> <h3>acknowledged</h3>
<p>Indicates whether this write result was acknowledged. Always true for this class.</p> <h3>assert</h3>
<p>Throws an error if write errors or write concern errors occurred. Otherwise, returns the invocant.</p> <h3>assert_no_write_error</h3>
<p>Throws a MongoDB::WriteError if write errors occurred. Otherwise, returns the invocant.</p> <h3>assert_no_write_concern_error</h3>
<p>Throws a MongoDB::WriteConcernError if write concern errors occurred. Otherwise, returns the invocant.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
