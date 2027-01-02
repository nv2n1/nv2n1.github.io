---
title: "Alzabo::Runtime::Cursor(3)"
name: "alzabo-runtime-cursor"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-runtime-cursor/"
description: "Alzabo::Runtime::Cursor – Base class for Alzabo cursors"
---

<p>Alzabo::Runtime::Cursor – Base class for Alzabo cursors</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::Runtime::Cursor;</code></pre><h2>DESCRIPTION</h2>
<p>This is the base class for cursors.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Virtual method.</p> <h3>all_rows</h3>
<p>Virtual method.</p> <h3>reset</h3>
<p>Resets the cursor so that the next &quot;next&quot; call will return the first row of the set.</p> <h3>count</h3>
<p>Returns the number of rows returned by the cursor so far.</p> <h3>next_as_hash</h3>
<p>Returns the next row or rows in a hash, where the hash key is the table name and the hash value is the row object.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
