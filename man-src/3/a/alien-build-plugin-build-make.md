---
title: "Alien::Build::Plugin::Build::Make(3)"
name: "alien-build-plugin-build-make"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-build-make/"
description: "Alien::Build::Plugin::Build::Make – Make plugin for Alien::Build"
---

<p>Alien::Build::Plugin::Build::Make – Make plugin for Alien::Build</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use alienfile;
 # For a recipe that requires GNU Make
 plugin 'Build::Make' =&gt; 'gmake';</code></pre><h2>DESCRIPTION</h2>
<p>By default Alien::Build provides a helper for the &quot;make&quot; that is used by Perl and ExtUtils::MakeMaker itself. This is handy, because it is the one make that you can mostly guarantee that you will have. Unfortunately it may be a &quot;make&quot; that isn't supported by the library or tool that you are trying to alienize. This is mostly a problem on Windows, where the supported &quot;make&quot;s for years were Microsoft's &quot;nmake&quot; and Sun's &quot;dmake&quot;, which many open source projects do not use. This plugin will alter the alienfile recipe to use a different &quot;make&quot;. It may (as in the case of &quot;gmake&quot; / Alien::gmake) automatically download and install an alienized version of that &quot;make&quot; if it is not already installed.</p>
<p>This plugin should NOT be used with other plugins that replace the &quot;make&quot; helper, like Alien::Build::Plugin::Build::CMake, Alien::Build::Plugin::Build::Autoconf, Alien::Build::Plugin::Build::MSYS. This plugin is intended instead for projects that use vanilla makefiles of a specific type.</p>
<p>This plugin is for now distributed separately from Alien::Build, but the intention is for it to soon become a core plugin for Alien::Build.</p> <h2>PROPERTIES</h2> <h3>make_type</h3>
<p>The make type needed by the alienfile recipe:</p>
<dl> 
<dt>dmake</dt> 
<dd>Sun's dmake.</dd> 
<dt>gmake</dt> 
<dd>GNU Make.</dd> 
<dt>nmake</dt> 
<dd>Microsoft's nmake. It comes with Visual C++.</dd> 
<dt>umake</dt> 
<dd>Any UNIX &quot;make&quot; Usually either BSD or GNU Make.</dd>
</dl> <h2>HELPERS</h2> <h3>make</h3>
<pre> %{make}
</pre>
<p>This plugin may change the make helper used by your alienfile recipe.</p> <h2>AUTHOR</h2>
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
