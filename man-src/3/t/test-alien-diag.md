---
title: "Test::Alien::Diag(3)"
name: "test-alien-diag"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-alien-diag/"
description: "Test::Alien::Diag – Print out standard diagnostic for Aliens in the test step."
---

<p>Test::Alien::Diag – Print out standard diagnostic for Aliens in the test step.</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use Test2::V0;
 use Test::Alien::Diag qw( alien_diag );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an &quot;alien_diag&quot; method that prints out diagnostics useful for cpantesters and other bug reports that gives a quick summary of the important settings like &quot;clfags&quot; and &quot;libs&quot;.</p> <h2>FUNCTIONS</h2> <h3>alien_diag</h3>
<pre> alien_diag @aliens;
</pre>
<p>prints out diagnostics for each given alien. Each alien must be the class name of an alien.</p>
<p>[version 2.68]</p>

<pre> alien_diag @aliens, \%options;
</pre>
<p>Starting with Alien::Build 2.68, you can provide an option hash to adjust the behavior of &quot;alien_diag&quot;. Valid options are:</p>
<dl> 
<dt>properties</dt> 
<dd>Additional properties to display in the diagnostic. Useful when you have an Alien with custom properties defined in the subclass.</dd> 
<dt>list_properties</dt> 
<dd>Additional properties that are returned as a list to display in the diagnostic. Useful when you have an Alien with customer properties that return a list.</dd>
</dl> <h2>AUTHOR</h2>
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
