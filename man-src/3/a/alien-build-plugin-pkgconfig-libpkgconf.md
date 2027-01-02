---
title: "Alien::Build::Plugin::PkgConfig::LibPkgConf(3)"
name: "alien-build-plugin-pkgconfig-libpkgconf"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-pkgconfig-libpkgconf/"
description: "Alien::Build::Plugin::PkgConfig::LibPkgConf – Probe system and determine library or tool properties using PkgConfig::LibPkgConf"
---

<p>Alien::Build::Plugin::PkgConfig::LibPkgConf – Probe system and determine library or tool properties using PkgConfig::LibPkgConf</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use alienfile;
 plugin 'PkgConfig::LibPkgConf' =&gt; (
   pkg_name =&gt; 'libfoo',
 );</code></pre><h2>DESCRIPTION</h2>
<p>Note: in most case you will want to use Alien::Build::Plugin::PkgConfig::Negotiate instead. It picks the appropriate fetch plugin based on your platform and environment. In some cases you may need to use this plugin directly instead.</p>
<p>This plugin provides Probe and Gather steps for pkg-config based packages. It uses PkgConfig::LibPkgConf to accomplish this task.</p>
<p>This plugin is part of the Alien::Build core For Now, but may be removed in a future date. While It Seemed Like A Good Idea at the time, it may not be appropriate to keep it in core. If it is spun off it will get its own distribution some time in the future.</p> <h2>PROPERTIES</h2> <h3>pkg_name</h3>
<p>The package name. If this is a list reference then .pc files with all those package names must be present. The first name will be the primary and used by default once installed. For the subsequent &quot;.pc&quot; files you can use the Alien::Base alt method to retrieve the alternate configurations once the Alien is installed.</p> <h3>atleast_version</h3>
<p>The minimum required version that is acceptable version as provided by the system.</p> <h3>exact_version</h3>
<p>The exact required version that is acceptable version as provided by the system.</p> <h3>max_version</h3>
<p>The max required version that is acceptable version as provided by the system.</p> <h3>minimum_version</h3>
<p>Alias for &quot;atleast_version&quot; for backward compatibility.</p> <h2>METHODS</h2> <h3>available</h3>
<pre> my $bool = Alien::Build::Plugin::PkgConfig::LibPkgConf-&gt;available;
</pre>
<p>Returns true if the necessary prereqs for this plugin are <i>already</i> installed.</p> <h2>SEE ALSO</h2>
<p>Alien::Build::Plugin::PkgConfig::Negotiate, Alien::Build, alienfile, Alien::Build::MM, Alien</p> <h2>AUTHOR</h2>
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
