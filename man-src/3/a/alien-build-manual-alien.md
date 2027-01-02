---
title: "Alien::Build::Manual::Alien(3)"
name: "alien-build-manual-alien"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-manual-alien/"
description: "Alien::Build::Manual::Alien – General alien author documentation"
---

<p>Alien::Build::Manual::Alien – General alien author documentation</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> perldoc Alien::Build::Manual::Alien</code></pre><h2>DESCRIPTION</h2>
<p>The goal of the Alien namespace is to provide non-CPAN dependencies (so called &quot;Alien&quot; dependencies) for CPAN modules. The history and intent of this idea is documented in the documentation-only Alien module. The &quot;Alien-Build&quot; distribution provides a framework for building aliens. The intent is to fix bugs and enhance the interface of a number of common tools so that all aliens may benefit. The distribution is broken up into these parts:</p>
<dl> 
<dt>The Alien Installer (configure / build-time)</dt> 
<dd>Alien::Build and alienfile are used to detect and install aliens. They are further documented in Alien::Build::Manual::AlienAuthor.</dd> 
<dt>The Alien Runtime (runtime)</dt> 
<dd>Alien::Base is the base class for aliens in the &quot;Alien-Build&quot; system. Its use by Alien consumers is documented in Alien::Build::Manual::AlienUser.</dd> 
<dt>The Plugin system (configure / build-time)</dt> 
<dd>Because many packages are implemented using different tools, the detection, build and install logic for a particular Alien can vary a lot. As such, much of Alien::Build is implemented as a series of plugins that inherit from Alien::Build::Plugin. An overview of building your own plugins is documented in Alien::Build::Manual::PluginAuthor.</dd>
</dl>
<p>Additional useful documentation may be found here:</p>
<dl> 
<dt>FAQ</dt> 
<dd>Alien::Build::Manual::FAQ</dd> 
<dt>Contributing</dt> 
<dd>Alien::Build::Manual::Contributing</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>Alien::Build::Manual</dt> 
<dd>Other Alien::Build manuals.</dd>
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
