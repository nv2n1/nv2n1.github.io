---
title: "Alien::Build::Plugin::Decode::DirListingFtpcopy(3)"
name: "alien-build-plugin-decode-dirlistingftpcopy"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-decode-dirlistingftpcopy/"
description: "Alien::Build::Plugin::Decode::DirListingFtpcopy – Plugin to extract links from a directory listing using ftpcopy"
---

<p>Alien::Build::Plugin::Decode::DirListingFtpcopy – Plugin to extract links from a directory listing using ftpcopy</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use alienfile;
 plugin 'Decode::DirListingFtpcopy';</code></pre><h2>DESCRIPTION</h2>
<p>Note: in most case you will want to use Alien::Build::Plugin::Download::Negotiate instead. It picks the appropriate decode plugin based on your platform and environment. In some cases you may need to use this plugin directly instead.</p>
<p>This plugin decodes a ftp file listing into a list of candidates for your Prefer plugin. It is useful when fetching from an FTP server via Alien::Build::Plugin::Fetch::LWP. It is different from the similarly named Alien::Build::Plugin::Decode::DirListingFtpcopy in that it uses File::Listing::Ftpcopy instead of File::Listing. The rationale for the &quot;Ftpcopy&quot; version is that it supports a different set of FTP servers, including OpenVMS. In most cases, however, you probably want to use the non &quot;Ftpcopy&quot; version since it is pure perl.</p> <h2>SEE ALSO</h2>
<p>Alien::Build::Plugin::Download::Negotiate, Alien::Build::Plugin::Decode::DirListing, Alien::Build, alienfile, Alien::Build::MM, Alien</p> <h2>AUTHOR</h2>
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
