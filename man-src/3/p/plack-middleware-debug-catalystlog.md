---
title: "Plack::Middleware::Debug::CatalystLog(3)"
name: "plack-middleware-debug-catalystlog"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-debug-catalystlog/"
description: "Plack::Middleware::Debug::Environment – Debug panel to inspect the environment"
---

<p>Plack::Middleware::Debug::Environment – Debug panel to inspect the environment</p> <h2>SYNOPSIS</h2>
<pre><code>  builder {
      enable "Debug";
      enable "Debug::CatalystLog";
      sub { MyApp-&gt;run(@_) };
  };</code></pre><h2>DESCRIPTION</h2>
<p>This debug panel captures the logging output from Catalyst applications.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>INSTALLATION</h2>
<p>See perlmodinstall for information and options on installing Perl modules.</p> <h2>AVAILABILITY</h2>
<p>The latest version of this module is available from the Comprehensive Perl Archive Network (CPAN). Visit &lt;http://www.perl.com/CPAN/&gt; to find a CPAN site near you. Or see &lt;http://search.cpan.org/dist/Plack-Middleware-Debug/&gt;.</p>
<p>The development version lives at &lt;http://github.com/miyagawa/plack-middleware-debug/&gt;. Instead of sending patches, please fork this project using the standard git and github infrastructure.</p> <h2>AUTHORS</h2>
<p>Marcel Gruenauer, &quot;&lt;marcel@cpan.org&gt;&quot;</p>
<p>Tatsuhiko Miyagawa, &quot;&lt;miyagawa@bulknews.net&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2009 by Marcel Gruenauer</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
