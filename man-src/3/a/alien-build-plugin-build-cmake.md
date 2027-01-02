---
title: "Alien::Build::Plugin::Build::CMake(3)"
name: "alien-build-plugin-build-cmake"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-build-cmake/"
description: "Alien::Build::Plugin::Build::CMake – CMake plugin for Alien::Build"
---

<p>Alien::Build::Plugin::Build::CMake – CMake plugin for Alien::Build</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use alienfile;
 
 share {
   plugin 'Build::CMake';
   build [
     # this is the default build step, if you do not specify one.
     [ '%{cmake}',
         @{ meta-&gt;prop-&gt;{plugin_build_cmake}-&gt;{args} },
         # ... put extra cmake args here ...
         '%{.install.extract}'
     ],
     '%{make}',
     '%{make} install',
   ];
 };</code></pre><h2>DESCRIPTION</h2>
<p>This plugin helps build alienized projects that use &quot;cmake&quot;. The intention is to make this a core Alien::Build plugin if/when it becomes stable enough.</p>
<p>This plugin provides a meta property &quot;plugin_build_cmake.args&quot; which may change over time but for the moment includes:</p>

<pre> -G %{cmake_generator}                          \
 -DCMAKE_POSITION_INDEPENDENT_CODE:BOOL=true    \
 -DCMAKE_INSTALL_PREFIX:PATH=%{.install.prefix} \
 -DCMAKE_INSTALL_LIBDIR:PATH=lib                \
 -DCMAKE_MAKE_PROGRAM:PATH=%{make}
</pre>
<p>This plugin supports out-of-source builds via the meta property &quot;out_of_source&quot;.</p> <h2>METHODS</h2> <h3>cmake_generator</h3>
<p>Returns the &quot;cmake&quot; generator according to your Perl's &quot;make&quot;.</p> <h3>is_dmake</h3>
<p>Returns true if your Perls &quot;make&quot; appears to be &quot;dmake&quot;.</p> <h2>HELPERS</h2> <h3>cmake</h3>
<p>This plugin replaces the default &quot;cmake&quot; helper with the one that comes from Alien::cmake3.</p> <h3>cmake_generator</h3>
<p>This is the appropriate &quot;cmake&quot; generator to use based on the make used by your Perl. This is frequently &quot;Unix Makefiles&quot;. One place where it may be different is if your Windows Perl uses &quot;nmake&quot;, which comes with Visual C++.</p> <h3>make</h3>
<p>This plugin <i>may</i> replace the default &quot;make&quot; helper if the default &quot;make&quot; is not supported by &quot;cmake&quot;. This is most often an issue with older versions of Strawberry Perl which used &quot;dmake&quot;. On Perls that use &quot;dmake&quot;, this plugin will search for GNU Make in the PATH, and if it can't be found will fallback on using Alien::gmake.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Alien::Build</dt> 
 
<dt>Alien::Build::Plugin::Build::Autoconf</dt> 
 
<dt>alienfile</dt> 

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
