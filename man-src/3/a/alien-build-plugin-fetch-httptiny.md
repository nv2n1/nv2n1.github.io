---
title: "Alien::Build::Plugin::Fetch::HTTPTiny(3)"
name: "alien-build-plugin-fetch-httptiny"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-fetch-httptiny/"
description: "Alien::Build::Plugin::Fetch::HTTPTiny – Plugin for fetching files using HTTP::Tiny"
---

<p>Alien::Build::Plugin::Fetch::HTTPTiny – Plugin for fetching files using HTTP::Tiny</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use alienfile;
 share {
   start_url 'http://ftp.gnu.org/gnu/make';
   plugin 'Fetch::HTTPTiny';
 };</code></pre><h2>DESCRIPTION</h2>
<p>Note: in most case you will want to use Alien::Build::Plugin::Download::Negotiate instead. It picks the appropriate fetch plugin based on your platform and environment. In some cases you may need to use this plugin directly instead.</p>
<p>This fetch plugin fetches files and directory listings via the &quot;http&quot; and &quot;https&quot; protocol using HTTP::Tiny. If the URL specified uses the &quot;https&quot; scheme, then the required SSL modules will automatically be injected as requirements. If your initial URL is not &quot;https&quot;, but you know that it will be needed on a subsequent request you can use the ssl property below.</p> <h2>PROPERTIES</h2> <h3>url</h3>
<p>The initial URL to fetch. This may be a directory listing (in HTML) or the final file.</p> <h3>ssl</h3>
<p>If set to true, then the SSL modules required to make an &quot;https&quot; connection will be added as prerequisites.</p> <h2>SEE ALSO</h2>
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
