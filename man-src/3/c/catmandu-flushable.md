---
title: "Catmandu::Flushable(3)"
name: "catmandu-flushable"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-flushable/"
description: "Catmandu::Flushable – Optional role for flushable bags"
---

<p>Catmandu::Flushable – Optional role for flushable bags</p> <h2>DESCRIPTION</h2>
<p>&quot;flush&quot; makes sure that data added get persisted to disk for stores that support this operation (e.g. Elasticsearch).</p>
<p>This role also installs a hook that calls &quot;flush&quot; on &quot;commit&quot;.</p> <h2>SYNOPSIS</h2>
<pre><code>    $store-&gt;bag-&gt;flush;</code></pre><h2>METHODS</h2> <h3>flush</h3>
<p>Flush the bag.</p>
