---
title: "Alien::Build::Log(3)"
name: "alien-build-log"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-log/"
description: "Alien::Build::Log – Alien::Build logging"
---

<p>Alien::Build::Log – Alien::Build logging</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<p>Create your custom log class:</p><pre><code> package Alien::Build::Log::MyLog;
 
 use parent qw( Alien::Build::Log );
 
 sub log
 {
   my(undef, %opt)  = @_;
   my($package, $filename, $line) = @{ $opt{caller} };
   my $message = $opt{message};
 
   ...;
 }</code></pre><p>override log class:</p><pre><code> % env ALIEN_BUILD_LOG=Alien::Build::Log::MyLog cpanm Alien::libfoo</code></pre> <h2>CONSTRUCTORS</h2> <h3>new</h3>
<pre> my $log = Alien::Build::Log-&gt;new;
</pre>
<p>Create an instance of the log class.</p> <h3>default</h3>
<pre> my $log = Alien::Build::Log-&gt;default;
</pre>
<p>Return singleton instance of log class used by Alien::Build.</p> <h2>METHODS</h2> <h3>set_log_class</h3>
<pre> Alien::Build::Log-&gt;set_log_class($class);
</pre>
<p>Set the default log class used by Alien::Build. This method will also reset the default instance used by Alien::Build. If not specified, Alien::Build::Log::Default will be used.</p> <h3>log</h3>
<pre> $log-&gt;log(%options);
</pre>
<p>Overridable method which does the actual work of the log class. Options:</p>
<dl> 
<dt>caller</dt> 
<dd>Array references containing the package, file and line number of where the log was called.</dd> 
<dt>message</dt> 
<dd>The message to log.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>ALIEN_BUILD_LOG</dt> 
<dd>The default log class used by Alien::Build.</dd>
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
