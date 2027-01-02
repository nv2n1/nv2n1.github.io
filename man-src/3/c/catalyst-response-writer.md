---
title: "Catalyst::Response::Writer(3)"
name: "catalyst-response-writer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-response-writer/"
description: "Catalyst::Response::Writer – Proxy over the PSGI Writer"
---

<p>Catalyst::Response::Writer – Proxy over the PSGI Writer</p> <h2>SYNOPSIS</h2>
<pre><code>    sub myaction : Path {
      my ($self, $c) = @_;
      my $w = $c-&gt;response-&gt;writer_fh;
      $w-&gt;write("hello world");
      $w-&gt;close;
    }</code></pre><h2>DESCRIPTION</h2>
<p>This wraps the PSGI writer (see PSGI.pod\Delayed-Response-and-Streaming-Body) for more. We wrap this object so we can provide some additional methods that make sense from inside Catalyst</p> <h2>METHODS</h2>
<p>This class does the following methods</p> <h3>write</h3> <h3>close</h3>
<p>These delegate to the underlying PSGI writer object</p> <h3>write_encoded</h3>
<p>If the application defines a response encoding (default is UTF8) and the content type is a type that needs to be encoded (text types like HTML or XML and Javascript) we first encode the line you want to write. This is probably the thing you want to always do. If you use the \write method directly you will need to handle your own encoding.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
