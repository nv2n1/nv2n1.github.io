---
title: "Alien::Base(3)"
name: "alien-base"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-base/"
description: "Alien::Base – Base classes for Alien:: modules"
---

<p>Alien::Base – Base classes for Alien:: modules</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> package Alien::MyLibrary;
 
 use strict;
 use warnings;
 
 use parent 'Alien::Base';
 
 1;</code></pre><p>(for details on the "Makefile.PL" or "Build.PL" and alienfile that should be bundled with your Alien::Base subclass, please see Alien::Build::Manual::AlienAuthor).</p><p>Then a "MyLibrary::XS" can use "Alien::MyLibrary" in its "Makefile.PL":</p><pre><code> use Alien::MyLibrary
 use ExtUtils::MakeMaker;
 use Alien::Base::Wrapper qw( Alien::MyLibrary !export );
 use Config;
 
 WriteMakefile(
   ...
   Alien::Base::Wrapper-&gt;mm_args,
   ...
 );</code></pre><p>Or if you prefer Module::Build, in its "Build.PL":</p><pre><code> use Alien::MyLibrary;
 use Module::Build 0.28; # need at least 0.28
 use Alien::Base::Wrapper qw( Alien::MyLibrary !export );
 
 my $builder = Module::Build-&gt;new(
   ...
   Alien::Base::Wrapper-&gt;mb_args,
   ...
 );
 
 $builder-&gt;create_build_script;</code></pre><p>Or if you are using ExtUtils::Depends:</p><pre><code> use ExtUtils::MakeMaker;
 use ExtUtils::Depends;
 my $eud = ExtUtils::Depends-&gt;new(qw( MyLibrary::XS Alien::MyLibrary ));
 WriteMakefile(
   ...
   $eud-&gt;get_makefile_vars
 );</code></pre><p>If you are using Alien::Base::ModuleBuild instead of the recommended Alien::Build and alienfile, then in your "MyLibrary::XS" module, you may need something like this in your main ".pm" file IF your library uses dynamic libraries:</p><pre><code> package MyLibrary::XS;
 
 use Alien::MyLibrary; # may only be needed if you are using Alien::Base::ModuleBuild
 
 ...</code></pre><p>Or you can use it from an FFI module:</p><pre><code> package MyLibrary::FFI;
 
 use Alien::MyLibrary;
 use FFI::Platypus;
 use FFI::CheckLib 0.28 qw( find_lib_or_die );
 
 my $ffi = FFI::Platypus-&gt;new;
 $ffi-&gt;lib(find_lib_or_die lib =&gt; 'mylib', alien =&gt; ['Alien::MyLibrary']);
 
 $ffi-&gt;attach( 'my_library_function' =&gt; [] =&gt; 'void' );</code></pre><p>You can even use it with Inline (C and C++ languages are supported):</p><pre><code> package MyLibrary::Inline;
 
 use Alien::MyLibrary;
 # Inline 0.56 or better is required
 use Inline 0.56 with =&gt; 'Alien::MyLibrary';
 ...</code></pre><h2>DESCRIPTION</h2>
