---
title: "MongoDB::InsertOneResult(3)"
name: "mongodb-insertoneresult"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-insertoneresult/"
description: "MongoDB::InsertOneResult – MongoDB single insert result object"
---

<p>MongoDB::InsertOneResult – MongoDB single insert result object</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>SYNOPSIS</h2>
<pre><code>    my $result = $coll-&gt;insert( $document );
    if ( $result-&gt;acknowledged ) {
        ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class encapsulates the result from the insertion of a single document.</p> <h2>ATTRIBUTES</h2> <h3>inserted_id</h3>
<p>The identifier of the inserted document.</p> <h2>METHODS</h2> <h3>acknowledged</h3>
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
