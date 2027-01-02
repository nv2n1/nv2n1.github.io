---
title: "Plack::Middleware::Debug::Base(3)"
name: "plack-middleware-debug-base"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-debug-base/"
description: "Plack::Middleware::Debug::Base – Base class for Debug panels"
---

<p>Plack::Middleware::Debug::Base – Base class for Debug panels</p> <h2>SYNOPSIS</h2>
<pre><code>  package Plack::Middleware::Debug::YourPanel;
  use parent qw(Plack::Middleware::Debug::Base);
  sub run {
      my($self, $env, $panel) = @_;
      # Do something before the application runs
      return sub {
          my $res = shift;
          # Do something after the application returns
      };
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is the base class for panels.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;run&quot;</dt> 
<dd>This method is called when a request has arrived, before the main application runs. The parameters are $env, the PSGI environment hash reference and $panel, a Plack::Middleware::Debug::Panel object. <p>If your panel needs to do some response munging, you should return a callback that takes $res the response object. Because you can return a closure, the response filter can also use $env and $panel easily.</p> </dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>INSTALLATION</h2>
<p>See perlmodinstall for information and options on installing Perl modules.</p> <h2>AVAILABILITY</h2>
<p>The latest version of this module is available from the Comprehensive Perl Archive Network (CPAN). Visit &lt;http://www.perl.com/CPAN/&gt; to find a CPAN site near you. Or see &lt;http://search.cpan.org/dist/Plack-Middleware-Debug/&gt;.</p>
<p>The development version lives at &lt;http://github.com/miyagawa/plack-middleware-debug/&gt;. Instead of sending patches, please fork this project using the standard git and github infrastructure.</p> <h2>AUTHORS</h2>
<p>Marcel Gruenauer, &quot;&lt;marcel@cpan.org&gt;&quot;</p>
<p>Tatsuhiko Miyagawa, &quot;&lt;miyagawa@bulknews.net&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2009 by Marcel Gruenauer</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
