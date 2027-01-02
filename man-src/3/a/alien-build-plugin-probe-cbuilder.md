---
title: "Alien::Build::Plugin::Probe::CBuilder(3)"
name: "alien-build-plugin-probe-cbuilder"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-probe-cbuilder/"
description: "Alien::Build::Plugin::Probe::CBuilder – Probe for system libraries by guessing with ExtUtils::CBuilder"
---

<p>Alien::Build::Plugin::Probe::CBuilder – Probe for system libraries by guessing with ExtUtils::CBuilder</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use alienfile;
 plugin 'Probe::CBuilder' =&gt; (
   cflags =&gt; '-I/opt/libfoo/include',
   libs   =&gt; '-L/opt/libfoo/lib -lfoo',
 );</code></pre><p>alternately:</p><pre><code> ues alienfile;
 plugin 'Probe::CBuilder' =&gt; (
   aliens =&gt; [ 'Alien::libfoo', 'Alien::libbar' ],
 );</code></pre><h2>DESCRIPTION</h2>
<p>This plugin probes for compiler and linker flags using ExtUtils::CBuilder. This is a useful alternative to Alien::Build::Plugin::PkgConfig::Negotiate for packages that do not provide a pkg-config &quot;.pc&quot; file, or for when those &quot;.pc&quot; files may not be available. (For example, on FreeBSD, &quot;libarchive&quot; is a core part of the operating system, but doesn't include a &quot;.pc&quot; file which is usually provided when you install the &quot;libarchive&quot; package on Linux).</p> <h2>PROPERTIES</h2> <h3>options</h3>
<p>Any extra options that you want to have passed into the constructor to ExtUtils::CBuilder.</p> <h3>cflags</h3>
<p>The compiler flags.</p> <h3>libs</h3>
<p>The linker flags</p> <h3>program</h3>
<p>The program to use in the test.</p> <h3>version</h3>
<p>This is a regular expression to parse the version out of the output from the test program.</p> <h3>atleast_version</h3>
<p>The minimum required version as provided by the system.</p> <h3>aliens</h3>
<p>List of aliens to query fro compiler and linker flags.</p> <h3>lang</h3>
<p>The programming language to use. One of either &quot;C&quot; or &quot;C++&quot;.</p> <h2>SEE ALSO</h2>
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
