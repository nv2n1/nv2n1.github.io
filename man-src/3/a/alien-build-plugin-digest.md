---
title: "Alien::Build::Plugin::Digest(3)"
name: "alien-build-plugin-digest"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-digest/"
description: "Alien::Build::Plugin::Digest – Fetch Alien::Digest plugins"
---

<p>Alien::Build::Plugin::Digest – Fetch Alien::Digest plugins</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use alienfile;
 share {
   start_url 'http://ftp.gnu.org/gnu/make/make-3.75.tar.gz';
   plugin 'Digest' =&gt; [ SHA256 =&gt; '2bc876304905aee78abf0f7163ba55a2efcec803034f75c75d1b94650c36aba7';
   plugin 'Download';
 };</code></pre><h2>DESCRIPTION</h2>
<p>Digest plugins checks the cryptographic signatures of downloaded files. Typically you will probably want to use SHA256 via the Digest Negotiator plugin.</p>
<dl> 
<dt>Alien::Build::Plugin::Digest::Negotiate</dt> 
<dd>Negotiate the most appropriate plugin to calculate digest.</dd> 
<dt>Alien::Build::Plugin::Digest::SHA</dt> 
<dd>Use the XS based Digest::SHA for computing SHA digests. This is the default since Digest::SHA comes with recent versions of Perl.</dd> 
<dt>Alien::Build::Plugin::Digest::SHAPP</dt> 
<dd>Use the pure-perl based Digest::SHA::PurePerl for computing SHA digests.</dd>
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
