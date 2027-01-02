---
title: "Poet(3)"
name: "poet"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poet/"
description: "Poet – a modern Perl web framework for Mason developers"
---

<p>Poet -- a modern Perl web framework for Mason developers</p> <h2>SYNOPSIS</h2>
<pre><code>  % poet new MyApp
  my_app/.poet_root
  my_app/bin/app.psgi
  ...
  % my_app/bin/run.pl
  Running plackup --Reload ... --env development --port 5000
  Watching ... for file updates.
  HTTP::Server::PSGI: Accepting connections at http://0:5000/</code></pre><h2>DESCRIPTION</h2>
<p>Poet is a modern Perl web framework designed especially for Mason developers. It uses PSGI/Plack for server integration, Mason for request routing and templating, and a selection of best-of-breed CPAN modules for caching, logging and configuration.</p> <h2>FEATURES</h2>
<ul> <li>A common-sense directory hierarchy for web development</li> <li>A configuration system that scales elegantly with multiple coders and multiple layers (development/production)</li> <li>Integration with Log4perl for logging, wrapped with dead-simple configuration</li> <li>Integration with CHI for powerful and flexible caching</li> <li>The power of Mason, an object-oriented templating system, for request routing and content generation</li> <li>Easy access to common objects and utilities from anywhere in your application</li> <li>Conventions and defaults based on the author's best practices from over fifteen years of Perl web development; and</li> <li>The freedom to override just about any of Poet's behaviors</li>
</ul> <h2>DOCUMENTATION</h2>
<p>All documentation is indexed at Poet::Manual.</p> <h2>SUPPORT</h2>
<p>For now Poet will share a mailing list and IRC with Mason. The Mason mailing list is &quot;mason-users@lists.sourceforge.net&quot;; you must be subscribed &lt;https://lists.sourceforge.net/lists/listinfo/mason-users&gt; to send a message. The Mason IRC channel is #mason &lt;irc://irc.perl.org/#mason&gt;.</p>
<p>Bugs and feature requests will be tracked at RT:</p>

<pre>    http://rt.cpan.org/NoAuth/Bugs.html?Dist=Poet
    bug-poet@rt.cpan.org
</pre>
<p>The latest source code can be browsed and fetched at:</p>

<pre>    http://github.com/jonswar/perl-poet
    git clone git://github.com/jonswar/perl-poet.git
</pre> <h2>ACKNOWLEDGEMENTS</h2>
<p>Poet was originally designed and developed for the Digital Media group of the Hearst Corporation, a diversified media company based in New York City. Many thanks to Hearst for agreeing to this open source release. However, Hearst has no direct involvement with this open source release and bears no responsibility for its support or maintenance.</p> <h2>SEE ALSO</h2>
<p>Mason, Plack, PSGI</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
