---
title: "Data::Stream::Bulk::Nil(3)"
name: "data-stream-bulk-nil"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-stream-bulk-nil/"
description: "Data::Stream::Bulk::Nil – An empty Data::Stream::Bulk iterator"
---

<p>Data::Stream::Bulk::Nil – An empty Data::Stream::Bulk iterator</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>        return Data::Stream::Bulk::Nil-&gt;new; # empty set</code></pre><h2>DESCRIPTION</h2>
<p>This iterator can be used to return the empty resultset.</p> <h2>METHODS</h2>
<dl> 
<dt>is_done</dt> 
<dd>Always returns true.</dd> 
<dt>next</dt> 
<dd>Always returns undef.</dd> 
<dt>items</dt> 
 
<dt>all</dt> 
<dd>Always returns the empty list.</dd> 
<dt>list_cat</dt> 
<dd>Skips $self</dd> 
<dt>filter</dt> 
<dd>Returns $self</dd> 
<dt>loaded</dt> 
<dd>Returns true.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
