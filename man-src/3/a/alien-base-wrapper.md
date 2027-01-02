---
title: "Alien::Base::Wrapper(3)"
name: "alien-base-wrapper"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-base-wrapper/"
description: "Alien::Base::Wrapper – Compiler and linker wrapper for Alien"
---

<p>Alien::Base::Wrapper – Compiler and linker wrapper for Alien</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<p>From the command line:</p><pre><code> % perl -MAlien::Base::Wrapper=Alien::Foo,Alien::Bar -e cc -- -o foo.o -c foo.c
 % perl -MAlien::Base::Wrapper=Alien::Foo,Alien::Bar -e ld -- -o foo foo.o</code></pre><p>From Makefile.PL (static):</p><pre><code> use ExtUtils::MakeMaker;
 use Alien::Base::Wrapper ();
 
 WriteMakefile(
   Alien::Base::Wrapper-&gt;new( 'Alien::Foo', 'Alien::Bar')-&gt;mm_args2(
     'NAME'              =&gt; 'Foo::XS',
     'VERSION_FROM'      =&gt; 'lib/Foo/XS.pm',
   ),
 );
From Makefile.PL (static with wrapper)
 use Alien::Base::Wrapper qw( WriteMakefile);
 
 WriteMakefile(
   'NAME'              =&gt; 'Foo::XS',
   'VERSION_FROM'      =&gt; 'lib/Foo/XS.pm',
   'alien_requires'    =&gt; {
     'Alien::Foo' =&gt; 0,
     'Alien::Bar' =&gt; 0,
   },
 );</code></pre><p>From Makefile.PL (dynamic):</p><pre><code> use Devel::CheckLib qw( check_lib );
 use ExtUtils::MakeMaker 6.52;
 
 my @mm_args;
 my @libs;
 
 if(check_lib( lib =&gt; [ 'foo' ] )
 {
   push @mm_args, LIBS =&gt; [ '-lfoo' ];
 }
 else
 {
   push @mm_args,
     CC =&gt; '$(FULLPERL) -MAlien::Base::Wrapper=Alien::Foo -e cc --',
     LD =&gt; '$(FULLPERL) -MAlien::Base::Wrapper=Alien::Foo -e ld --',
     BUILD_REQUIRES =&gt; {
       'Alien::Foo'           =&gt; 0,
       'Alien::Base::Wrapper' =&gt; 0,
     }
   ;
 }
 
 WriteMakefile(
   'NAME'         =&gt; 'Foo::XS',
   'VERSION_FROM' =&gt; 'lib/Foo/XS.pm',
   'CONFIGURE_REQUIRES =&gt; {
     'ExtUtils::MakeMaker' =&gt; 6.52,
   },
   @mm_args,
 );</code></pre><h2>DESCRIPTION</h2>
<p>This module acts as a wrapper around one or more Alien modules. It is designed to work with Alien::Base based aliens, but it should work with any Alien which uses the same essential API.</p>
<p>In the first example (from the command line), this class acts as a wrapper around the compiler and linker that Perl is configured to use. It takes the normal compiler and linker flags and adds the flags provided by the Aliens specified, and then executes the command. It will print the command to the console so that you can see exactly what is happening.</p>
<p>In the second example (from Makefile.PL non-dynamic), this class is used to generate the appropriate ExtUtils::MakeMaker (EUMM) arguments needed to &quot;WriteMakefile&quot;.</p>
<p>In the third example (from Makefile.PL dynamic), we do a quick check to see if the simple linker flag &quot;-lfoo&quot; will work, if so we use that. If not, we use a wrapper around the compiler and linker that will use the alien flags that are known at build time. The problem that this form attempts to solve is that compiler and linker flags typically need to be determined at <i>configure</i> time, when a distribution is installed, meaning if you are going to use an Alien module then it needs to be a configure prerequisite, even if the library is already installed and easily detected on the operating system.</p>
<p>The author of this module believes that the third (from Makefile.PL dynamic) form is somewhat unnecessary. Alien modules based on Alien::Base have a few prerequisites, but they are well maintained and reliable, so while there is a small cost in terms of extra dependencies, the overall reliability thanks to reduced overall complexity.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre> my $abw = Alien::Base::Wrapper-&gt;new(@aliens);
</pre>
<p>Instead of passing the aliens you want to use into this modules import you can create a non-global instance of &quot;Alien::Base::Wrapper&quot; using the OO interface.</p> <h2>FUNCTIONS</h2> <h3>cc</h3>
<pre> % perl -MAlien::Base::Wrapper=Alien::Foo -e cc -- cflags
</pre>
<p>Invoke the C compiler with the appropriate flags from &quot;Alien::Foo&quot; and what is provided on the command line.</p> <h3>ld</h3>
<pre> % perl -MAlien::Base::Wrapper=Alien::Foo -e ld -- ldflags
</pre>
<p>Invoke the linker with the appropriate flags from &quot;Alien::Foo&quot; and what is provided on the command line.</p> <h3>mm_args</h3>
<pre> my %args = $abw-&gt;mm_args;
 my %args = Alien::Base::Wrapper-&gt;mm_args;
</pre>
<p>Returns arguments that you can pass into &quot;WriteMakefile&quot; to compile/link against the specified Aliens. Note that this does not set &quot;CONFIGURE_REQUIRES&quot;. You probably want to use &quot;mm_args2&quot; below instead for that reason.</p> <h3>mm_args2</h3>
<pre> my %args = $abw-&gt;mm_args2(%args);
 my %args = Alien::Base::Wrapper-&gt;mm_args2(%args);
</pre>
<p>Returns arguments that you can pass into &quot;WriteMakefile&quot; to compile/link against. It works a little differently from &quot;mm_args&quot; above in that you can pass in arguments. It also adds the appropriate &quot;CONFIGURE_REQUIRES&quot; for you so you do not have to do that explicitly.</p> <h3>mb_args</h3>
<pre> my %args = $abw-&gt;mb_args;
 my %args = Alien::Base::Wrapper-&gt;mb_args;
</pre>
<p>Returns arguments that you can pass into the constructor to Module::Build.</p> <h3>WriteMakefile</h3>
<pre> use Alien::Base::Wrapper qw( WriteMakefile );
 WriteMakefile(%args, alien_requires =&gt; \%aliens);
 WriteMakefile(%args, alien_requires =&gt; \@aliens);
</pre>
<p>This is a thin wrapper around &quot;WriteMakefile&quot; from ExtUtils::MakeMaker, which adds the given aliens to the configure requirements and sets the appropriate compiler and linker flags.</p>
<p>If the aliens are specified as a hash reference, then the keys are the module names and the values are the versions. For a list it is just the name of the aliens.</p>
<p>For the list form you can specify a version by appending &quot;=version&quot; to the name of the Aliens, that is:</p>

<pre> WriteMakefile(
   alien_requires =&gt; [ 'Alien::libfoo=1.23', 'Alien::libbar=4.56' ],
 );
</pre>
<p>The list form is recommended if the ordering of the aliens matter. The aliens are sorted in the hash form to make it consistent, but it may not be the order that you want.</p> <h2>ENVIRONMENT</h2>
<p>Alien::Base::Wrapper responds to these environment variables:</p>
<dl> 
<dt>ALIEN_BASE_WRAPPER_QUIET</dt> 
<dd>If set to true, do not print the command before executing</dd>
</dl> <h2>SEE ALSO</h2>
<p>Alien::Base, Alien::Base</p> <h2>AUTHOR</h2>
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
