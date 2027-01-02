---
title: "Alien::Build::Plugin::Extract::Negotiate(3)"
name: "alien-build-plugin-extract-negotiate"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-extract-negotiate/"
description: "Alien::Build::Plugin::Extract::Negotiate – Extraction negotiation plugin"
---

<p>Alien::Build::Plugin::Extract::Negotiate – Extraction negotiation plugin</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use alienfile;
 plugin 'Extract' =&gt; (
   format =&gt; 'tar.gz',
 );</code></pre><h2>DESCRIPTION</h2>
<p>This is a negotiator plugin for extracting packages downloaded from the internet. This plugin picks the best Extract plugin to do the actual work. Which plugins are picked depend on the properties you specify, your platform and environment. It is usually preferable to use a negotiator plugin rather than using a specific Extract Plugin from your alienfile.</p> <h2>PROPERTIES</h2> <h3>format</h3>
<p>The expected format for the download. Possible values include: &quot;tar&quot;, &quot;tar.gz&quot;, &quot;tar.bz2&quot;, &quot;tar.xz&quot;, &quot;zip&quot;, &quot;d&quot;.</p> <h2>METHODS</h2> <h3>pick</h3>
<pre> my $name = Alien::Build::Plugin::Extract::Negotiate-&gt;pick($format);
</pre>
<p>Returns the name of the best plugin for the given format.</p> <h2>SEE ALSO</h2>
<p>Alien::Build, alienfile, Alien::Build::MM, Alien</p> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Diab Jerius (DJERIUS)</p>
<p>Roy Storey (KIWIROY)</p>
<p>Ilya Pavlov</p>
<p>David Mertens (run4flat)</p>
<p>Mark Nunberg (mordy, mnunberg)</p>
<p>Christian Walde (Mithaldu)</p>
<p>Brian Wightman (MidLifeXis)</p>
<p>Zaki Mughal (zmughal)</p>
<p>mohawk (mohawk2, ETJ)</p>
<p>Vikas N Kumar (vikasnkumar)</p>
<p>Flavio Poletti (polettix)</p>
<p>Salvador Fandiño (salva)</p>
<p>Gianni Ceccarelli (dakkar)</p>
<p>Pavel Shaydo (zwon, trinitum)</p>
<p>Kang-min Liu (劉康民, gugod)</p>
<p>Nicholas Shipp (nshp)</p>
<p>Juan Julián Merelo Guervós (JJ)</p>
<p>Joel Berger (JBERGER)</p>
<p>Petr Písař (ppisar)</p>
<p>Lance Wicks (LANCEW)</p>
<p>Ahmad Fatoum (a3f, ATHREEF)</p>
<p>José Joaquín Atria (JJATRIA)</p>
<p>Duke Leto (LETO)</p>
<p>Shoichi Kaji (SKAJI)</p>
<p>Shawn Laffan (SLAFFAN)</p>
<p>Paul Evans (leonerd, PEVANS)</p>
<p>Håkon Hægland (hakonhagland, HAKONH)</p>
<p>nick nauwelaerts (INPHOBIA)</p>
<p>Florian Weimer</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