<p><b>NOTE</b>: Alien::Base::ModuleBuild is no longer bundled with Alien::Base and has been spun off into a separate distribution. Alien::Base::ModuleBuild will be a prerequisite for Alien::Base until October 1, 2017. If you are using Alien::Base::ModuleBuild you need to make sure it is declared as a &quot;configure_requires&quot; in your &quot;Build.PL&quot;. You may want to also consider using Alien::Base and alienfile as a more modern alternative.</p>
<p>Alien::Base comprises base classes to help in the construction of &quot;Alien::&quot; modules. Modules in the Alien namespace are used to locate and install (if necessary) external libraries needed by other Perl modules.</p>
<p>This is the documentation for the Alien::Base module itself. If you are starting out you probably want to do so from one of these documents:</p>
<dl> 
<dt>Alien::Build::Manual::AlienUser</dt> 
<dd>For users of an &quot;Alien::libfoo&quot; that is implemented using Alien::Base. (The developer of &quot;Alien::libfoo&quot; <i>should</i> provide the documentation necessary, but if not, this is the place to start).</dd> 
<dt>Alien::Build::Manual::AlienAuthor</dt> 
<dd>If you are writing your own Alien based on Alien::Build and Alien::Base.</dd> 
<dt>Alien::Build::Manual::FAQ</dt> 
<dd>If you have a common question that has already been answered, like &quot;How do I use alienfile with some build system&quot;.</dd> 
<dt>Alien::Build::Manual::PluginAuthor</dt> 
<dd>This is for the brave souls who want to write plugins that will work with Alien::Build + alienfile.</dd>
</dl>
<p>Before using an Alien::Base based Alien directly, please consider the following advice:</p>
<p>If you are wanting to use an Alien::Base based Alien with an XS module using ExtUtils::MakeMaker or Module::Build, it is highly recommended that you use Alien::Base::Wrapper, rather than using the Alien directly, because it handles a number of sharp edges and avoids pitfalls common when trying to use an Alien directly with ExtUtils::MakeMaker.</p>
<p>In the same vein, if you are wanting to use an Alien::Base based Alien with an XS module using Dist::Zilla it is highly recommended that you use Dist::Zilla::Plugin::AlienBase::Wrapper for the same reasons.</p>
<p>As of version 0.28, FFI::CheckLib has a good interface for working with Alien::Base based Aliens in fallback mode, which is recommended.</p>
<p>You should typically only be using an Alien::Base based Alien directly, if you need to integrate it with some other system, or if it is a tool based Alien that you don't need to link.</p>
<p>The above synopsis and linked manual documents will lead you down the right path, but it is worth knowing before you read further in this document.</p> <h2>METHODS</h2>
<p>In the example snippets here, &quot;Alien::MyLibrary&quot; represents any subclass of Alien::Base.</p> <h3>dist_dir</h3>
<pre> my $dir = Alien::MyLibrary-&gt;dist_dir;
</pre>
<p>Returns the directory that contains the install root for the packaged software, if it was built from install (i.e., if &quot;install_type&quot; is &quot;share&quot;).</p> <h3>new</h3>
<pre> my $alien = Alien::MyLibrary-&gt;new;
</pre>
<p>Creates an instance of an Alien::Base object. This is typically unnecessary.</p> <h3>cflags</h3>
<pre> my $cflags = Alien::MyLibrary-&gt;cflags;
 
 use Text::ParseWords qw( shellwords );
 my @cflags = shellwords( Alien::MyLibrary-&gt;cflags );
</pre>
<p>Returns the C compiler flags necessary to compile an XS module using the alien software. If you need this in list form (for example if you are calling system with a list argument) you can pass this value into &quot;shellwords&quot; from the Perl core Text::ParseWords module.</p> <h3>cflags_static</h3>
<pre> my $cflags = Alien::MyLibrary-&gt;cflags_static;
</pre>
<p>Same as &quot;cflags&quot; above, but gets the static compiler flags, if they are different.</p> <h3>libs</h3>
<pre> my $libs = Alien::MyLibrary-&gt;libs;
 
 use Text::ParseWords qw( shellwords );
 my @cflags = shellwords( Alien::MyLibrary-&gt;libs );
</pre>
<p>Returns the library linker flags necessary to link an XS module against the alien software. If you need this in list form (for example if you are calling system with a list argument) you can pass this value into &quot;shellwords&quot; from the Perl core Text::ParseWords module.</p> <h3>libs_static</h3>
<pre> my $libs = Alien::MyLibrary-&gt;libs_static;
</pre>
<p>Same as &quot;libs&quot; above, but gets the static linker flags, if they are different.</p> <h3>version</h3>
<pre> my $version = Alien::MyLibrary-&gt;version;
</pre>
<p>Returns the version of the alienized library or tool that was determined at install time.</p> <h3>atleast_version</h3> <h3>exact_version</h3> <h3>max_version</h3>
<pre> my $ok = Alien::MyLibrary-&gt;atleast_version($wanted_version);
 my $ok = Alien::MyLibrary-&gt;exact_version($wanted_version);
 my $ok = Alien::MyLibrary-&gt;max_version($wanted_version);
</pre>
<p>Returns true if the version of the alienized library or tool is at least, exactly, or at most the version specified, respectively.</p> <h3>version_cmp</h3>
<pre>  $cmp = Alien::MyLibrary-&gt;version_cmp($x, $y)
</pre>
<p>Comparison method used by &quot;atleast_version&quot;, &quot;exact_version&quot; and &quot;max_version&quot;. May be useful to implement custom comparisons, or for subclasses to overload to get different version comparison semantics than the default rules, for packages that have some other rules than the <i>pkg-config</i> behaviour.</p>
<p>Should return a number less than, equal to, or greater than zero; similar in behaviour to the &quot;&lt;=&gt;&quot; and &quot;cmp&quot; operators.</p> <h3>install_type</h3>
<pre> my $install_type = Alien::MyLibrary-&gt;install_type;
 my $bool = Alien::MyLibrary-&gt;install_type($install_type);
