---
title: "FCGI::Engine::PSGI(3)"
name: "fcgi-engine-psgi"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcgi-engine-psgi/"
description: "FCGI::Engine::PSGI – Run PSGI applications with FCGI::Engine"
---

<p>FCGI::Engine::PSGI – Run PSGI applications with FCGI::Engine</p> <h2>SYNOPSIS</h2>
<pre><code>  # in scripts/my_psgi_app_fcgi.pl
  use strict;
  use warnings;
  use FCGI::Engine::PSGI;
  FCGI::Engine::PSGI-&gt;new_with_options(
      app =&gt; sub {
          my $env = shift;
          [
              200,
              [ 'Content-type' =&gt; 'text/html' ],
              [ "Hello World" ]
          ]
      }
  )-&gt;run;
  # run as normal FCGI script
  perl scripts/my_psgi_app_fcgi.pl
  # run as standalone FCGI server
  perl scripts/my_psgi_app_fcgi.pl --nproc 10 --pidfile /tmp/my_app.pid \
                                   --listen /tmp/my_app.socket --daemon
  # see also FCGI::Engine::Manager for managing
  # multiple FastCGI backends under one script</code></pre><h2>DESCRIPTION</h2>
<p>This is an extension of FCGI::Engine::Core to support PSGI applications. You can refer to the FCGI::Engine docs for most of what you need to know, the only difference being that instead of a &quot;handler_class&quot;, &quot;handler_method&quot; and &quot;handler_args&quot; you simply have the &quot;app&quot; attribute, which is expected to be a PSGI compliant application.</p> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2009-2010 Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
