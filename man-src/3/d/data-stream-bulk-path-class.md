---
title: "Data::Stream::Bulk::Path::Class(3)"
name: "data-stream-bulk-path-class"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-stream-bulk-path-class/"
description: "Data::Stream::Bulk::Path::Class – Path::Class::Dir traversal"
---

<p>Data::Stream::Bulk::Path::Class – Path::Class::Dir traversal</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>        use Data::Stream::Bulk::Path::Class;
        my $dir = Data::Stream::Bulk::Path::Class-&gt;new(
                dir =&gt; Path::Class::Dir-&gt;new( ... ),
        );</code></pre><h2>DESCRIPTION</h2>
<p>This stream produces depth or breadth first traversal order recursion through Path::Class::Dir objects.</p>
<p>Items are read iteratively, and a stack of open directory handles is used to keep track of state.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>chunk_size</dt> 
<dd>Defaults to 250.</dd> 
<dt>depth_first</dt> 
<dd>Chooses between depth first and breadth first traversal order.</dd> 
<dt>only_files</dt> 
<dd>If true only Path::Class::File items will be returned in the output streams (no directories).</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>is_done</dt> 
<dd>Returns true when no more files are left to iterate.</dd> 
<dt>next</dt> 
<dd>Returns the next chunk of Path::Class objects</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
