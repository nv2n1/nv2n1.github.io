---
title: "Alien::Build::Plugin::Fetch::Local(3)"
name: "alien-build-plugin-fetch-local"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-fetch-local/"
description: "Alien::Build::Plugin::Fetch::Local – Plugin for fetching a local file"
---

<p>Alien::Build::Plugin::Fetch::Local – Plugin for fetching a local file</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use alienfile;
 share {
   start_url 'patch/libfoo-1.00.tar.gz';
   plugin 'Fetch::Local';
 };</code></pre><h2>DESCRIPTION</h2>
<p>Note: in most case you will want to use Alien::Build::Plugin::Download::Negotiate instead. It picks the appropriate fetch plugin based on your platform and environment. In some cases you may need to use this plugin directly instead.</p>
<p>This fetch plugin fetches files from the local file system. It is mostly useful if you intend to bundle packages (as tarballs or zip files) with your Alien. If you intend to bundle a source tree, use Alien::Build::Plugin::Fetch::LocalDir.</p> <h2>PROPERTIES</h2> <h3>url</h3>
<p>The initial URL to fetch. This may be a &quot;file://&quot; style URL, or just the path on the local system.</p> <h3>root</h3>
<p>The directory from which the URL should be relative. The default is usually reasonable.</p> <h3>ssl</h3>
<p>This property is for compatibility with other fetch plugins, but is not used.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Alien::Build::Plugin::Download::Negotiate</dt> 
 
<dt>Alien::Build::Plugin::Fetch::LocalDir</dt> 
 
<dt>Alien::Build</dt> 
 
<dt>alienfile</dt> 
 
<dt>Alien::Build::MM</dt> 
 
<dt>Alien</dt> 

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
