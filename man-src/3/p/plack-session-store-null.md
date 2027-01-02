---
title: "Plack::Session::Store::Null(3)"
name: "plack-session-store-null"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-session-store-null/"
description: "Plack::Session::Store::Null – Null store"
---

<p>Plack::Session::Store::Null – Null store</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Builder;
  use Plack::Middleware::Session;
  use Plack::Session::Store::Null;
  my $app = sub {
      return [ 200, [ 'Content-Type' =&gt; 'text/plain' ], [ 'Hello Foo' ] ];
  };
  builder {
      enable 'Session',
          store =&gt; Plack::Session::Store::Null-&gt;new;
      $app;
  };</code></pre><h2>DESCRIPTION</h2>
<p>Sometimes you don't want to store anything in your sessions, but Plack::Session requires a &quot;store&quot; instance, so you can use this one and all methods will return null.</p>
<p>This is a subclass of Plack::Session::Store and implements its full interface.</p> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2009, 2010 Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
