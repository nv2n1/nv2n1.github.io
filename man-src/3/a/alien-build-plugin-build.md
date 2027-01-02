---
title: "Alien::Build::Plugin::Build(3)"
name: "alien-build-plugin-build"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-build/"
description: "Alien::Build::Plugin::Build – Build Alien::Build plugins"
---

<p>Alien::Build::Plugin::Build – Build Alien::Build plugins</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<p>For autoconf:</p><pre><code> use alienfile;
 plugin 'Build::Autoconf';</code></pre><p>for unixy (even on windows):</p><pre><code> use alienfile;
 plugin 'Build::MSYS';</code></pre><h2>DESCRIPTION</h2>
<p>Build plugins provide tools for building your package once it has been downloaded and extracted.</p>
<dl> 
<dt>Alien::Build::Plugin::Build::Autoconf</dt> 
<dd>For dealing with packages that are configured using autotools, or an autotools-like &quot;configure&quot; script.</dd> 
<dt>Alien::Build::Plugin::Build::CMake</dt> 
<dd>For dealing with packages that are configured and built using CMake.</dd> 
<dt>Alien::Build::Plugin::Build::Copy</dt> 
<dd>For dealing with packages that do not require any build, and can just be copied into their final location.</dd> 
<dt>Alien::Build::Plugin::Build::MSYS</dt> 
<dd>For dealing with packages that require MSYS on Windows in order to build. This plugin is typically a no-op on other platforms.</dd> 
<dt>Alien::Build::Plugin::Build::Make</dt> 
<dd>For dealing with packages that require Make to build. Several flavors of Make are supported, including GNU Make and BSD Make.</dd> 
<dt>Alien::Build::Plugin::Build::SearchDep</dt> 
<dd>Add other Aliens as dependencies.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Alien::Build, Alien::Build::Plugin</p> <h2>AUTHOR</h2>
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
