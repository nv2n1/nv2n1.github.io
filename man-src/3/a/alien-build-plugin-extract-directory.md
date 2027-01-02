---
title: "Alien::Build::Plugin::Extract::Directory(3)"
name: "alien-build-plugin-extract-directory"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-extract-directory/"
description: "Alien::Build::Plugin::Extract::Directory – Plugin to extract a downloaded directory to a build directory"
---

<p>Alien::Build::Plugin::Extract::Directory – Plugin to extract a downloaded directory to a build directory</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use alienfile;
 plugin 'Extract::Directory';</code></pre><h2>DESCRIPTION</h2>
<p>Some Download or Fetch plugins may produce a directory instead of an archive file. This plugin is used to mirror the directory from the Download step into a fresh directory in the Extract step. An example of when you might use this plugin is if you were using the &quot;git&quot; command in the Download step, which results in a directory hierarchy.</p> <h2>PROPERTIES</h2> <h3>format</h3>
<p>Should always set to &quot;d&quot; (for directories).</p> <h2>METHODS</h2> <h3>handles</h3>
<pre> Alien::Build::Plugin::Extract::Directory-&gt;handles($ext);
 $plugin-&gt;handles($ext);
</pre>
<p>Returns true if the plugin is able to handle the archive of the given format. Only returns true for &quot;d&quot; (for directory).</p> <h3>available</h3>
<pre> Alien::Build::Plugin::Extract::Directory-&gt;available($ext);
 $plugin-&gt;available($ext);
</pre>
<p>Returns true if the plugin can extract the given format with what is already installed.</p> <h2>SEE ALSO</h2>
<p>Alien::Build::Plugin::Extract::Negotiate, Alien::Build::Plugin::Extract::File, Alien::Build, alienfile, Alien::Build::MM, Alien</p> <h2>AUTHOR</h2>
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
