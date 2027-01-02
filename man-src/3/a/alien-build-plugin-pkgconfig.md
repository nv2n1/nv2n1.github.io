---
title: "Alien::Build::Plugin::PkgConfig(3)"
name: "alien-build-plugin-pkgconfig"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-pkgconfig/"
description: "Alien::Build::Plugin::PkgConfig – PkgConfig Alien::Build plugins"
---

<p>Alien::Build::Plugin::PkgConfig – PkgConfig Alien::Build plugins</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use alienfile;
 plugin 'PkgConfig' =&gt; (
   pkg_name =&gt; 'foo',
 );</code></pre><h2>DESCRIPTION</h2>
<p>PkgConfig plugins use &quot;pkg-config&quot; or a compatible library to retrieve flags at probe and gather stages.</p>
<dl> 
<dt>Alien::Build::Plugin::PkgConfig::CommandLine</dt> 
<dd>Use the command-line &quot;pkg-config&quot; or &quot;pkgconf&quot; to get compiler and linker flags.</dd> 
<dt>Alien::Build::Plugin::PkgConfig::LibPkgConf</dt> 
<dd>Use the XS PkgConfig::LibPkgConf to get compiler and linker flags.</dd> 
<dt>Alien::Build::Plugin::PkgConfig::MakeStatic</dt> 
<dd>Convert .pc file to use static linkage by default.</dd> 
<dt>Alien::Build::Plugin::PkgConfig::MakeStatic</dt> 
<dd>Choose the best plugin to do &quot;pkg-config&quot; work. The best choice is typically platform and configuration dependent.</dd> 
<dt>Alien::Build::Plugin::PkgConfig::PP</dt> 
<dd>Use the pure-perl PkgConfig to get compiler and linker flags.</dd>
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
