---
title: "Alien::Build::Manual::FAQ(3)"
name: "alien-build-manual-faq"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-manual-faq/"
description: "Alien::Build::Manual::FAQ – Frequently Asked Questions about Alien::Build"
---

<p>Alien::Build::Manual::FAQ – Frequently Asked Questions about Alien::Build</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> perldoc Alien::Build::Manual::FAQ</code></pre><h2>DESCRIPTION</h2>
<p>This document serves to answer the most frequently asked questions made by developers creating Alien modules using Alien::Build.</p> <h2>QUESTIONS</h2> <h3>What is Alien, Alien::Base and Alien::Build?</h3>
<p>Alien in a Perl namespace for defining dependencies in CPAN for libraries and tools which are not &quot;native&quot; to CPAN. For a manifesto style description of the Why, and How see Alien. Alien::Base is a base class for the Alien runtime. Alien::Build is a tool for probing the operating system for existing libraries and tools, and downloading, building and installing packages. alienfile is a recipe format for describing how to probe, download, build and install a package.</p> <h3>How do I build a package that uses <i>build system</i></h3>
<p><i>autoconf</i></p>
<p>Use the autoconf plugin (Alien::Build::Plugin::Build::Autoconf). If your package provides a pkg-config &quot;.pc&quot; file, then you can also use the PkgConfig plugin (Alien::Build::Plugin::PkgConfig::Negotiate).</p>

<pre> use alienfile
 plugin PkgConfig =&gt; 'libfoo';
 share {
   start_url =&gt; 'http://example.org/dist';
   plugin Download =&gt; (
     version =&gt; qr/libfoo-([0-9\.])\.tar\.gz$/,
   );
   plugin Extract =&gt; 'tar.gz';
   plugin 'Build::Autoconf';
 };
</pre>
<p>If you need to provide custom flags to configure, you can do that too:</p>

<pre> share {
   plugin 'Build::Autoconf';
   build [
     '%{configure} --disable-shared --enable-foo',
     '%{make}',
     '%{make} install',
   ];
 };
</pre>
<p>If your package requires GNU Make, use &quot;%{gmake}&quot; instead of &quot;%{make}&quot;.</p>
<p><i>autoconf without configure script</i></p>
<p>A number of Open Source projects are using autotools, but do not provide the &quot;configure&quot; script. When alienizing these types of packages you have a few choices:</p>
<dl> 
<dt>build configure using autotools</dt> 
<dd>The Alien Alien::Autotools is designed to provide autotools for building such packages from source. The advantage is that this is how the upstream developers intend on having their package built. The downside is that it is also adds more prereqs to your Alien. The silver lining is that if you require this Alien in the &quot;share&quot; block (as you should), then these prereqs will only be pulled in during a share install when they are needed. <p>Please see the Alien::Autotools documentation for specifics on how it can be used in your alienfile.</p> </dd> 
<dt>patch the package locally before build</dt> 
<dd>You can use the &quot;patch&quot; in alienfile directive to patch the alienized package locally before building. This can sometimes be challenging because Autotools uses timestamps in order to decide what needs to be rebuilt, and patching can sometimes confuse it into thinking more needs to be rebuilt than what actually does.</dd> 
<dt>build configure and tarball</dt> 
<dd>You can also build the configure script during development of your alien, generate the tarball and provide it somewhere like GitHub and use that as the source instead of the original source. This should usually be a last resort if the other two methods prove too difficult.</dd>
</dl>
<p><i>autoconf-like</i></p>
<p>If you see an error like this:</p>

<pre> Unknown option &quot;--with-pic&quot;.
</pre>
<p>It is because the autoconf plugin uses the &quot;--with-pic&quot; option by default, since it makes sense most of the time, and autoconf usually ignores options that it does not recognize. Some autoconf style build systems fail when they see an option that they do not recognize. You can turn this behavior off for these packages:</p>

<pre> plugin 'Build::Autoconf' =&gt; (
   with_pic =&gt; 0,
 );
</pre>
<p>Another thing about the autoconf plugin is that it uses &quot;DESTDIR&quot; to do a double staged install. If you see an error like &quot;nothing was installed into destdir&quot;, that means that your package does not support &quot;DESTDIR&quot;. You should instead use the MSYS plugin and use a command sequence to do the build like this:</p>

<pre> share {
   plugin 'Build::MSYS';
   build [
     # explicitly running configure with &quot;sh&quot; will make sure that
     # it works on windows as well as UNIX.
     'sh configure --prefix=%{.install.prefix} --disable-shared',
     '%{make}',
     '%{make} install',
   ];
 };
