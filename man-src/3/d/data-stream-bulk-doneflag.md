---
title: "Data::Stream::Bulk::DoneFlag(3)"
name: "data-stream-bulk-doneflag"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-stream-bulk-doneflag/"
description: "Data::Stream::Bulk::DoneFlag – Implement the \"is_done\" method in terms of a flag"
---

<p>Data::Stream::Bulk::DoneFlag – Implement the &quot;is_done&quot; method in terms of a flag</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>        package Data::Stream::Bulk::Blah;
        use Moose;
        with qw(Data::Stream::Bulk::DoneFlag);
        sub get_more {
                if ( my @more = more() ) {
                        return \@more;
                } else {
                        return;
                }
        }</code></pre><h2>DESCRIPTION</h2>
<p>This role implements the &quot;Data::Stream::Bulk&quot; core API in terms of one method (&quot;get_more&quot;).</p>
<p>As a convenience it calls &quot;finished&quot; when the stream is exhausted, so that cleanup may be done.</p>
<p>This is used by classes like Data::Stream::Bulk::DBI, Data::Stream::Bulk::Callback.</p> <h2>METHODS</h2>
<dl> 
<dt>is_done</dt> 
<dd>Returns the state of the iterator.</dd> 
<dt>next</dt> 
<dd>As long as the iterator is not yet done, calls &quot;get_more&quot;. <p>If &quot;get_more&quot; returned a false value instead of an array reference then &quot;done&quot; is set, &quot;finished&quot; is called, and this &quot;next&quot; does nothing on subsequent calls.</p> </dd> 
<dt>finished</dt> 
<dd>A noop by default. Can be overridden if so desired.</dd>
</dl> <h2>REQUIRED_METHODS</h2>
<dl> 
<dt>get_more</dt> 
<dd>Returns the next block of data as an array ref, or a false value if no items are left.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
