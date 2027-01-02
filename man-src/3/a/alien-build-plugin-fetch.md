---
title: "Alien::Build::Plugin::Fetch(3)"
name: "alien-build-plugin-fetch"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-fetch/"
description: "Alien::Build::Plugin::Fetch – Fetch Alien::Build plugins"
---

<p>Alien::Build::Plugin::Fetch – Fetch Alien::Build plugins</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use alienfile;
 share {
   start_url 'http://ftp.gnu.org/gnu/make';
   plugin 'Download';
 };</code></pre><h2>DESCRIPTION</h2>
<p>Fetch plugins retrieve single resources from the internet. The difference between a Fetch plugin and a Download plugin is that Download plugin may fetch several resources from the internet (usually using a Fetch plugin), before finding the final archive. Normally you will not need to use Fetch plugins directly but should instead use the Alien::Build::Plugin::Download::Negotiate plugin, which will pick the best plugins for your given URL.</p>
<dl> 
<dt>Alien::Build::Plugin::Fetch::CurlCommand</dt> 
<dd>Fetch using the &quot;curl&quot; command.</dd> 
<dt>Alien::Build::Plugin::Fetch::HTTPTiny</dt> 
<dd>Fetch using HTTP::Tiny.</dd> 
<dt>Alien::Build::Plugin::Fetch::LWP</dt> 
<dd>Fetch using LWP::UserAgent.</dd> 
<dt>Alien::Build::Plugin::Fetch::Local</dt> 
<dd>Fetch from a local file. This is typically used to bundle packages with your Alien.</dd> 
<dt>Alien::Build::Plugin::Fetch::LocalDir</dt> 
<dd>Fetch from a local directory. This is typically used to bundle packages with your Alien.</dd> 
<dt>Alien::Build::Plugin::Fetch::NetFTP</dt> 
<dd>Fetch using Net::FTP. Use of FTP should be discouraged as of this writing (August 2022).</dd> 
<dt>Alien::Build::Plugin::Fetch::Wget</dt> 
<dd>Fetch using &quot;wget&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Alien::Build, Alien::Build::Plugin</p> <h2>AUTHOR</h2>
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
