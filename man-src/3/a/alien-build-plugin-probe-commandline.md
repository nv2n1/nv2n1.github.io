---
title: "Alien::Build::Plugin::Probe::CommandLine(3)"
name: "alien-build-plugin-probe-commandline"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-probe-commandline/"
description: "Alien::Build::Plugin::Probe::CommandLine – Probe for tools or commands already available"
---

<p>Alien::Build::Plugin::Probe::CommandLine – Probe for tools or commands already available</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use alienfile;
 plugin 'Probe::CommandLine' =&gt; (
   command =&gt; 'gzip',
   args    =&gt; [ '--version' ],
   match   =&gt; qr/gzip/,
   version =&gt; qr/gzip ([0-9\.]+)/,
 );</code></pre><h2>DESCRIPTION</h2>
<p>This plugin probes for the existence of the given command line program.</p> <h2>PROPERTIES</h2> <h3>command</h3>
<p>The name of the command.</p> <h3>args</h3>
<p>The arguments to pass to the command.</p> <h3>secondary</h3>
<p>If you are using another probe plugin (such as Alien::Build::Plugin::Probe::CBuilder or Alien::Build::Plugin::PkgConfig::Negotiate) to detect the existence of a library, but also need a program to exist, then you should set secondary to a true value. For example when you need both:</p>

<pre> use alienfile;
 # requires both liblzma library and xz program
 plugin 'PkgConfig' =&gt; 'liblzma';
 plugin 'Probe::CommandLine' =&gt; (
   command   =&gt; 'xz',
   secondary =&gt; 1,
 );
</pre>
<p>When you don't:</p>

<pre> use alienfile;
 plugin 'Probe::CommandLine' =&gt; (
   command   =&gt; 'gzip',
   secondary =&gt; 0, # default
 );
</pre> <h3>match</h3>
<p>Regular expression for which the program output should match.</p> <h3>match_stderr</h3>
<p>Regular expression for which the program standard error should match.</p> <h3>version</h3>
<p>Regular expression to parse out the version from the program output. The regular expression should store the version number in $1.</p> <h3>version_stderr</h3>
<p>Regular expression to parse out the version from the program standard error. The regular expression should store the version number in $1.</p> <h3>atleast_version</h3>
<p>The minimum required version as provided by the system.</p> <h2>SEE ALSO</h2>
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
