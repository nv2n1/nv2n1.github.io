---
title: "Data::Stream::Bulk::Cat(3)"
name: "data-stream-bulk-cat"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-stream-bulk-cat/"
description: "Data::Stream::Bulk::Cat – Concatenated streams"
---

<p>Data::Stream::Bulk::Cat – Concatenated streams</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>        use Data::Stream::Bulk::Cat;
        Data::Stream::Bulk::Cat-&gt;new(
                streams =&gt; [ $s1, $s2, $s3 ],
        );</code></pre><h2>DESCRIPTION</h2>
<p>This stream is a concatenation of several other streams.</p> <h2>METHODS</h2>
<dl> 
<dt>is_done</dt> 
<dd>Returns true if the list of streams is empty.</dd> 
<dt>next</dt> 
<dd>Returns the next block from the next ready stream.</dd> 
<dt>list_cat</dt> 
<dd>Breaks down the internal list of streams, and delegates &quot;list_cat&quot; to the first one. <p>Has the effect of inlining the nested streams into the total concatenation, allowing &quot;list_cat&quot; in Data::Stream::Bulk::Array to work better.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
