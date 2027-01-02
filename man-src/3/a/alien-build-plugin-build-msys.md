---
title: "Alien::Build::Plugin::Build::MSYS(3)"
name: "alien-build-plugin-build-msys"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-build-msys/"
description: "Alien::Build::Plugin::Build::MSYS – MSYS plugin for Alien::Build"
---

<p>Alien::Build::Plugin::Build::MSYS – MSYS plugin for Alien::Build</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use alienfile;
 plugin 'Build::MSYS';</code></pre><h2>DESCRIPTION</h2>
<p>This plugin sets up the MSYS environment for your build on Windows. It does not do anything on non-windows platforms. MSYS provides the essential tools for building software that is normally expected in a UNIX or POSIX environment. This like &quot;sh&quot;, &quot;awk&quot; and &quot;make&quot;. To provide MSYS, this plugin uses Alien::MSYS.</p> <h2>PROPERTIES</h2> <h3>msys_version</h3>
<p>The version of Alien::MSYS required if it is deemed necessary. If Alien::MSYS isn't needed (if running under Unix, or MSYS2, for example) this will do nothing.</p> <h2>HELPERS</h2> <h3>make</h3>
<pre> %{make}
</pre>
<p>On windows the default &quot;%{make}&quot; helper is replace with the make that comes with Alien::MSYS. This is almost certainly what you want, as most unix style make projects will not build with &quot;nmake&quot; or &quot;dmake&quot; typically used by Perl on Windows.</p> <h2>SEE ALSO</h2>
<p>Alien::Build::Plugin::Build::Autoconf, Alien::Build::Plugin, Alien::Build, Alien::Base, Alien</p>
<p>&lt;http://www.mingw.org/wiki/MSYS&gt;</p> <h2>AUTHOR</h2>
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
