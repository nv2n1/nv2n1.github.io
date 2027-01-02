---
title: "Alien::Build::Plugin::Extract::CommandLine(3)"
name: "alien-build-plugin-extract-commandline"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-extract-commandline/"
description: "Alien::Build::Plugin::Extract::CommandLine – Plugin to extract an archive using command line tools"
---

<p>Alien::Build::Plugin::Extract::CommandLine – Plugin to extract an archive using command line tools</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use alienfile;
 plugin 'Extract::CommandLine' =&gt; (
   format =&gt; 'tar.gz',
 );</code></pre><h2>DESCRIPTION</h2>
<p>Note: in most case you will want to use Alien::Build::Plugin::Extract::Negotiate instead. It picks the appropriate Extract plugin based on your platform and environment. In some cases you may need to use this plugin directly instead.</p>
<p>This plugin extracts from an archive in various formats using command line tools.</p> <h2>PROPERTIES</h2> <h3>format</h3>
<p>Gives a hint as to the expected format.</p> <h3>gzip_cmd</h3>
<p>The &quot;gzip&quot; command, if available. &quot;undef&quot; if not available.</p> <h3>bzip2_cmd</h3>
<p>The &quot;bzip2&quot; command, if available. &quot;undef&quot; if not available.</p> <h3>xz_cmd</h3>
<p>The &quot;xz&quot; command, if available. &quot;undef&quot; if not available.</p> <h3>tar_cmd</h3>
<p>The &quot;tar&quot; command, if available. &quot;undef&quot; if not available.</p> <h3>unzip_cmd</h3>
<p>The &quot;unzip&quot; command, if available. &quot;undef&quot; if not available.</p> <h2>METHODS</h2> <h3>handles</h3>
<pre> Alien::Build::Plugin::Extract::CommandLine-&gt;handles($ext);
 $plugin-&gt;handles($ext);
</pre>
<p>Returns true if the plugin is able to handle the archive of the given format.</p> <h3>available</h3>
<pre> Alien::Build::Plugin::Extract::CommandLine-&gt;available($ext);
</pre>
<p>Returns true if the plugin is available to extract without installing anything new.</p> <h2>SEE ALSO</h2>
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
