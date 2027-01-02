---
title: "Alien::Build::MM(3)"
name: "alien-build-mm"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-mm/"
description: "Alien::Build::MM – Alien::Build installer code for ExtUtils::MakeMaker"
---

<p>Alien::Build::MM – Alien::Build installer code for ExtUtils::MakeMaker</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<p>In your "Makefile.PL":</p><pre><code> use ExtUtils::MakeMaker;
 use Alien::Build::MM;
 
 my $abmm = Alien::Build::MM-&gt;new;
 
 WriteMakefile($abmm-&gt;mm_args(
   ABSTRACT     =&gt; 'Discover or download and install libfoo',
   DISTNAME     =&gt; 'Alien-Libfoo',
   NAME         =&gt; 'Alien::Libfoo',
   VERSION_FROM =&gt; 'lib/Alien/Libfoo.pm',
   ...
 ));
 
 sub MY::postamble {
   $abmm-&gt;mm_postamble(@_);
 }
 
 sub MY::install {
   $abmm-&gt;mm_install(@_);
 }</code></pre><p>In your "lib/Alien/Libfoo.pm":</p><pre><code> package Alien::Libfoo;
 use parent qw( Alien::Base );
 1;</code></pre><p>In your alienfile (needs to be named "alienfile" and should be in the root of your dist):</p><pre><code> use alienfile;
 
 plugin 'PkgConfig' =&gt; 'libfoo';
 
 share {
   start_url 'http://libfoo.org';
   ...
 };</code></pre><h2>DESCRIPTION</h2>
<p>This class allows you to use Alien::Build and Alien::Base with ExtUtils::MakeMaker. It load the alienfile recipe in the root of your Alien dist, updates the prereqs passed into &quot;WriteMakefile&quot; if any are specified by your alienfile or its plugins, and adds a postamble to the &quot;Makefile&quot; that will download/build/test the alienized package as appropriate.</p>
<p>The alienfile must be named &quot;alienfile&quot;.</p>
<p>If you are using Dist::Zilla to author your Alien dist, you should consider using the Dist::Zilla::Plugin::AlienBuild plugin.</p>
<p>I personally don't recommend it, but if you want to use Module::Build instead, you can use Alien::Build::MB.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre> my $abmm = Alien::Build::MM-&gt;new;
</pre>
<p>Create a new instance of Alien::Build::MM.</p> <h2>PROPERTIES</h2> <h3>build</h3>
<pre> my $build = $abmm-&gt;build;
</pre>
<p>The Alien::Build instance.</p> <h3>alienfile_meta</h3>
<pre> my $bool = $abmm-&gt;alienfile_meta
</pre>
<p>Set to a false value, in order to turn off the x_alienfile meta</p> <h3>clean_install</h3>
<pre> my $bool = $abmm-&gt;clean_install;
</pre>
<p>Set to a true value, in order to clean the share directory prior to installing. If you use this you have to make sure that you install the install handler in your &quot;Makefile.PL&quot;:</p>

<pre> $abmm = Alien::Build::MM-&gt;new(
   clean_install =&gt; 1,
 );
 
 ...
 
 sub MY::install {
   $abmm-&gt;mm_install(@_);
 }
</pre> <h2>METHODS</h2> <h3>mm_args</h3>
<pre> my %args = $abmm-&gt;mm_args(%args);
</pre>
<p>Adjust the arguments passed into &quot;WriteMakefile&quot; as needed by Alien::Build.</p> <h3>mm_postamble</h3>
<pre> my $postamble $abmm-&gt;mm_postamble;
 my $postamble $abmm-&gt;mm_postamble($mm);
</pre>
<p>Returns the postamble for the &quot;Makefile&quot; needed for Alien::Build. This adds the following &quot;make&quot; targets which are normally called when you run &quot;make all&quot;, but can be run individually if needed for debugging.</p>
<dl> 
<dt>alien_prefix</dt> 
<dd>Determines the final install prefix (&quot;%{.install.prefix}&quot;).</dd> 
<dt>alien_version</dt> 
<dd>Determine the perl_module_version (&quot;%{.runtime.perl_module_version}&quot;)</dd> 
<dt>alien_download</dt> 
<dd>Downloads the source from the internet. Does nothing for a system install.</dd> 
<dt>alien_build</dt> 
<dd>Build from source (if a share install). Gather configuration (for either system or share install).</dd> 
<dt>alien_prop, alien_prop_meta, alien_prop_install, alien_prop_runtime</dt> 
<dd>Prints the meta, install and runtime properties for the Alien.</dd> 
<dt>alien_realclean, alien_clean</dt> 
<dd>Removes the alien specific files. These targets are executed when you call the &quot;realclean&quot; and &quot;clean&quot; targets respectively.</dd> 
<dt>alien_clean_install</dt> 
<dd>Cleans out the Alien's share directory. Caution should be used in invoking this target directly, as if you do not understand what you are doing you are likely to break your already installed Alien.</dd>
</dl> <h3>mm_install</h3>
<pre> sub MY::install {
   $abmm-&gt;mm_install(@_);
 }
</pre>
<p><b>EXPERIMENTAL</b></p>
<p>Adds an install rule to clean the final install dist directory prior to installing.</p> <h2>SEE ALSO</h2>
<p>Alien::Build, Alien::Base, Alien, Dist::Zilla::Plugin::AlienBuild, Alien::Build::MB</p> <h2>AUTHOR</h2>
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
