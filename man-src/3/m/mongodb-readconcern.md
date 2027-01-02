---
title: "MongoDB::ReadConcern(3)"
name: "mongodb-readconcern"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-readconcern/"
description: "MongoDB::ReadConcern – Encapsulate and validate a read concern"
---

<p>MongoDB::ReadConcern – Encapsulate and validate a read concern</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>SYNOPSIS</h2>
<pre><code>    $rc = MongoDB::ReadConcern-&gt;new(); # no defaults
    $rc = MongoDB::ReadConcern-&gt;new(
        level    =&gt; 'local',
    );</code></pre><h2>DESCRIPTION</h2>
<p>A Read Concern describes the constraints that MongoDB must satisfy when reading data. Read Concern was introduced in MongoDB 3.2.</p> <h2>ATTRIBUTES</h2> <h3>level</h3>
<p>The read concern level determines the consistency level required of data being read.</p>
<p>The default level is &quot;undef&quot;, which means the server will use its configured default.</p>
<p>If the level is set to &quot;local&quot;, reads will return the latest data a server has locally.</p>
<p>Additional levels are storage engine specific. See Read Concern &lt;http://docs.mongodb.org/manual/search/?query=readConcern&gt; in the MongoDB documentation for more details.</p>
<p>This may be set in a connection string with the the &quot;readConcernLevel&quot; option.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
