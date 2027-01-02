---
title: "Data::Stream::Bulk(3)"
name: "data-stream-bulk"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-stream-bulk/"
description: "Data::Stream::Bulk – N at a time iteration API"
---

<p>Data::Stream::Bulk – N at a time iteration API</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>        # get a bulk stream from somewere
        my $s = Data::Stream::Bulk::Foo-&gt;new( ... );
        # can be used like this:
        until ( $s-&gt;is_done ) {
                foreach my $item ( $s-&gt;items ) {
                        process($item);
                }
        }
        # or like this:
        while( my $block = $s-&gt;next ) {
                foreach my $item ( @$block ) {
                        process($item);
                }
        }</code></pre><h2>DESCRIPTION</h2>
<p>This module tries to find middle ground between one at a time and all at once processing of data sets.</p>
<p>The purpose of this module is to avoid the overhead of implementing an iterative api when this isn't necessary, without breaking forward compatibility in case that becomes necessary later on.</p>
<p>The API optimizes for when a data set typically fits in memory and is returned as an array, but the consumer cannot assume that the data set is bounded.</p>
<p>The API is destructive in order to minimize the chance that resultsets are leaked due to improper usage.</p> <h2>API</h2> <h3>Required Methods</h3>
<p>The API requires two methods to be implemented:</p>
<dl> 
<dt>is_done</dt> 
<dd>Should return true if the stream is exhausted. <p>As long as this method returns a false value (not done) &quot;next&quot; could potentially return another block.</p> </dd> 
<dt>next</dt> 
<dd>Returns the next block. <p>Note that &quot;next&quot; is not guaranteed to return an array reference, even if &quot;is_done&quot; returned false prior to calling it.</p> </dd>
</dl> <h3>Convenience Methods</h3>
<dl> 
<dt>items</dt> 
<dd>This method calls &quot;next&quot; and dereferences the result if there are pending items.</dd> 
<dt>all</dt> 
<dd>Force evaluation of the entire resultset. <p>Note that for large data sets this might cause swap thrashing of various other undesired effects. Use with caution.</p> </dd> 
<dt>cat @streams</dt> 
<dd>Concatenates this stream with @streams, returning a single stream.</dd> 
<dt>list_cat @tail</dt> 
<dd>Returns a possibly cleaned up list of streams. <p>Used by &quot;cat&quot;.</p> <p>Overridden by Data::Stream::Bulk::Array, Data::Stream::Bulk::Cat and Data::Stream::Bulk::Nil to implement some simple short circuiting.</p> </dd> 
<dt>filter $filter</dt> 
<dd>Applies a per-block block filter to the stream. <p>Returns a possibly new stream with the filtering layered.</p> <p>$filter is invoked once per block and should return an array reference to the filtered block.</p> </dd> 
<dt>chunk $chunk_size</dt> 
<dd>Chunks the input stream so that each block returned by &quot;next&quot; will have at least $chunk_size items.</dd> 
<dt>loaded</dt> 
<dd>Should be overridden to return true if all the items are already realized (e.g. in the case of Data::Stream::Bulk::Array). <p>Returns false by default.</p> <p>When true calling &quot;all&quot; is supposed to be safe (memory usage should be in the same order of magnitude as stream's own usage).</p> <p>This is typically useful when tranforming an array is easier than transorming a stream (e.g. optional duplicate filtering).</p> </dd>
</dl> <h2>CLASSES</h2>
<dl> 
<dt>Data::Stream::Bulk::Array</dt> 
<dd>This class is not a stream at all, but just one block. When the data set easily fits in memory this class can be used, while retaining forward compatibility with larger data sets.</dd> 
<dt>Data::Stream::Bulk::Callback</dt> 
<dd>Callback driven iteration.</dd> 
<dt>Data::Stream::Bulk::Chunked</dt> 
<dd>Wrapper to return larger blocks from an existing stream.</dd> 
<dt>Data::Stream::Bulk::DBI</dt> 
<dd>Bulk fetching of data from DBI statement handles.</dd> 
<dt>Data::Stream::Bulk::DBIC</dt> 
<dd>DBIx::Class::ResultSet iteration.</dd> 
<dt>Data::Stream::Bulk::FileHandle</dt> 
<dd>Iterates over lines in a text file.</dd> 
<dt>Data::Stream::Bulk::Nil</dt> 
<dd>An empty result set.</dd> 
<dt>Data::Stream::Bulk::Cat</dt> 
<dd>A concatenation of several streams.</dd> 
<dt>Data::Stream::Bulk::Filter</dt> 
<dd>A filter wrapping a stream.</dd>
</dl> <h2>SEE ALSO</h2>
<p>HOP::Stream, Iterator, Class::Iterator etc for one by one iteration</p>
<p>DBI, DBIx::Class::ResultSet</p>
<p>POE::Filter</p>
<p>Data::Page</p>
<p>Parallel::Iterator</p>
<p>&lt;http://en.wikipedia.org/wiki/MapReduce&gt;, LISP, and all that other kool aid</p> <h2>TODO</h2>
<dl> 
<dt>Sorted streams</dt> 
<dd>Add a hint for sorted streams (like &quot;loaded&quot; but as an attribute in the base role). <p>Introduce a &quot;merge&quot; operation for merging of sorted streams.</p> <p>Optimize &quot;unique&quot; to make use of sorting hints for constant space uniquing.</p> </dd> 
<dt>More utility functions</dt> 
<dd>To assist in proccessing and creating streams.</dd> 
<dt>Coercion tables</dt> 
<dd>Moose::Util::TypeConstraints</dd>
</dl> <h2>VERSION CONTROL</h2>
<p>This module is maintained using git. You can get the latest version from &lt;http://github.com/nothingmuch/data-stream-bulk/&gt;.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