</pre>
<p><i>CMake</i></p>
<p>There is an alien Alien::cmake3 that provides &quot;cmake&quot; 3.x or better (It is preferred to the older Alien::CMake). Though it is recommended that you use the &quot;cmake&quot; (Alien::Build::Plugin::Build::CMake) plugin instead of using Alien::cmake3.</p>

<pre> use alienfile;
 
 share {
   plugin 'Build::CMake';
   build [
     # this is the default build step, if you do not specify one.
     [ '%{cmake}',
         @{ meta-&gt;prop-&gt;{plugin_build_cmake}-&gt;{args} },
         # ... put extra cmake args here ...
         '.'
     ],
     '%{make}',
     '%{make} install',
   ];
 };
</pre>
<p><i>vanilla Makefiles</i></p>
<p>Alien::Build provides a helper (&quot;%{make}&quot;) for the &quot;make&quot; that is used by Perl and ExtUtils::MakeMaker (EUMM). Unfortunately the &quot;make&quot; supported by Perl and EUMM on Windows (&quot;nmake&quot; and &quot;dmake&quot;) are not widely supported by most open source projects. (Thankfully recent perls and EUMM support GNU Make on windows now).</p>
<p>You can use the &quot;make&quot; plugin (Alien::Build::Plugin::Build::Make) to tell the Alien::Build system which make the project that you are alienizing requires.</p>

<pre> plugin 'Build::Make' =&gt; 'umake';
 # umake makes %{make} either GNU Make or BSD Make on Unix and GNU Make on Windows.
 build {
   build [
     # You can use the Perl config compiler and cflags using the %{perl.config...} helper
     [ '%{make}', 'CC=%{perl.config.cc}', 'CFLAGS=%{perl.config.cccdlflags} %{perl.config.optimize}' ],
     [ '%{make}', 'install', 'PREFIX=%{.install.prefix}' ],
   ],
 };
</pre>
<p>Some open source projects require GNU Make, and you can specify that, and Alien::gmake will be pulled in on platforms that do not already have it.</p>

<pre> plugin 'Build::Make' =&gt; 'gmake';
 ...
</pre> <h3>How do I probe for a package that uses pkg-config?</h3>
<p>Use the &quot;pkg-config&quot; plugin (Alien::Build::Plugin::PkgConfig::Negotiate):</p>

<pre> use alienfile;
 plugin 'PkgConfig' =&gt; (
   pkg_name =&gt; 'libfoo',
 );
</pre>
<p>It will probe for a system version of the library. It will also add the appropriate &quot;version&quot; &quot;cflags&quot; and &quot;libs&quot; properties on either a &quot;system&quot; or &quot;share&quot; install.</p> <h3>How do I specify a minimum or exact version requirement for packages that use pkg-config?</h3>
<p>The various pkg-config plugins all support atleast_version, exact_version and maximum_version fields, which have the same meaning as the &quot;pkg-config&quot; command line interface:</p>

<pre> use alienfile;
 
 plugin 'PkgConfig', pkg_name =&gt; 'foo', atleast_version =&gt; '1.2.3';
</pre>
<p>or</p>

<pre> use alienfile;
 
 plugin 'PkgConfig', pkg_name =&gt; foo, exact_version =&gt; '1.2.3';
</pre> <h3>How do I probe for a package that uses multiple .pc files?</h3>
<p>Each of the &quot;PkgConfig&quot; plugins will take an array reference instead of a string:</p>

<pre> use alienfile;
 
 plugin 'PkgConfig' =&gt; ( pkg_name =&gt; [ 'foo', 'bar', 'baz' ] );
</pre>
<p>The first &quot;pkg_name&quot; given will be used by default once your alien is installed. To get the configuration for &quot;foo&quot; and &quot;bar&quot; you can use the Alien::Base alt method:</p>

<pre> use Alien::libfoo;
 
 $cflags = Alien::libfoo-&gt;cflags;               # compiler flags for 'foo'
 $cflags = Alien::libfoo-&gt;alt('bar')-&gt;cflags ;  # compiler flags for 'bar'
 $cflags = Alien::libfoo-&gt;alt('baz')-&gt;cflags ;  # compiler flags for 'baz'
</pre> <h3>How to create an Alien module for packages that do not support pkg-config?</h3>
<p><i>Packages that provide a configuration script</i></p>
<p>Many packages provide a command that you can use to get the appropriate version, compiler and linker flags. For those packages you can just use the commands in your alienfile. Something like this:</p>

