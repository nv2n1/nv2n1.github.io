---
title: "MongoDB::WriteConcern(3)"
name: "mongodb-writeconcern"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-writeconcern/"
description: "MongoDB::WriteConcern – Encapsulate and validate a write concern"
---

<p>MongoDB::WriteConcern – Encapsulate and validate a write concern</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>SYNOPSIS</h2>
<pre><code>    $rp = MongoDB::WriteConcern-&gt;new(); # w:1, wtimeout: 1000
    $rp = MongoDB::WriteConcern-&gt;new(
        w        =&gt; 'majority',
        wtimeout =&gt; 10000, # milliseconds
    );</code></pre><h2>DESCRIPTION</h2>
<p>A write concern describes the guarantee that MongoDB provides when reporting on the success of a write operation.</p>
<p>For core documentation on read preference see &lt;http://docs.mongodb.org/manual/core/read-preference/&gt;.</p> <h2>ATTRIBUTES</h2> <h3>w</h3>
<p>Specifies the desired acknowledgement level. If not set, the server default will be used, which is usually &quot;1&quot;.</p> <h3>wtimeout</h3>
<p>Specifies how long to wait for the write concern to be satisfied (in milliseconds). Defaults to 1000. If you set this to undef, it could block indefinitely (or until socket timeout is reached).</p> <h3>j</h3>
<p>The j option confirms that the mongod instance has written the data to the on-disk journal. Defaults to false.</p>
<p><b>Note</b>: specifying a write concern that set j to a true value may result in an error with a mongod or mongos running with --nojournal option now errors.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
