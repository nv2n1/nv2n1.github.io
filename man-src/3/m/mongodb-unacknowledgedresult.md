---
title: "MongoDB::UnacknowledgedResult(3)"
name: "mongodb-unacknowledgedresult"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-unacknowledgedresult/"
description: "MongoDB::UnacknowledgedResult – MongoDB unacknowledged result object"
---

<p>MongoDB::UnacknowledgedResult – MongoDB unacknowledged result object</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>SYNOPSIS</h2>
<pre><code>    if ( $result-&gt;acknowledged ) {
        ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class represents an unacknowledged result, i.e. with write concern of &quot;w =&gt; 0&quot;. No additional information is available and no other methods should be called on it.</p> <h2>METHODS</h2> <h3>acknowledged</h3>
<p>Indicates whether this write result was acknowledged. Always false for this class.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
