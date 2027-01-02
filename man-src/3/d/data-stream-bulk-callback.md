---
title: "Data::Stream::Bulk::Callback(3)"
name: "data-stream-bulk-callback"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-stream-bulk-callback/"
description: "Data::Stream::Bulk::Callback – Callback based bulk iterator"
---

<p>Data::Stream::Bulk::Callback – Callback based bulk iterator</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>        Data::Stream::Bulk::Callback-&gt;new(
                callback =&gt; sub {
                        if ( @more_items = get_some() ) {
                                return \@more_items;
                        } else {
                                return; # done
                        }
                },
        }</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a callback based implementation of Data::Stream::Bulk.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>callback</dt> 
<dd>The subroutine that is called when more items are needed. <p>Should return an array reference for the next block, or a false value if there is nothing left.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>get_more</dt> 
<dd>See Data::Stream::Bulk::DoneFlag. <p>Reinvokes &quot;callback&quot;.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