</pre>
<p>Returns the install type that was used when &quot;Alien::MyLibrary&quot; was installed.</p>
<p>If a type is provided (the second form in the synopsis) returns true if the actual install type matches. For this use case it is recommended to use &quot;is_system_install&quot; or &quot;is_share_install&quot; instead as these are less prone to typographical errors.</p>
<p>Types include:</p>
<dl> 
<dt>system</dt> 
<dd>The library was provided by the operating system</dd> 
<dt>share</dt> 
<dd>The library was not available when &quot;Alien::MyLibrary&quot; was installed, so it was built from source code, either downloaded from the Internet or bundled with &quot;Alien::MyLibrary&quot;.</dd>
</dl> <h3>is_system_install</h3>
<pre> my $type = $build-&gt;is_system_install;
</pre>
<p>Returns true if the alien is a system install type.</p> <h3>is_share_install</h3>
<pre> my $type = $build-&gt;is_share_install;
</pre>
<p>Returns true if the alien is a share install type.</p> <h3>config</h3>
<pre> my $value = Alien::MyLibrary-&gt;config($key);
</pre>
<p>Returns the configuration data as determined during the install of &quot;Alien::MyLibrary&quot;. For the appropriate config keys, see &quot;CONFIG DATA&quot; in Alien::Base::ModuleBuild::API.</p>
<p>This is not typically used by Alien::Base and alienfile, but a compatible interface will be provided.</p> <h3>dynamic_libs</h3>
<pre> my @dlls = Alien::MyLibrary-&gt;dynamic_libs;
 my($dll) = Alien::MyLibrary-&gt;dynamic_libs;
</pre>
<p>Returns a list of the dynamic library or shared object files for the alien software.</p> <h3>bin_dir</h3>
<pre> my(@dir) = Alien::MyLibrary-&gt;bin_dir
</pre>
<p>Returns a list of directories with executables in them. For a &quot;system&quot; install this will be an empty list. For a &quot;share&quot; install this will be a directory under &quot;dist_dir&quot; named &quot;bin&quot; if it exists. You may wish to override the default behavior if you have executables or scripts that get installed into non-standard locations.</p>
<p>Example usage:</p>

<pre> use Env qw( @PATH );
 
 unshift @PATH, Alien::MyLibrary-&gt;bin_dir;
</pre> <h3>dynamic_dir</h3>
<pre> my(@dir) = Alien::MyLibrary-&gt;dynamic_dir
</pre>
<p>Returns the dynamic dir for a dynamic build (if the main build is static). For a &quot;share&quot; install this will be a directory under &quot;dist_dir&quot; named &quot;dynamic&quot; if it exists. System builds return an empty list.</p>
<p>Example usage:</p>

<pre> use Env qw( @PATH );
 
 unshift @PATH, Alien::MyLibrary-&gt;dynamic_dir;
</pre> <h3>alien_helper</h3>
<pre> my $helpers = Alien::MyLibrary-&gt;alien_helper;
</pre>
<p>Returns a hash reference of helpers provided by the Alien module. The keys are helper names and the values are code references. The code references will be executed at command time and the return value will be interpolated into the command before execution. The default implementation returns an empty hash reference, and you are expected to override the method to create your own helpers.</p>
<p>For use with commands specified in and alienfile or in your &quot;Build.Pl&quot; when used with Alien::Base::ModuleBuild.</p>
<p>Helpers allow users of your Alien module to use platform or environment determined logic to compute command names or arguments in your installer logic. Helpers allow you to do this without making your Alien module a requirement when a build from source code is not necessary.</p>
<p>As a concrete example, consider Alien::gmake, which provides the helper &quot;gmake&quot;:</p>

<pre> package Alien::gmake;
 
 ...
 
 sub alien_helper {
   my($class) = @_;
   return {
     gmake =&gt; sub {
       # return the executable name for GNU make,
       # usually either make or gmake depending on
       # the platform and environment
       $class-&gt;exe;
     }
   },
 }
</pre>
<p>Now consider Alien::nasm. &quot;nasm&quot; requires GNU Make to build from source code, but if the system &quot;nasm&quot; package is installed we don't need it. From the alienfile of &quot;Alien::nasm&quot;:</p>

<pre> use alienfile;
 
 plugin 'Probe::CommandLine' =&gt; (
   command =&gt; 'nasm',
   args    =&gt; ['-v'],
   match   =&gt; qr/NASM version/,
 );
 
 share {
   ...
   plugin 'Extract' =&gt; 'tar.gz';
   plugin 'Build::MSYS';
 
   build [
     'sh configure --prefix=%{alien.install.prefix}',
     '%{gmake}',
     '%{gmake} install',
   ];
 };
 
 ...
