---
title: "Data::Stream::Bulk::Chunked(3)"
name: "data-stream-bulk-chunked"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-stream-bulk-chunked/"
description: "Data::Stream::Bulk::Chunked – combine streams into larger chunks"
---

<p>Data::Stream::Bulk::Chunked – combine streams into larger chunks</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Stream::Bulk::Chunked;
  Data::Stream::Bulk::Chunked-&gt;new(
      stream     =&gt; $s,
      chunk_size =&gt; 10000,
  );</code></pre><h2>DESCRIPTION</h2>
<p>This is a stream which wraps an existing stream to give more items in a single block. This can simplify application code which does its own processing one block at a time, and where processing larger blocks is more efficient.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>stream</dt> 
<dd>The stream to chunk. Required.</dd> 
<dt>chunk_size</dt> 
<dd>The minimum number of items to return in a block. Defaults to 1 (which does nothing).</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>get_more</dt> 
<dd>See Data::Stream::Bulk::DoneFlag. <p>Returns at least &quot;chunk_size&quot; items. Note that this isn't guaranteed to return exactly &quot;chunk_size&quot; items - it just returns multiple full blocks from the backend. Also, the final block returned may have less than &quot;chunk_size&quot; items.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
