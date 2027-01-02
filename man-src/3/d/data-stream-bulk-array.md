---
title: "Data::Stream::Bulk::Array(3)"
name: "data-stream-bulk-array"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-stream-bulk-array/"
description: "Data::Stream::Bulk::Array – Data::Stream::Bulk wrapper for simple arrays."
---

<p>Data::Stream::Bulk::Array – Data::Stream::Bulk wrapper for simple arrays.</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>        return Data::Stream::Bulk::Array-&gt;new(
                array =&gt; \@results,
        );</code></pre><h2>DESCRIPTION</h2>
<p>This implementation of the Data::Stream::Bulk api wraps an array.</p>
<p>The use case is to keep the consumer of the data set implementation agnostic so that it can deal with larger data sets if they are encountered, but still retain most of the simplicity when the current data set easily fits in memory.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>array</dt> 
<dd>The array reference to wrap.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>next</dt> 
<dd>Returns the array reference on the first invocation, and nothing thereafter.</dd> 
<dt>is_done</dt> 
<dd>Returns true if &quot;next&quot; has been called.</dd> 
<dt>list_cat</dt> 
<dd>Squishes adjacent arrays into a new array.</dd> 
<dt>filter $filter</dt> 
<dd>Immediately applies $filter to the internal array and returns $self.</dd> 
<dt>loaded</dt> 
<dd>Returns true</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
