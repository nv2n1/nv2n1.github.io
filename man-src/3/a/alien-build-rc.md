---
title: "Alien::Build::rc(3)"
name: "alien-build-rc"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-rc/"
description: "Alien::Build::rc – Alien::Build local config"
---

<p>Alien::Build::rc – Alien::Build local config</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<p>in your "~/.alienbuild/rc.pl":</p><pre><code> preload 'Foo::Bar';
 postload 'Baz::Frooble';</code></pre><h2>DESCRIPTION</h2>
<p>Alien::Build will load your &quot;~/.alienbuild/rc.pl&quot; file, if it exists before running the alienfile recipe. This allows you to alter the behavior of Alien::Build based Aliens if you have local configuration requirements. For example you can prompt before downloading remote content or fetch from a local mirror.</p> <h2>FUNCTIONS</h2> <h3>logx</h3>
<pre> log $message;
</pre>
<p>Send a message to the Alien::Build log.</p> <h3>preload_plugin</h3>
<pre> preload_plugin $plugin, @args;
</pre>
<p>Preload the given plugin, with arguments.</p> <h3>postload_plugin</h3>
<pre> postload_plugin $plugin, @args;
</pre>
<p>Postload the given plugin, with arguments.</p> <h3>preload</h3>
<p>[deprecated]</p>

<pre> preload $plugin;
</pre>
<p>Preload the given plugin.</p> <h3>postload</h3>
<p>[deprecated]</p>

<pre> postload $plugin;
</pre>
<p>Postload the given plugin.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Alien::Build::Plugin::Fetch::Cache</dt> 
 
<dt>Alien::Build::Plugin::Fetch::Prompt</dt> 
 
<dt>Alien::Build::Plugin::Fetch::Rewrite</dt> 
 
<dt>Alien::Build::Plugin::Probe::Override</dt> 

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
