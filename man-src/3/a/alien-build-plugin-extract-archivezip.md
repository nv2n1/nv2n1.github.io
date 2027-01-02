---
title: "Alien::Build::Plugin::Extract::ArchiveZip(3)"
name: "alien-build-plugin-extract-archivezip"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-extract-archivezip/"
description: "Alien::Build::Plugin::Extract::ArchiveZip – Plugin to extract a tarball using Archive::Zip"
---

<p>Alien::Build::Plugin::Extract::ArchiveZip – Plugin to extract a tarball using Archive::Zip</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use alienfile;
 plugin 'Extract::ArchiveZip' =&gt; (
   format =&gt; 'zip',
 );</code></pre><h2>DESCRIPTION</h2>
<p>Note: in most case you will want to use Alien::Build::Plugin::Extract::Negotiate instead. It picks the appropriate Extract plugin based on your platform and environment. In some cases you may need to use this plugin directly instead.</p>
<p><b>Note</b>: Seriously do NOT use this plugin! Archive::Zip is pretty unreliable and breaks all-the-time. If you use the negotiator plugin mentioned above, then it will prefer installing Alien::unzip, which is much more reliable than Archive::Zip.</p>
<p>This plugin extracts from an archive in zip format using Archive::Zip.</p> <h3>format</h3>
<p>Gives a hint as to the expected format. This should always be &quot;zip&quot;.</p> <h2>METHODS</h2> <h3>handles</h3>
<pre> Alien::Build::Plugin::Extract::ArchiveZip-&gt;handles($ext);
 $plugin-&gt;handles($ext);
</pre>
<p>Returns true if the plugin is able to handle the archive of the given format.</p> <h3>available</h3>
<pre> Alien::Build::Plugin::Extract::ArchiveZip-&gt;available($ext);
</pre>
<p>Returns true if the plugin has what it needs right now to extract from the given format</p> <h2>SEE ALSO</h2>
<p>Alien::Build::Plugin::Extract::Negotiate, Alien::Build, alienfile, Alien::Build::MM, Alien</p> <h2>AUTHOR</h2>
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
