---
title: "Alien::Util(3)"
name: "alien-util"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-util/"
description: "Alien::Util – Alien Utilities used at build and runtime"
---

<p>Alien::Util – Alien Utilities used at build and runtime</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use Alien::Util qw( version_cmp );</code></pre><h2>DESCRIPTION</h2>
<p>This module contains some functions used by both the Alien::Build build-time and &lt;Alien::Base&gt; run-time for Alien.</p> <h3>version_cmp</h3>
<pre>  $cmp = version_cmp($x, $y)
</pre>
<p>Comparison method used by &quot;atleast_version&quot; in Alien::Base, &quot;exact_version&quot; in Alien::Base and &quot;max_version&quot; in Alien::Base. May be useful to implement custom comparisons, or for subclasses to overload to get different version comparison semantics than the default rules, for packages that have some other rules than the <i>pkg-config</i> behaviour.</p>
<p>Should return a number less than, equal to, or greater than zero; similar in behaviour to the &quot;&lt;=&gt;&quot; and &quot;cmp&quot; operators.</p> <h2>SEE ALSO</h2>
<p>Alien::Base, alienfile, Alien::Build</p> <h2>AUTHOR</h2>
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
