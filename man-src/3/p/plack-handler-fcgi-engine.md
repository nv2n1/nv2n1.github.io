---
title: "Plack::Handler::FCGI::Engine(3)"
name: "plack-handler-fcgi-engine"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-handler-fcgi-engine/"
description: "Plack::Handler::FCGI::Engine – A Plack::Handler backend for FCGI::Engine"
---

<p>Plack::Handler::FCGI::Engine – A Plack::Handler backend for FCGI::Engine</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Handler::FCGI::Engine;
  my $handler = Plack::Handler::FCGI::Engine-&gt;new(
      nproc  =&gt; $num_proc,
      listen =&gt; $listen,
      detach =&gt; 1,
  );
  $handler-&gt;run($app);</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of Plack::Handler::FCGI which will use the Plack::Handler::FCGI::Engine::ProcManager process manager by default, instead of FCGI::ProcManager.</p> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2009-2010 Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