</pre> <h3>inline_auto_include</h3>
<pre> my(@headers) = Alien::MyLibrary-&gt;inline_auto_include;
</pre>
<p>List of header files to automatically include in inline C and C++ code when using Inline::C or Inline::CPP. This is provided as a public interface primarily so that it can be overridden at run time. This can also be specified in your &quot;Build.PL&quot; with Alien::Base::ModuleBuild using the &quot;alien_inline_auto_include&quot; property.</p> <h3>runtime_prop</h3>
<pre> my $hashref = Alien::MyLibrary-&gt;runtime_prop;
</pre>
<p>Returns a hash reference of the runtime properties computed by Alien::Build during its install process. If the Alien::Base based Alien was not built using Alien::Build, then this will return undef.</p> <h3>alt</h3>
<pre> my $new_alien = Alien::MyLibrary-&gt;alt($alt_name);
 my $new_alien = $old_alien-&gt;alt($alt_name);
</pre>
<p>Returns an Alien::Base instance with the alternate configuration.</p>
<p>Some packages come with multiple libraries, and multiple &quot;.pc&quot; files to use with them. This method can be used with &quot;pkg-config&quot; plugins to access different configurations. (It could also be used with non-pkg-config based packages too, though there are not as of this writing any build time plugins that take advantage of this feature).</p>
<p>From your alienfile</p>

<pre> use alienfile;
 
 plugin 'PkgConfig' =&gt; (
   pkg_name =&gt; [ 'libfoo', 'libbar', ],
 );
</pre>
<p>Then in your base class works like normal:</p>

<pre> package Alien::MyLibrary;
 
 use parent qw( Alien::Base );
 
 1;
</pre>
<p>Then you can use it:</p>

<pre> use Alien::MyLibrary;
 
 my $cflags = Alien::MyLibrary-&gt;alt('foo1')-&gt;cflags;
 my $libs   = Alien::MyLibrary-&gt;alt('foo1')-&gt;libs;
</pre> <h3>alt_names</h3>
<pre> my @alt_names = Alien::MyLibrary-&gt;alt_names
</pre>
<p>Returns the list of all available alternative configuration names.</p> <h3>alt_exists</h3>
<pre> my $bool = Alien::MyLibrary-&gt;alt_exists($alt_name)
</pre>
<p>Returns true if the given alternative configuration exists.</p> <h2>SUPPORT AND CONTRIBUTING</h2>
<p>First check the Alien::Build::Manual::FAQ for questions that have already been answered.</p>
<p>IRC: #native on irc.perl.org</p>
<p>(click for instant chatroom login) &lt;http://chat.mibbit.com/#native@irc.perl.org&gt;</p>
<p>If you find a bug, please report it on the projects issue tracker on GitHub:</p>
<dl> 
<dt>&lt;https://github.com/PerlAlien/Alien-Build/issues&gt;</dt> 

</dl>
<p>Development is discussed on the projects google groups. This is also a reasonable place to post a question if you don't want to open an issue in GitHub.</p>
<dl> 
<dt>&lt;https://groups.google.com/forum/#!forum/perl5-alien&gt;</dt> 

</dl>
<p>If you have implemented a new feature or fixed a bug, please open a pull request.</p>
<dl> 
<dt>&lt;https://github.com/PerlAlien/Alien-Build/pulls&gt;</dt> 

</dl> <h2>SEE ALSO</h2>
<ul> <li>Alien::Build</li> <li>alienfile</li> <li>Alien</li> <li>Alien::Build::Manual::FAQ</li>
</ul> <h2>THANKS</h2>
<p>&quot;Alien::Base&quot; was originally written by Joel Berger, and that code is still Copyright (C) 2012-2017 Joel Berger. It has the same license as the rest of the Alien::Build.</p>
<p>Special thanks for the early development of &quot;Alien::Base&quot; go to:</p>
<dl> 
<dt>Christian Walde (Mithaldu)</dt> 
<dd>For productive conversations about component interoperability.</dd> 
<dt>kmx</dt> 
<dd>For writing Alien::Tidyp from which I drew many of my initial ideas.</dd> 
<dt>David Mertens (run4flat)</dt> 
<dd>For productive conversations about implementation.</dd> 
<dt>Mark Nunberg (mordy, mnunberg)</dt> 
<dd>For graciously teaching me about rpath and dynamic loading,</dd>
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
