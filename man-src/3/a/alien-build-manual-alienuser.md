---
title: "Alien::Build::Manual::AlienUser(3)"
name: "alien-build-manual-alienuser"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-manual-alienuser/"
description: "Alien::Build::Manual::AlienUser – Alien user documentation"
---

<p>Alien::Build::Manual::AlienUser – Alien user documentation</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> perldoc Alien::Build::Manual::AlienUser</code></pre><h2>DESCRIPTION</h2>
<p>This document is intended for a user of an Alien::Base based Alien module's user. Although specifically geared for Alien::Base subclasses, it may have some useful hints for Alien in general.</p>
<p>Full working examples of how to use an Alien module are also bundled with Alien::Build in the distribution's &quot;example/user&quot; directory. Those examples use Alien::xz, which uses alienfile + Alien::Build + Alien::Base.</p>
<p>The following documentation will assume you are trying to use an Alien called &quot;Alien::Foo&quot; which provides the library &quot;libfoo&quot; and the command line tool &quot;foo&quot;. Many Aliens will only provide one or the other.</p>
<p>The best interface to use for using Alien::Base based aliens is Alien::Base::Wrapper. This allows you to combine multiple aliens together and handles a number of corner obscure corner cases that using Aliens directly does not. Also as of 0.64, Alien::Base::Wrapper comes bundled with Alien::Build and Alien::Base anyway, so it is not an extra dependency.</p>
<p>What follows are the main use cases.</p> <h3>ExtUtils::MakeMaker</h3>
<pre> use ExtUtils::MakeMaker;
 use Alien::Base::Wrapper ();
 
 WriteMakefile(
   Alien::Base::Wrapper-&gt;new('Alien::Foo')-&gt;mm_args2(
     NAME =&gt; 'FOO::XS',
     ...
   ),
 );
</pre>
<p>Alien::Base::Wrapper will take a hash of &quot;WriteMakefile&quot; arguments and insert the appropriate compiler and linker flags for you. This is recommended over doing this yourself as the exact incantation to get EUMM to work is tricky to get right.</p>
<p>The &quot;mm_args2&quot; method will also set your &quot;CONFIGURE_REQUIRES&quot; for Alien::Base::Wrapper, ExtUtils::MakeMaker and any aliens that you specify.</p> <h3>Module::Build</h3>
<pre> use Module::Build;
 use Alien::Base::Wrapper qw( Alien::Foo !export );
 use Alien::Foo;
 
 my $build = Module::Build-&gt;new(
   ...
   configure_requires =&gt; {
     'Alien::Base::Wrapper' =&gt; '0',
     'Alien::Foo'           =&gt; '0',
     ...
   },
   Alien::Base::Wrapper-&gt;mb_args,
   ...
 );
 
 $build-&gt;create_build_script;
</pre>
<p>For Module::Build you can also use Alien::Base::Wrapper, but you will have to specify the &quot;configure_requires&quot; yourself.</p> <h3>Inline::C / Inline::CPP</h3>
<pre> use Inline 0.56 with =&gt; 'Alien::Foo';
</pre>
<p>Inline::C and Inline::CPP can be configured to use an Alien::Base based Alien with the &quot;with&quot; keyword.</p> <h3>ExtUtils::Depends</h3>
<pre> use ExtUtils::MakeMaker;
 use ExtUtils::Depends;
 
 my $pkg = ExtUtils::Depends-&gt;new(&quot;Alien::Foo&quot;);
 
 WriteMakefile(
   ...
   $pkg-&gt;get_makefile_vars,
   ...
 );
</pre>
<p>ExtUtils::Depends works similar to Alien::Base::Wrapper, but uses the Inline interface under the covers.</p> <h3>Dist::Zilla</h3>
<pre> [@Filter]
 -bundle = @Basic
 -remove = MakeMaker
 
 [Prereqs / ConfigureRequires]
 Alien::Foo = 0
 
 [MakeMaker::Awesome]
 header = use Alien::Base::Wrapper qw( Alien::Foo !export );
 WriteMakefile_arg = Alien::Base::Wrapper-&gt;mm_args
</pre> <h3>FFI::Platypus</h3>
<p>Requires &quot;Alien::Foo&quot; always:</p>

<pre> use FFI::Platypus;
 use Alien::Foo;
 
 my $ffi = FFI::Platypus-&gt;new(
   lib =&gt; [ Alien::Foo-&gt;dynamic_libs ],
 );
</pre>
<p>Use &quot;Alien::Foo&quot; in fallback mode:</p>

<pre> use FFI::Platypus;
 use FFI::CheckLib 0.28 qw( find_lib_or_die );
 use Alien::Foo;
 
 my $ffi = FFI::Platypus-&gt;new(
   lib =&gt; [ find_lib_or_die lib =&gt; 'foo', alien =&gt; ['Alien::Foo'] ],
 );
</pre>
<p>If you are going to always require an Alien you can just call &quot;dynamic_libs&quot; and pass it into FFI::Platypus' lib method. You should consider using FFI::CheckLib to use the Alien in fallback mode instead. This way you only need to install the Alien if the system doesn't provide it.</p>
<p>For fallback mode to work correctly you need to be using FFI::CheckLib 0.28 or better.</p> <h3>Inline::C</h3>
<pre> use Inline with =&gt; 'Alien::Foo';
 use Inline C =&gt; &lt;&lt;~'END';
   #include &lt;foo.h&gt;
 
   const char *my_foo_wrapper()
   {
     foo();
   }
   END
 
 sub exported_foo()
 {
   my_foo_wrapper();
 }
</pre> <h3>tool</h3>
<pre> use Alien::Foo;
 use Env qw( @PATH );
 
 unshift @PATH, Alien::Foo-&gt;bin_dir;
 system 'foo', '--bar', '--baz';
</pre>
<p>Some Aliens provide tools instead of or in addition to a library. You need to add them to the &quot;PATH&quot; environment variable though. (Unless the tool is already provided by the system, in which case it is already in the path and the &quot;bin_dir&quot; method will return an empty list).</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>ALIEN_INSTALL_TYPE</dt> 
<dd>Although the recommended way for a consumer to use an Alien::Base based Alien is to declare it as a static configure and build-time dependency, some consumers may prefer to fallback on using an Alien only when the consumer itself cannot detect the necessary package. In some cases the consumer may want the user to opt-in to using an Alien before requiring it. <p>To keep the interface consistent among Aliens, the consumer of the fallback opt-in Alien may fallback on the Alien if the environment variable &quot;ALIEN_INSTALL_TYPE&quot; is set to any value. The rationale is that by setting this environment variable the user is aware that Alien modules may be installed and have indicated consent. The actual implementation of this, by its nature would have to be in the consuming CPAN module.</p> <p>This behavior should be documented in the consumer's POD.</p> <p>See &quot;ENVIRONMENT&quot; in Alien::Build for more details on the usage of this environment variable.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>Alien::Build::Manual</dt> 
<dd>Other Alien::Build manuals.</dd>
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
