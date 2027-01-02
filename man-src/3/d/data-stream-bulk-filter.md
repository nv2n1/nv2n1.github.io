---
title: "Data::Stream::Bulk::Filter(3)"
name: "data-stream-bulk-filter"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-stream-bulk-filter/"
description: "Data::Stream::Bulk::Filter – Streamed filtering (block oriented)"
---

<p>Data::Stream::Bulk::Filter – Streamed filtering (block oriented)</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>        use Data::Stream::Bulk::Filter;
        Data::Stream::Bulk::Filter-&gt;new(
                filter =&gt; sub { ... },
                stream =&gt; $stream,
        );</code></pre><h2>DESCRIPTION</h2>
<p>This class implements filtering of streams.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>filter</dt> 
<dd>The code reference to apply to each block. <p>The block is passed to the filter both in $_ and as the first argument.</p> <p>The return value should be an array reference. If no true value is returned the output stream does <b>not</b> end, but instead an empty block is substituted (the parent stream controls when the stream is depleted).</p> </dd> 
<dt>stream</dt> 
<dd>The stream to be filtered</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>is_done</dt> 
 
<dt>loaded</dt> 
<dd>Delegated to &quot;stream&quot;</dd> 
<dt>next</dt> 
<dd>Calls &quot;next&quot; on &quot;stream&quot; and applies &quot;filter&quot; if a block was returned.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
