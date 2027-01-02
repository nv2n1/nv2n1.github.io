---
title: "Alien::Build::Plugin::Prefer::SortVersions(3)"
name: "alien-build-plugin-prefer-sortversions"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-prefer-sortversions/"
description: "Alien::Build::Plugin::Prefer::SortVersions – Plugin to sort candidates by most recent first"
---

<p>Alien::Build::Plugin::Prefer::SortVersions – Plugin to sort candidates by most recent first</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use alienfile;
 
 plugin 'Prefer::SortVersions';</code></pre><h2>DESCRIPTION</h2>
<p>Note: in most case you will want to use Alien::Build::Plugin::Download::Negotiate instead. It picks the appropriate fetch plugin based on your platform and environment. In some cases you may need to use this plugin directly instead.</p>
<p>This Prefer plugin sorts the packages that were retrieved from a dir listing, either directly from a Fetch plugin, or from a Decode plugin. It Returns a listing with the items sorted from post preferable to least, and filters out any undesirable candidates.</p>
<p>This plugin updates the file list to include the versions that are extracted, so they can be used by other plugins, such as Alien::Build::Plugin::Prefer::BadVersion.</p> <h2>PROPERTIES</h2> <h3>filter</h3>
<p>This is a regular expression that lets you filter out files that you do not want to consider downloading. For example, if the directory listing contained tarballs and readme files like this:</p>

<pre> foo-1.0.0.tar.gz
 foo-1.0.0.readme
</pre>
<p>You could specify a filter of &quot;qr/\.tar\.gz$/&quot; to make sure only tarballs are considered for download.</p> <h3>version</h3>
<p>Regular expression to parse out the version from a filename. The regular expression should store the result in $1. The default &quot;qr/([0-9\.]+)/&quot; is frequently reasonable.</p> <h2>SEE ALSO</h2>
<p>Alien::Build::Plugin::Download::Negotiate, Alien::Build, alienfile, Alien::Build::MM, Alien</p> <h2>AUTHOR</h2>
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
