---
title: "Alien::Build::Plugin::Probe(3)"
name: "alien-build-plugin-probe"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-probe/"
description: "Alien::Build::Plugin::Probe – Probe Alien::Build plugins"
---

<p>Alien::Build::Plugin::Probe – Probe Alien::Build plugins</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<p>look for libraries in known location:</p><pre><code> use alienfile;
 plugin 'Probe::CBuilder' =&gt; (
   cflags =&gt; '-I/opt/libfoo/include',
   libs   =&gt; '-L/opt/libfoo/lib -lfoo',
 );</code></pre><p>look for tools in the path:</p><pre><code> use alienfile;
 plugin 'Probe::CommandLine' =&gt; (
   command =&gt; 'gzip',
   args    =&gt; [ '--version' ],
   match   =&gt; qr/gzip/,
   version =&gt; qr/gzip ([0-9\.]+)/,
 );</code></pre><p>Use "vcpkg" for Visual C++ Perl:</p><pre><code> use alienfile;
 plugin 'Probe::Vcpkg' =&gt; 'libffi';</code></pre><h2>DESCRIPTION</h2>
<p>Probe plugins try to find existing libraries and tools <i>already</i> installed on the system. If found they can be used instead of downloading the source from the internet and building.</p>
<dl> 
<dt>Alien::Build::Plugin::Probe::CBuilder</dt> 
<dd>Use ExtUtils::CBuilder to probe for existing installed library.</dd> 
<dt>Alien::Build::Plugin::Probe::CommandLine</dt> 
<dd>Execute commands to probe for existing tools.</dd> 
<dt>Alien::Build::Plugin::Probe::Vcpkg</dt> 
<dd>Use Win32::Vcpkg to probe for existing installed library.</dd>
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