<pre> use alienfile;
 
 probe [ 'foo-config --version' ];
 
 share {
   ...
 
   build [
     '%{make} PREFIX=%{.runtime.prefix}',
     '%{make} install PREFIX=%{.runtime.prefix}',
   ];
 };
 
 gather [
   [ 'foo-config', '--version', \'%{.runtime.version}' ],
   [ 'foo-config', '--cflags',  \'%{.runtime.cflags}'  ],
   [ 'foo-config', '--libs',    \'%{.runtime.libs}'    ],
 ];
</pre>
<p><i>Packages that require a compile test</i></p>
<p>Some packages just expect you do know that &quot;-lfoo&quot; will work. For those you can use the &quot;cbuilder&quot; plugin (Alien::Build::Plugin::Probe::CBuilder).</p>

<pre> use alienfile;
 plugin 'Probe::CBuilder' =&gt; (
   cflags =&gt; '-I/opt/libfoo/include',
   libs   =&gt; '-L/opt/libfoo/lib -lfoo',
 );
 
 share {
   ...
   gather sub {
     my($build) = @_;
     my $prefix = $build-&gt;runtime_prop-&gt;{prefix};
     $build-&gt;runtime_prop-&gt;{cflags} = &quot;-I$prefix/include &quot;;
     $build-&gt;runtime_prop-&gt;{libs}   = &quot;-L$prefix/lib -lfoo &quot;;
   };
 }
</pre>
<p>This plugin will build a small program with these flags and test that it works. (There are also options to provide a program that can make simple tests to ensure the library works). If the probe works, it will set the compiler and linker flags. (There are also options for extracting the version from the test program). If you do a share install you will need to set the compiler and linker flags yourself in the gather step, if you aren't using a build plugin that will do that for you.</p> <h3>Can/Should I write a tool oriented Alien module?</h3>
<p>Certainly. The original intent was to provide libraries, but tools are also quite doable using the Alien::Build toolset. A good example of how to do this is Alien::nasm. You will want to use the 'Probe::CommandLine':</p>

<pre> use alienfile;
 
 plugin 'Probe::CommandLine' =&gt; (
   command =&gt; 'gzip',
 );
</pre> <h3>How do I test my package once it is built (before it is installed)?</h3>
<p>Use Test::Alien. It has extensive documentation, and integrates nicely with Alien::Base.</p> <h3>How do I patch packages that need alterations?</h3>
<p>If you have a diff file you can use patch:</p>

<pre> use alienfile;
 
 probe sub { 'share' }; # replace with appropriate probe
 
 share {
   ...
   patch [ '%{patch} -p1 &lt; %{.install.patch}/mypatch.diff' ];
   build [ ... ] ;
 }
 
 ...
</pre>
<p>You can also patch using Perl if that is easier:</p>

<pre> use alienfile;
 
 probe sub { 'share' };
 
 share {
   ...
   patch sub {
     my($build) = @_;
     # make changes to source prior to build
   };
   build [ ... ];
 };
</pre> <h3>The flags that a plugin produces are wrong!</h3>
<p>Sometimes, the compiler or linker flags that the PkgConfig plugin comes up with are not quite right. (Frequently this is actually because a package maintainer is providing a broken &quot;.pc&quot; file). (Other plugins may also have problems). You could replace the plugin's &quot;gather&quot; step but a better way is to provide a subroutine callback to be called after the gather stage is complete. You can do this with the alienfile &quot;after&quot; directive:</p>

<pre> use alienfile;
 
 plugin 'PkgConfig' =&gt; 'libfoo';
 
 share {
   ...
   after 'gather' =&gt; sub {
     my($build) = @_;
     $build-&gt;runtime_prop-&gt;{libs}        .= &quot; -lbar&quot;;        # libfoo also requires libbar
     $build-&gt;runtime_prop-&gt;{libs_static} .= &quot; -lbar -lbaz&quot;;  # libfoo also requires libbaz under static linkage
   };
 };
</pre>
<p>Sometimes you only need to do this on certain platforms. You can adjust the logic based on $^O appropriately.</p>

<pre> use alienfile;
 
 plugin 'PkgConfig' =&gt; 'libfoo';
 
 share {
   ...
   after 'gather' =&gt; sub {
     my($build) = @_;
     if($^O eq 'MSWin32') {
       $build-&gt;runtime_prop-&gt;{libs} .= &quot; -lpsapi&quot;;
     }
   };
 };
</pre> <h3>&quot;cannot open shared object file&quot; trying to load XS</h3>
<p>The error looks something like this:</p>

