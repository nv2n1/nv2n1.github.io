---
title: "Data::Stream::Bulk::Util(3)"
name: "data-stream-bulk-util"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-stream-bulk-util/"
description: "Data::Stream::Bulk::Util – Utility functions for Data::Stream::Bulk"
---

<p>Data::Stream::Bulk::Util – Utility functions for Data::Stream::Bulk</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>        use Data::Stream::Bulk::Util qw(array);
        use namespace::clean;
        # Wrap a list in L&lt;Data::Stream::Bulk::Array&gt;
        return bulk(qw(foo bar gorch baz));
        # return an empty resultset
        return nil();</code></pre><h2>DESCRIPTION</h2>
<p>This module exports convenience functions for use with Data::Stream::Bulk.</p> <h2>EXPORTS</h2>
<p>Sub::Exporter is used to create the &quot;import&quot; routine, and all of its aliasing/currying goodness is of course supported.</p>
<dl> 
<dt>nil</dt> 
<dd>Creates a new Data::Stream::Bulk::Nil object. <p>Takes no arguments.</p> </dd> 
<dt>bulk @items</dt> 
<dd>Creates a new Data::Stream::Bulk::Array wrapping @items.</dd> 
<dt>cat @streams</dt> 
<dd>Concatenate several streams together. <p>Returns &quot;nil&quot; if no arguments are provided.</p> </dd> 
<dt>filter { ... } $stream</dt> 
<dd>Calls &quot;filter&quot; on $stream with the provided filter.</dd> 
<dt>unique $stream</dt> 
<dd>Filter the stream to remove duplicates. <p>Note that memory use may potentially scale to O(k) where k is the number of distinct items, because this is implemented in terms of a seen hash.</p> <p>In the future this will be optimized to be iterative for sorted streams.</p> <p>References are keyed by their refaddr (see &quot;id&quot; in Hash::Util::FieldHash).</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
