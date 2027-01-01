---
title: "Stream::Buffered(3)"
name: "stream-buffered"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stream-buffered/"
description: "Stream::Buffered – temporary buffer to save bytes"
---

<p>Stream::Buffered – temporary buffer to save bytes</p> <h2>SYNOPSIS</h2>
<pre><code>  my $buf = Stream::Buffered-&gt;new($length);
  $buf-&gt;print($bytes);
  my $size = $buf-&gt;size;
  my $fh   = $buf-&gt;rewind;</code></pre><h2>DESCRIPTION</h2>
<p>Stream::Buffered is a buffer class to store arbitrary length of byte strings and then get a seekable filehandle once everything is buffered. It uses PerlIO and/or temporary file to save the buffer depending on the length of the size.</p> <h2>SEE ALSO</h2>
<p>Plack::Request</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p>
<p>This module is part of Plack, released as a separate distribution for easier reuse.</p> <h2>COPYRIGHT</h2>
<p>The following copyright notice applies to all the files provided in this distribution, including binary files, unless explicitly noted otherwise.</p>
<p>Copyright 2009-2011 Tatsuhiko Miyagawa</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