<pre> t/acme_alien_dontpanic2.t ....... 1/?
 # Failed test 'xs'
 # at t/acme_alien_dontpanic2.t line 13.
 #   XSLoader failed
 #     Can't load '/home/cip/.cpanm/work/1581635869.456/Acme-Alien-DontPanic2-2.0401/_alien/tmp/test-alien-lyiQNX/auto/Test/Alien/XS/Mod0/Mod0.so' for module Test::Alien::XS::Mod0: libdontpanic.so.0: cannot open shared object file: No such file or directory at /opt/perl/5.30.1/lib/5.30.1/x86_64-linux/DynaLoader.pm line 193.
 #  at /home/cip/perl5/lib/perl5/Test/Alien.pm line 414.
 # Compilation failed in require at /home/cip/perl5/lib/perl5/Test/Alien.pm line 414.
 # BEGIN failed--compilation aborted at /home/cip/perl5/lib/perl5/Test/Alien.pm line 414.
 t/acme_alien_dontpanic2.t ....... Dubious, test returned 1 (wstat 256, 0x100)
 Failed 1/6 subtests
 t/acme_alien_dontpanic2__ffi.t .. ok
</pre>
<p>This error happened at test time for the Alien, but depending on your environment and Alien it might happen later and the actual diagnostic wording might vary.</p>
<p>This is usually because your XS or Alien tries to use dynamic libraries instead of static ones. Please consult the section about dynamic vs. static libraries in Alien::Build::Manual::AlienAuthor. The TL;DR is that Alien::Build::Plugin::Gather::IsolateDynamic might help. If you are the Alien author and the package you are alienizing doesn't have a static option you can use Alien::Role::Dino, but please note the extended set of caveats!</p> <h3>599 Internal Exception errors downloading packages from the internet</h3>
<pre> Alien::Build::Plugin::Fetch::HTTPTiny&gt; 599 Internal Exception fetching http://dist.libuv.org/dist/v1.15.0
 Alien::Build::Plugin::Fetch::HTTPTiny&gt; exception: IO::Socket::SSL 1.42 must be installed for https support
 Alien::Build::Plugin::Fetch::HTTPTiny&gt; exception: Net::SSLeay 1.49 must be installed for https support
 Alien::Build::Plugin::Fetch::HTTPTiny&gt; An attempt at a SSL URL https was made, but your HTTP::Tiny does not appear to be able to use https.
 Alien::Build::Plugin::Fetch::HTTPTiny&gt; Please see: https://metacpan.org/pod/Alien::Build::Manual::FAQ#599-Internal-Exception-errors-downloading-packages-from-the-internet
 error fetching http://dist.libuv.org/dist/v1.15.0: 599 Internal Exception at /Users/ollisg/.perlbrew/libs/perl-5.26.0@test1/lib/perl5/Alien/Build/Plugin/Fetch/HTTPTiny.pm line 68.
</pre>
<p>(Older versions of Alien::Build produced a less verbose more confusing version of this diagnostic).</p>
<p>TL;DR, instead of this:</p>

<pre> share {
   start_url =&gt; 'http://example.org/dist';
   ...
 };
</pre>
<p>do this:</p>

<pre> share {
   start_url =&gt; 'https://example.org/dist';
 };
</pre>
<p>If the website is going to redirect to a secure URL anyway.</p>
<p>The &quot;599 Internal Exception&quot; indicates an &quot;internal&quot; exception from HTTP::Tiny and is not a real HTTP status code or error. This could mean a number of different problems, but most frequently indicates that a SSL request was made without the required modules (Net::SSLeay and IO::Socket::SSL). Normally the Alien::Build::Plugin::Download::Negotiate and Alien::Build::Plugin::Fetch::HTTPTiny will make sure that the appropriate modules are added to your prerequisites for you if you specify a &quot;https&quot; URL. Some websites allow an initial request from &quot;http&quot; but then redirect to &quot;https&quot;. If you can it is better to specify &quot;https&quot;, if you cannot, then you can instead use the &quot;ssl&quot; property on either of those two plugins.</p> <h3>Does not detect system package even though it is installed</h3>
<p>This could just be because the alien requires a more recent package that what is provided by your operating system.</p>
<p>It could also be because you do not have the development package installed. Many Linux vendors in particular separate packages into runtime and development pages. On RPM based systems these development packages usually have &quot;-devel&quot; suffix (example runtime: &quot;libffi&quot; and development: &quot;libffi-devel&quot;). On Debian based systems these development packages usually have a &quot;-dev&quot; suffix (example runtime: &quot;libffi&quot; and development: &quot;libffi-dev&quot;).</p> <h3>Network fetch is turned off</h3>
<p>If you get an error like this:</p>

