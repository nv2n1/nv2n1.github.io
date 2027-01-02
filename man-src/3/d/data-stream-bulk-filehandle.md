---
title: "Data::Stream::Bulk::FileHandle(3)"
name: "data-stream-bulk-filehandle"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-stream-bulk-filehandle/"
description: "Data::Stream::Bulk::FileHandle – read lines from a filehandle"
---

<p>Data::Stream::Bulk::FileHandle – read lines from a filehandle</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Stream::Bulk::FileHandle;
  use Path::Class;
  my $s = Data::Stream::Bulk::FileHandle-&gt;new(
      filehandle =&gt; file('foo.txt')-&gt;openr,
  );</code></pre><h2>DESCRIPTION</h2>
<p>This provides a stream API for reading lines from a file.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>filehandle</dt> 
<dd>A file handle that has been opened for reading. The stream will return lines from this file, one by one.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>get_more</dt> 
<dd>See Data::Stream::Bulk::DoneFlag. <p>Returns the next line from the file, if it exists.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
