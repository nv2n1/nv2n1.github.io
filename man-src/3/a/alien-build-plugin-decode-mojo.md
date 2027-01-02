---
title: "Alien::Build::Plugin::Decode::Mojo(3)"
name: "alien-build-plugin-decode-mojo"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin-decode-mojo/"
description: "Alien::Build::Plugin::Decode::Mojo – Plugin to extract links from HTML using Mojo::DOM or Mojo::DOM58"
---

<p>Alien::Build::Plugin::Decode::Mojo – Plugin to extract links from HTML using Mojo::DOM or Mojo::DOM58</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use alienfile;
 plugin 'Decode::Mojo';</code></pre><p>Force using "Decode::Mojo" via the download negotiator:</p><pre><code> use alienfile 1.68;
 
 configure {
   requires 'Alien::Build::Plugin::Decode::Mojo';
 };
 
 plugin 'Download' =&gt; (
   ...
   decoder =&gt; 'Decode::Mojo',
 );</code></pre><h2>DESCRIPTION</h2>
<p>Note: in most cases you will want to use Alien::Build::Plugin::Download::Negotiate instead. It picks the appropriate decode plugin based on your platform and environment. In some cases you may need to use this plugin directly instead.</p>
<p>This plugin decodes an HTML file listing into a list of candidates for your Prefer plugin. It works just like Alien::Build::Plugin::Decode::HTML except it uses either Mojo::DOM or Mojo::DOM58 to do its job.</p>
<p>This plugin is much lighter than The &quot;Decode::HTML&quot; plugin, and doesn't require XS. It is the default decode plugin used by Alien::Build::Plugin::Download::Negotiate if it detects that you need to parse an HTML index.</p> <h2>AUTHOR</h2>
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