<pre> Alien::Build&gt; install type share requested or detected, but network fetch is turned off
 Alien::Build&gt; see see https://metacpan.org/pod/Alien::Build::Manual::FAQ#Network-fetch-is-turned-off
</pre>
<p>This is because your environment is setup not to install aliens that require the network. You can turn network fetch back on by setting &quot;ALIEN_INSTALL_NETWORK&quot; to true, or by unsetting it. This environment variable is designed for environments that don't ever want to install aliens that require downloading source packages over the internet.</p> <h3>I would really prefer you not download stuff off the internet</h3>
<p>The idea of Alien is to download missing packages and build them automatically to make installing easier. Some people may not like this, or may even have security requirements that they not download random package over the internet (caveat, downloading random stuff off of CPAN may not be any safer, so make sure you audit all of the open source software that you use appropriately). Another reason you may not want to download from the internet is if you are packaging up an alien for an operating system vendor, which will always want to use the system version of a library. In that situation you don't want Alien::Build to go off and download something from the internet because the probe failed for some reason.</p>
<p>This is easy to take care of, simply set &quot;ALIEN_INSTALL_TYPE&quot; to &quot;system&quot; and a build from source code will never be attempted. On systems that do not provide system versions of the library or tool you will get an error, allowing you to install the library, and retry the alien install. You can also set the environment variable on just some aliens.</p>

<pre> % export ALIEN_INSTALL_TYPE=system  # for everyone
 
 % env ALIEN_INSTALL_TYPE=system cpanm -v Alien::libfoo
</pre> <h3>For testing I would like to test both system and share installs!</h3>
<p>You can use the &quot;ALIEN_INSTALL_TYPE&quot; environment variable. It will force either a &quot;share&quot; or &quot;system&quot; install depending on how it is set. For Travis-CI you can do something like this:</p>

<pre> env:
   matrix:
     - ALIEN_INSTALL_TYPE=share
     - ALIEN_INSTALL_TYPE=system
</pre> <h3>How do I use Alien::Build from Dist::Zilla?</h3>
<p>For creating Alien::Base and Alien::Build based dist from Dist::Zilla you can use the dzil plugin Dist::Zilla::Plugin::AlienBuild.</p> <h3>Cannot find either a share directory or a ConfigData module</h3>
<p>If you see an error like this:</p>

<pre> Cannot find either a share directory or a ConfigData module for Alien::libfoo.
 (Alien::libfoo loaded from lib/Alien/libfoo.pm)
 Please see https://metacpan.org/pod/distribution/Alien-Build/lib/Alien/Build/Manual/FAQ.pod#Cannot-find-either-a-share-directory-or-a-ConfigData-module
 Can't locate Alien/libfoo/ConfigData.pm in @INC (you may need to install the Alien::libfoo::ConfigData module) (@INC contains: ...)
</pre>
<p>it means you are trying to use an Alien that hasn't been properly installed. An Alien::Base based Alien needs to have either the share directory build during the install process or for older legacy Alien::Base::ModuleBuild based Aliens, a ConfigData module generated by Module::Build.</p>
<p>This usually happens if you try to use an Alien module from the lib directory as part of the Alien's distribution. You need to build the alien and use &quot;blib/lib&quot; instead of &quot;lib&quot; or install the alien and use the installed path.</p>
<p>It is also possible that your Alien installer is not set up correctly. Make sure your &quot;Makefile.PL&quot; is using Alien::Build::MM correctly.</p> <h3>I have a question not listed here!</h3>
<p>There are a number of forums available to people working on Alien, Alien::Base and Alien::Build modules:</p>
<dl> 
<dt>&quot;#native&quot; on irc.perl.org</dt> 
<dd>This is intended for native interfaces in general so is a good place for questions about Alien generally or Alien::Base and Alien::Build specifically.</dd> 
<dt>mailing list</dt> 
<dd>The &quot;perl5-alien&quot; google group is intended for Alien issues generally, including Alien::Base and Alien::Build. <p>&lt;https://groups.google.com/forum/#!forum/perl5-alien&gt;</p> </dd> 
<dt>Open a support ticket</dt> 
<dd>If you have an issue with Alien::Build itself, then please open a support ticket on the project's GitHub issue tracker. <p>&lt;https://github.com/PerlAlien/Alien-Build/issues&gt;</p> </dd>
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
