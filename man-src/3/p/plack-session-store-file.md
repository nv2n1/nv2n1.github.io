---
title: "Plack::Session::Store::File(3)"
name: "plack-session-store-file"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-session-store-file/"
description: "Plack::Session::Store::File – Basic file-based session store"
---

<p>Plack::Session::Store::File – Basic file-based session store</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Builder;
  use Plack::Middleware::Session;
  use Plack::Session::Store::File;
  my $app = sub {
      return [ 200, [ 'Content-Type' =&gt; 'text/plain' ], [ 'Hello Foo' ] ];
  };
  builder {
      enable 'Session',
          store =&gt; Plack::Session::Store::File-&gt;new(
              dir =&gt; '/path/to/sessions'
          );
      $app;
  };
  # with custom serializer/deserializer
  builder {
      enable 'Session',
          store =&gt; Plack::Session::Store::File-&gt;new(
              dir          =&gt; '/path/to/sessions',
              # YAML takes it's args the opposite order
              serializer   =&gt; sub { YAML::DumpFile( reverse @_ ) },
              deserializer =&gt; sub { YAML::LoadFile( @_ ) },
          );
      $app;
  };</code></pre><h2>DESCRIPTION</h2>
<p>This implements a basic file based storage for session data. By default it will use Storable to serialize and deserialize the data, but this can be configured easily.</p>
<p>This is a subclass of Plack::Session::Store and implements its full interface.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new ( </b><b>%params</b><b> )</b></dt> 
<dd>The %params can include <i>dir</i>, <i>serializer</i> and <i>deserializer</i> options. It will check to be sure that the <i>dir</i> is writeable for you.</dd> 
<dt><b>dir</b></dt> 
<dd>This is the directory to store the session data files in, if nothing is provided then File::Spec's <b>tmpdir()</b> is used to determine the system's temp dir.</dd> 
<dt><b>serializer</b></dt> 
<dd>This is a CODE reference that implements the serialization logic. The CODE ref gets two arguments, the $value, which is a HASH reference to be serialized, and the $file_path to save it to. It is not expected to return anything.</dd> 
<dt><b>deserializer</b></dt> 
<dd>This is a CODE reference that implements the deserialization logic. The CODE ref gets one argument, the $file_path to load the data from. It is expected to return a HASH reference.</dd>
</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2009, 2010 Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
