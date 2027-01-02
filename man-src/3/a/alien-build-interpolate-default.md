---
title: "Alien::Build::Interpolate::Default(3)"
name: "alien-build-interpolate-default"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-interpolate-default/"
description: "Alien::Build::Interpolate::Default – Default interpolator for Alien::Build"
---

<p>Alien::Build::Interpolate::Default – Default interpolator for Alien::Build</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre> my $intr = Alien::Build::Interpolate::Default-&gt;new;
</pre> <h2>HELPERS</h2> <h3>ar</h3>
<pre> %{ar}
</pre>
<p>The ar command.</p> <h3>bison</h3>
<pre> %{bison}
</pre>
<p>Requires: Alien::bison 0.17 if not already in &quot;PATH&quot;.</p> <h3>bzip2</h3>
<pre> %{bzip2}
</pre>
<p>Requires: Alien::Libbz2 0.04 if not already in &quot;PATH&quot;.</p> <h3>cc</h3>
<pre> %{cc}
</pre>
<p>The C Compiler used to build Perl</p> <h3>cmake</h3>
<pre> %{cmake}
</pre>
<p>Requires: Alien::CMake 0.07 if cmake is not already in &quot;PATH&quot;.</p>
<p>Deprecated: Use the Alien::Build::Plugin::Build::CMake plugin instead (which will replace this helper with one that works with Alien::cmake3 that works better).</p> <h3>cp</h3>
<pre> %{cp}
</pre>
<p>The copy command.</p> <h3>devnull</h3>
<pre> %{devnull}
</pre>
<p>The null device, if available. On Unix style operating systems this will be &quot;/dev/null&quot; on Windows it is &quot;NUL&quot;.</p> <h3>flex</h3>
<pre> %{flex}
</pre>
<p>Requires: Alien::flex 0.08 if not already in &quot;PATH&quot;.</p> <h3>gmake</h3>
<pre> %{gmake}
</pre>
<p>Requires: Alien::gmake 0.11</p>
<p>Deprecated: use Alien::Build::Plugin::Build::Make instead.</p> <h3>install</h3>
<pre> %{install}
</pre>
<p>The Unix &quot;install&quot; command. Not normally available on Windows.</p> <h3>ld</h3>
<pre> %{ld}
</pre>
<p>The linker used to build Perl</p> <h3>m4</h3>
<pre> %{m4}
</pre>
<p>Requires: Alien::m4 0.08</p>
<p>Alien::m4 should pull in a version of &quot;m4&quot; that will work with Autotools.</p> <h3>make</h3>
<pre> %{make}
</pre>
<p>Make. On Unix this will be the same make used by Perl. On Windows this will be &quot;gmake&quot; or &quot;nmake&quot; if those are available, and only &quot;dmake&quot; if the first two are not available.</p> <h3>make_path</h3>
<pre> %{make_path}
</pre>
<p>Make directory, including all parent directories as needed. This is usually &quot;mkdir -p&quot; on Unix and simply &quot;md&quot; on windows.</p> <h3>nasm</h3>
<pre> %{nasm}
</pre>
<p>Requires: Alien::nasm 0.11 if not already in the &quot;PATH&quot;.</p> <h3>patch</h3>
<pre> %{patch}
</pre>
<p>Requires: Alien::patch 0.09 if not already in the &quot;PATH&quot;.</p>
<p>On Windows this will normally render &quot;patch --binary&quot;, which makes patch work like it does on Unix.</p> <h3>perl</h3>
<pre> %{perl}
</pre>
<p>Requires: Devel::FindPerl</p> <h3>pkgconf</h3>
<pre> %{pkgconf}
</pre>
<p>Requires: Alien::pkgconf 0.06.</p> <h3>cwd</h3>
<pre> %{cwd}
</pre> <h3>sh</h3>
<pre> %{sh}
</pre>
<p>Unix style command interpreter (/bin/sh).</p>
<p>Deprecated: use the Alien::Build::Plugin::Build::MSYS plugin instead.</p> <h3>rm</h3>
<pre> %{rm}
</pre>
<p>The remove command</p> <h3>xz</h3>
<pre> %{xz}
</pre>
<p>Requires: Alien::xz 0.02 if not already in the &quot;PATH&quot;.</p> <h2>AUTHOR</h2>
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
