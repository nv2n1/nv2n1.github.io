---
title: "Alien::Build::Plugin::Build::Autoconf(3)"
name: "alien-build-plugin-build-autoconf"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-build-autoconf/"
description: "Alien::Build::Plugin::Build::Autoconf – Autoconf plugin for Alien::Build"
---

<p>Alien::Build::Plugin::Build::Autoconf – Autoconf plugin for Alien::Build</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use alienfile;
 plugin 'Build::Autoconf';</code></pre><h2>DESCRIPTION</h2>
<p>This plugin provides some tools for building projects that use autoconf. The main thing this provides is a &quot;configure&quot; helper, documented below and the default build stage, which is:</p>

<pre> '%{configure} --disable-shared',
 '%{make}',
 '%{make} install',
</pre>
<p>On Windows, this plugin also pulls in the Alien::Build::Plugin::Build::MSYS which is required for autoconf style projects on windows.</p>
<p>The other thing that this plugin does is that it does a double staged &quot;DESTDIR&quot; install. The author has found this improves the overall reliability of Alien modules that are based on autoconf packages.</p>
<p>This plugin supports out-of-source builds (known in autoconf terms as &quot;VPATH&quot; builds) via the meta property &quot;out_of_source&quot;.</p>
<p><b>NOTE</b>: by itself, this plugin is only intended for use on packages that include a &quot;configure&quot; script. For packages that expect you to use Autotools to generate a configure script before building, you can use Alien::Autotools to generate the &quot;configure&quot; script and use this plugin to run it. For more details see the documentation for Alien::Autotools.</p> <h2>PROPERTIES</h2> <h3>with_pic</h3>
<p>Adds &quot;--with-pic&quot; option when running &quot;configure&quot;. If supported by your package, it will generate position independent code on platforms that support it. This is required to XS modules, and generally what you want.</p>
<p>autoconf normally ignores options that it does not understand, so it is usually a safe and reasonable default to include it. A small number of projects look like they use autoconf, but are really an autoconf style interface with a different implementation. They may fail if you try to provide it with options such as &quot;--with-pic&quot; that they do not recognize. Such packages are the rationale for this property.</p> <h3>msys_version</h3>
<p>The version of Alien::MSYS required if it is deemed necessary. If Alien::MSYS isn't needed (if running under Unix, or MSYS2, for example) this will do nothing.</p> <h3>config_site</h3>
<p>The content for the generated &quot;config.site&quot;.</p> <h2>HELPERS</h2> <h3>configure</h3>
<pre> %{configure}
</pre>
<p>The correct incantation to start an autoconf style &quot;configure&quot; script on your platform. Some reasonable default flags will be provided.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>&quot;SITE_CONFIG&quot;</dt> 
<dd>For a share install, this plugin needs to alter the behavior of autotools using &quot;site.config&quot;. It does this by generating a &quot;site.config&quot; file on the fly, and setting the &quot;SITE_CONFIG&quot; environment variable. In the event that you already have your own &quot;SITE_CONFIG&quot; set, that file will be sourced from the generated one, so your local defaults should still be honored, unless it is one that needs to be changed for a share install. <p>In particular, the &quot;lib&quot; directory must be overridden, because on some platforms dynamic libraries will otherwise be placed in directories that Alien::Build doesn't normally look in. Since the alienized package will be installed in a share directory, and not a system directory, that should be fine.</p> </dd> 
<dt>&quot;ALIEN_BUILD_SITE_CONFIG&quot;</dt> 
<dd>If defined, this file will be also be sourced in the generated &quot;site.config&quot;. This allows you to have local defaults for alien share installs only.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Alien::Build::Plugin::Build::MSYS, Alien::Build::Plugin, Alien::Build, Alien::Base, Alien</p>
<p>&lt;https://www.gnu.org/software/autoconf/autoconf.html&gt;</p>
<p>&lt;https://www.gnu.org/prep/standards/html_node/DESTDIR.html&gt;</p> <h2>AUTHOR</h2>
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
