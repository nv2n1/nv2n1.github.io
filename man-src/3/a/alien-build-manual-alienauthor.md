---
title: "Alien::Build::Manual::AlienAuthor(3)"
name: "alien-build-manual-alienauthor"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-manual-alienauthor/"
description: "Alien::Build::Manual::AlienAuthor – Alien author documentation"
---

<p>Alien::Build::Manual::AlienAuthor – Alien author documentation</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> perldoc Alien::Build::Manual::AlienAuthor</code></pre><h2>DESCRIPTION</h2>
<p><b>Note</b>: Please read the entire document before you get started in writing your own alienfile. The section on dynamic vs. static libraries will likely save you a lot of grief if you read it now!</p>
<p>This document is intended to teach Alien authors how to build their own Alien distribution using Alien::Build and Alien::Base. Such an Alien distribution consists of three essential parts:</p>
<dl> 
<dt>An alienfile</dt> 
<dd>This is a recipe for how to 1) detect an already installed version of the library or tool you are alienizing 2) download and build the library or tool that you are alienizing and 3) gather the configuration settings necessary for the use of that library or tool.</dd> 
<dt>An installer &quot;Makefile.PL&quot; or &quot;Build.PL&quot; or a &quot;dist.ini&quot; if you are using Dist::Zilla</dt> 
<dd>This is a thin layer between your alienfile recipe, and the Perl installer (either ExtUtils::MakeMaker or Module::Build.</dd> 
<dt>A Perl class (.pm file) that inherits from Alien::Base</dt> 
<dd>For most Aliens this does not need to be customized at all, since Alien::Base usually does what you need.</dd>
</dl>
<p>For example if you were alienizing a library called libfoo, you might have these files:</p>

<pre> Alien-Libfoo-1.00/Makefile.PL
 Alien-Libfoo-1.00/alienfile
 Alien-Libfoo-1.00/lib/Alien/Libfoo.pm
</pre>
<p>This document will focus mainly on instructing you how to construct an alienfile, but we will also briefly cover making a simple &quot;Makefile.PL&quot; or &quot;dist.ini&quot; to go along with it. We will also touch on when you might want to extend your subclass to add non-standard functionality.</p> <h3>Using commands</h3>
<p>Most software libraries and tools will come with instructions for how to install them in the form of commands that you are intended to type into a shell manually. The easiest way to automate those instructions is to just put the commands in your alienfile. For example, lets suppose that libfoo is built using autoconf and provides a &quot;pkg-config&quot; &quot;.pc&quot; file.</p>
<p>We will also later discuss plugins. For common build systems like autoconf or CMake, it is usually better to use the appropriate plugin because they will handle corner cases better than a simple set of commands. We're going to take a look at commands first because it's easier to understand the different phases with commands.</p>
<p>(Aside, autoconf is a series of tools and macros used to configure (usually) a C or C++ library or tool by generating any number of Makefiles. It is the C equivalent to ExtUtils::MakeMaker, if you will. Basically, if your library or tool instructions start with './configure' it is most likely an autoconf based library or tool).</p>
<p>(Aside2, &quot;pkg-config&quot; is a standard-ish way to provide the compiler and linker flags needed for compiling and linking against the library. If your tool installs a &quot;.pc&quot; file, usually in &quot;$PREFIX/lib/pkgconfig&quot; then, your tool uses &quot;pkg-config&quot;).</p>
<p>Here is the alienfile that you might have:</p>

<pre> use alienfile;
 
 probe [ 'pkg-config --exists libfoo' ];
 
 share {
 
   start_url 'http://www.libfoo.org/src/libfoo-1.00.tar.gz';
 
   download [ 'wget %{.meta.start_url}' ];
 
   extract [ 'tar zxf %{.install.download}' ];
 
   build [
     [ './configure --prefix=%{.install.prefix} --disable-shared' ],
     [ '%{make}' ],
     [ '%{make} install' ],
   ];
 
 };
 
 gather [
   [ 'pkg-config --modversion libfoo', \'%{.runtime.version}' ],
   [ 'pkg-config --cflags     libfoo', \'%{.runtime.cflags}'  ],
   [ 'pkg-config --libs       libfoo', \'%{.runtime.libs}'    ],
 ];
</pre>
<p>There is a lot going on here, so lets decode it a little bit. An alienfile is just some Perl with some alien specific sugar. The first line</p>

<pre> use alienfile;
</pre>
<p>imports the sugar into the alienfile. It also is a flag for the reader to see that this is an alienfile and not some other kind of Perl script.</p>
<p>The second line is the probe directive:</p>

<pre> probe [ 'pkg-config --exists libfoo' ];
</pre>
<p>is used to see if the library is already installed on the target system. If &quot;pkg-config&quot; is in the path, and if libfoo is installed, this should exit with a success (0) and tell Alien::Build to use the system library. If either &quot;pkg-config&quot; in the PATH, or if libfoo is not installed, then it will exist with non-success (!= 0) and tells Alien::Build to download and build from source.</p>
<p>You can provide as many probe directives as you want. This is useful if there are different ways to probe for the system. Alien::Build will stop on the first successfully found system library found. Say our library libfoo comes with a &quot;.pc&quot; file for use with &quot;pkg-config&quot; and also provides a &quot;foo-config&quot; program to find the same values. You could then specify this in your alienfile</p>

<pre> probe [ 'pkg-config --exists libfoo' ];
 probe [ 'foo-config --version' ];
</pre>
<p>Other directives can be specified multiple times if there are different methods that can be tried for the various steps.</p>
<p>Sometimes it is easier to probe for a library from Perl rather than with a command. For that you can use a code reference. For example, another way to call &quot;pkg-config&quot; would be from Perl:</p>

<pre> probe sub {
   my($build) = @_;  # $build is the Alien::Build instance.
   system 'pkg-config --exists libfoo';
   $? == 0 ? 'system' : 'share';
 };
</pre>
<p>The Perl code should return 'system' if the library is installed, and 'share' if not. (Other directives should return a true value on success, and a false value on failure). You can also throw an exception with &quot;die&quot; to indicate a failure.</p>
<p>The next part of the alienfile is the &quot;share&quot; block, which is used to group the directives which are used to download and install the library or tool in the event that it is not already installed.</p>

<pre> share {
   start_url 'http://www.libfoo.org/src/libfoo-1.00.tar.gz';
   download [ 'wget %{.meta.start_url}' ];
   extract [ 'tar zxf %{.install.download}' ];
   build [
     [ './configure --prefix=%{.install.prefix} --disable-shared' ],
     [ '%{make}' ],
     [ '%{make} install' ],
   ];
 };
</pre>
<p>The start_url specifies where to find the package that you are alienizing. It should be either a tarball (or zip file, or what have you) or an HTML index. The download directive as you might imagine specifies how to download the library or tool. The extract directive specifies how to extract the archive once it is downloaded. In the extract step, you can use the variable &quot;%{.install.download}&quot; as a placeholder for the archive that was downloaded in the download step. This is also accessible if you use a code reference from the Alien::Build instance:</p>

<pre> share {
   ...
   requires 'Archive::Extract';
   extract sub {
     my($build) = @_;
     my $tarball = $build-&gt;install_prop-&gt;{download};
     my $ae = Archive::Extract-&gt;new( archive =&gt; $tarball );
     $ae-&gt;extract;
     1;
   }
   ...
 };
</pre>
<p>The build directive specifies how to build the library or tool once it has been downloaded and extracted. Note the special variable &quot;%{.install.prefix}&quot; is the location where the library should be installed. &quot;%{make}&quot; is a helper which will be replaced by the appropriate &quot;make&quot;, which may be called something different on some platforms (on Windows for example, it frequently may be called &quot;nmake&quot; or &quot;dmake&quot;).</p>
<p>The final part of the alienfile has a gather directive which specifies how to get the details on how to compile and link against the library. For this, once again we use the &quot;pkg-config&quot; command:</p>

<pre> gather [
   [ 'pkg-config --modversion libfoo', \'%{.runtime.version}' ],
   [ 'pkg-config --cflags     libfoo', \'%{.runtime.cflags}'  ],
   [ 'pkg-config --libs       libfoo', \'%{.runtime.libs}'    ],
 ];
</pre>
<p>The scalar reference as the final item in the command list tells Alien::Build that the output from the command should be stored in the given variable. The runtime variables are the ones that will be available to &quot;Alien::Libfoo&quot; once it is installed. (Install properties, which are the ones that we have seen up till now are thrown away once the Alien distribution is installed.</p>
<p>You can also provide a &quot;sys&quot; block for directives that should be used when a system install is detected. Normally you only need to do this if the gather step is different between share and system installs. For example, the above is equivalent to:</p>

<pre> build {
   ...
   gather [
     [ 'pkg-config --modversion libfoo', \'%{.runtime.version}' ],
     [ 'pkg-config --cflags     libfoo', \'%{.runtime.cflags}'  ],
     [ 'pkg-config --libs       libfoo', \'%{.runtime.libs}'    ],
   ];
 };
 
 sys {
   gather [
     [ 'pkg-config --modversion libfoo', \'%{.runtime.version}' ],
     [ 'pkg-config --cflags     libfoo', \'%{.runtime.cflags}'  ],
     [ 'pkg-config --libs       libfoo', \'%{.runtime.libs}'    ],
   ];
 };
</pre>
<p>(Aside3, the reason it is called &quot;sys&quot; and not &quot;system&quot; is so that it does not conflict with the built in &quot;system&quot; function)!</p> <h3>Using plugins</h3>
<p>The first example is a good way of showing the full manual path that you can choose, but there is a lot of repetition, if you are doing many Aliens that use autoconf and &quot;pkg-config&quot; (which are quite common. alienfile allows you to use plugins. See Alien::Build::Plugin for a list of some of the plugin categories.</p>
<p>For now, I will just show you how to write the alienfile for libfoo above using Alien::Build::Plugin::Build::Autoconf, Alien::Build::Plugin::PkgConfig::Negotiate, Alien::Build::Plugin::Download::Negotiate, and Alien::Build::Plugin::Extract::Negotiate</p>

<pre> use alienfile;
 
 plugin 'PkgConfig' =&gt; (
   pkg_name =&gt; 'libfoo',
 );
 
 share {
   start_url 'http://www.libfoo.org/src';
   plugin 'Download' =&gt; (
     filter =&gt; qr/^libfoo-[0-9\.]+\.tar\.gz$/,
     version =&gt; qr/^libfoo-([0-9\.]+)\.tar\.gz$/,
   );
   plugin 'Extract' =&gt; 'tar.gz';
   plugin 'Build::Autoconf';
   build [
     '%{configure} --disable-shared',
     '%{make}',
     '%{make} install',
   ];
 };
</pre>
<p>The first plugin that we use is the &quot;pkg-config&quot; negotiation plugin. A negotiation plugin is one which doesn't do the actual work but selects the best one from a set of plugins depending on your platform and environment. (In the case of Alien::Build::Plugin::PkgConfig::Negotiate, it may choose to use command line tools, a pure Perl implementation (PkgConfig), or libpkgconf, depending on what is available). When using negotiation plugins you may omit the &quot;::Negotiate&quot; suffix. So as you can see using the plugin here is an advantage because it is more reliable than just specifying a command which may not be installed!</p>
<p>Next we use the download negotiation plugin. This is also better than the version above, because again, &quot;wget&quot; my not be installed on the target system. Also you can specify a URL which will be scanned for links, and use the most recent version.</p>
<p>We use the Extract negotiation plugin to use either command line tools, or Perl libraries to extract from the archive once it is downloaded.</p>
<p>Finally we use the Autoconf plugin (Alien::Build::Plugin::Build::Autoconf). This is a lot more sophisticated and reliable than in the previous example, for a number of reasons. This version will even work on Windows assuming the library or tool you are alienizing supports that platform!</p>
<p>Strictly speaking the build directive is not necessary, because the autoconf plugin provides a default which is reasonable. The only reason that you would want to include it is if you need to provide additional flags to the configure step.</p>

<pre> share {
   ...
   build [
     '%{configure} --enable-bar --enable-baz --disable-shared',
     '%{make}',
     '%{make} install',
   ];
 };
</pre> <h3>Multiple .pc files</h3>
<p>Some packages come with multiple libraries paired with multiple &quot;.pc&quot; files. In this case you want to provide the Alien::Build::Plugin::PkgConfig::Negotiate with an array reference of package names.</p>

<pre> plugin 'PkgConfig' =&gt; (
   pkg_name =&gt; [ 'foo', 'bar', 'baz' ],
 );
</pre>
<p>All packages must be found in order for the &quot;system&quot; install to succeed. Once installed the first &quot;pkg_name&quot; will be used by default (in this example &quot;foo&quot;), and you can retrieve any other &quot;pkg_name&quot; using the Alien::Base alt method.</p> <h3>A note about dynamic vs. static libraries</h3>
<p>If you are using your Alien to build an XS module, it is important that you use static libraries if possible. If you have a package that refuses to build a static library, then you can use Alien::Role::Dino.</p>
<p>Actually let me back up a minute. For a &quot;share&quot; install it is best to use static libraries to build your XS extension. This is because if your Alien is ever upgraded to a new version it can break your existing XS modules. For a &quot;system&quot; install shared libraries are usually best because you can often get security patches without having to re-build anything in perl land.</p>
<p>If you looked closely at the &quot;Using commands&quot; and &quot;Using plugins&quot; sections above, you may notice that we went out of our way where possible to tell Autotools to build only static libraries using the &quot;--disable-shared&quot; command. The Autoconf plugin also does this by default.</p>
<p>Sometimes though you will have a package that builds both, or maybe you <i>want</i> both static and dynamic libraries to work with XS and FFI. For that case, there is the Alien::Build::Plugin::Gather::IsolateDynamic plugin.</p>

<pre> use alienfile;
 ...
 plugin 'Gather::IsolateDynamic';
</pre>
<p>What it does, is that it moves the dynamic libraries (usually .so on Unix and .DLL on Windows) to a place where they can be found by FFI, and where they won't be used by the compiler for building XS. It usually doesn't do any harm to include this plugin, so if you are just starting out you might want to add it anyway. Arguably it should have been the default behavior from the beginning.</p>
<p>If you have already published an Alien that does not isolate its dynamic libraries, then you might get some fails from old upgraded aliens because the share directory isn't cleaned up by default (this is perhaps a design bug in the way that share directories work, but it is a long standing characteristic). One work around for this is to use the &quot;clean_install&quot; property on Alien::Build::MM, which will clean out the share directory on upgrade, and possibly save you a lot of grief.</p> <h3>Verifying and debugging your alienfile</h3>
<p>You could feed your alienfile directly into Alien::Build, or Alien::Build::MM, but it is sometimes useful to test your alienfile using the &quot;af&quot; command (it does not come with Alien::Build, you need to install App::af). By default &quot;af&quot; will use the &quot;alienfile&quot; in the current directory (just as &quot;make&quot; uses the &quot;Makefile&quot; in the current directory; just like &quot;make&quot; you can use the &quot;-f&quot; option to specify a different alienfile).</p>
<p>You can test your alienfile in dry run mode:</p>

<pre> % af install --dry-run
 Alien::Build::Plugin::Core::Legacy&gt; adding legacy hash to config
 Alien::Build::Plugin::Core::Gather&gt; mkdir -p /tmp/I2YXRyxb0r/_alien
 ---
 cflags: ''
 cflags_static: ''
 install_type: system
 legacy:
   finished_installing: 1
   install_type: system
   name: libfoo
   original_prefix: /tmp/7RtAusykNN
   version: 1.2.3
 libs: '-lfoo '
 libs_static: '-lfoo '
 prefix: /tmp/7RtAusykNN
 version: 1.2.3
</pre>
<p>You can use the &quot;--type&quot; option to force a share install (download and build from source):</p>

<pre> % af install --type=share --dry-run
 Alien::Build::Plugin::Core::Download&gt; decoding html
 Alien::Build::Plugin::Core::Download&gt; candidate *https://www.libfoo.org/download/libfoo-1.2.4.tar.gz
 Alien::Build::Plugin::Core::Download&gt; candidate  https://www.libfoo.org/download/libfoo-1.2.3.tar.gz
 Alien::Build::Plugin::Core::Download&gt; candidate  https://www.libfoo.org/download/libfoo-1.2.2.tar.gz
 Alien::Build::Plugin::Core::Download&gt; candidate  https://www.libfoo.org/download/libfoo-1.2.1.tar.gz
 Alien::Build::Plugin::Core::Download&gt; candidate  https://www.libfoo.org/download/libfoo-1.2.0.tar.gz
 Alien::Build::Plugin::Core::Download&gt; candidate  https://www.libfoo.org/download/libfoo-1.1.9.tar.gz
 Alien::Build::Plugin::Core::Download&gt; candidate  https://www.libfoo.org/download/libfoo-1.1.8.tar.gz
 Alien::Build::Plugin::Core::Download&gt; candidate  https://www.libfoo.org/download/libfoo-1.1.7.tar.gz
 Alien::Build::Plugin::Core::Download&gt; candidate  ...
 Alien::Build::Plugin::Core::Download&gt; setting version based on archive to 1.2.4
 Alien::Build::Plugin::Core::Download&gt; downloaded libfoo-1.2.4.tar.gz
 Alien::Build::CommandSequence&gt; + ./configure --prefix=/tmp/P22WEXj80r --with-pic --disable-shared
 ... snip ...
 Alien::Build::Plugin::Core::Gather&gt; mkdir -p /tmp/WsoLAQ889w/_alien
 ---
 cflags: ''
 cflags_static: ''
 install_type: share
 legacy:
   finished_installing: 1
   install_type: share
   original_prefix: /tmp/P22WEXj80r
   version: 1.2.4
 libs: '-L/tmp/P22WEXj80r/lib -lfoo '
 libs_static: '-L/tmp/P22WEXj80r/lib -lfoo '
 prefix: /tmp/P22WEXj80r
 version: 1.2.4
</pre>
<p>You can also use the &quot;--before&quot; and &quot;--after&quot; options to take a peek at what the build environment looks like at different stages as well, which can sometimes be useful:</p>

<pre> % af install --dry-run --type=share --before build bash
 Alien::Build::Plugin::Core::Download&gt; decoding html
 Alien::Build::Plugin::Core::Download&gt; candidate *https://www.libfoo.org/download/libfoo-1.2.4.tar.gz
 Alien::Build::Plugin::Core::Download&gt; candidate  https://www.libfoo.org/download/libfoo-1.2.3.tar.gz
 Alien::Build::Plugin::Core::Download&gt; candidate  https://www.libfoo.org/download/libfoo-1.2.2.tar.gz
 Alien::Build::Plugin::Core::Download&gt; candidate  https://www.libfoo.org/download/libfoo-1.2.1.tar.gz
 Alien::Build::Plugin::Core::Download&gt; candidate  https://www.libfoo.org/download/libfoo-1.2.0.tar.gz
 Alien::Build::Plugin::Core::Download&gt; candidate  https://www.libfoo.org/download/libfoo-1.1.9.tar.gz
 Alien::Build::Plugin::Core::Download&gt; candidate  https://www.libfoo.org/download/libfoo-1.1.8.tar.gz
 Alien::Build::Plugin::Core::Download&gt; candidate  https://www.libfoo.org/download/libfoo-1.1.7.tar.gz
 Alien::Build::Plugin::Core::Download&gt; candidate  ...
 Alien::Build::Plugin::Core::Download&gt; setting version based on archive to 1.2.4
 Alien::Build::Plugin::Core::Download&gt; downloaded libfoo-1.2.4.tar.gz
 App::af::install&gt;  [ before build ] + bash
 /tmp/fbVPu4LRTs/build_5AVn/libfoo-1.2.4$ ls
 CHANGES Makefile autoconf.ac lib
 /tmp/fbVPu4LRTs/build_5AVn/libfoo-1.2.4$
</pre>
<p>There are a lot of other useful things that you can do with the &quot;af&quot; command. See af for details.</p> <h3>Integrating with MakeMaker</h3>
<p>Once you have a working alienfile you can write your &quot;Makefile.PL&quot;.</p>

<pre> use ExtUtils::MakeMaker;
 use Alien::Build::MM;
 
 my $abmm = Alien::Build::MM-&gt;new;
 
 WriteMakefile($abmm-&gt;mm_args(
   ABSTRACT           =&gt; 'Discover or download and install libfoo',
   DISTNAME           =&gt; 'Alien-Libfoo',
   NAME               =&gt; 'Alien::Libfoo',
   VERSION_FROM       =&gt; 'lib/Alien/Libfoo.pm',
   CONFIGURE_REQUIRES =&gt; {
     'Alien::Build::MM' =&gt; 0,
   },
   BUILD_REQUIRES =&gt; {
     'Alien::Build::MM' =&gt; 0,
   },
   PREREQ_PM =&gt; {
     'Alien::Base' =&gt; 0,
   },
   # If you are going to write the recommended
   # tests you will will want these:
   TEST_REQUIRES =&gt; {
     'Test::Alien' =&gt; 0,
     'Test2::V0'   =&gt; 0,
   },
 ));
 
 sub MY::postamble {
   $abmm-&gt;mm_postamble;
 }
</pre>
<p>The &quot;lib/Alien/Libfoo.pm&quot; that goes along with it is very simple:</p>

<pre> package Alien::Libfoo;
 
 use strict;
 use warnings;
 use parent qw( Alien::Base );
 
 1;
</pre>
<p>You are done and can install it normally:</p>

<pre> % perl Makefile.PL
 % make
 % make test
 % make install
</pre> <h3>Integrating with Module::Build</h3>
<p>Please don't! Okay if you have to there is Alien::Build::MB.</p> <h3>Non standard configuration</h3>
<p>Alien::Base support most of the things that your Alien will need, like compiler flags (cflags), linker flags (libs) and binary directory (bin_dir). Your library or tool may have other configuration items which are not supported by default. You can store the values in the alienfile into the runtime properties:</p>

<pre> gather [
   # standard:
   [ 'foo-config --version libfoo', \'%{.runtime.version}' ],
   [ 'foo-config --cflags  libfoo', \'%{.runtime.cflags}'  ],
   [ 'foo-config --libs    libfoo', \'%{.runtime.libs}'    ],
   # non-standard
   [ 'foo-config --bar-baz libfoo', \'%{.runtime.bar_baz}' ],
 ];
</pre>
<p>then you can expose them in your Alien::Base subclass:</p>

<pre> package Alien::Libfoo;
 
 use strict;
 use warnings;
 use parent qw( Alien::Base );
 
 sub bar_baz {
   my($self) = @_;
   $self-&gt;runtime_prop-&gt;{bar_baz},
 };
 
 1;
</pre> <h3>Testing</h3>
<p>(optional, but highly recommended)</p>
<p>You should write a test using Test::Alien to make sure that your alien will work with any XS modules that are going to use it:</p>

<pre> use Test2::V0;
 use Test::Alien;
 use Alien::Libfoo;
 
 alien_ok 'Alien::Libfoo';
 
 xs_ok do { local $/; &lt;DATA&gt; }, with_subtest {
   is Foo::something(), 1, 'Foo::something() returns 1';
 };
 
 done_testing;
 
 __DATA__
 #include &quot;EXTERN.h&quot;
 #include &quot;perl.h&quot;
 #include &quot;XSUB.h&quot;
 #include &lt;foo.h&gt;
 
 MODULE = Foo PACKAGE = Foo
 
 int something()
</pre>
<p>You can also use Test::Alien to test tools instead of libraries:</p>

<pre> use Test2::V0;
 use Test::Alien;
 use Alien::Libfoo;
 
 alien_ok 'Alien::Libfoo';
 run_ok(['foo', '--version'])
   -&gt;exit_is(0);
 
 done_testing;
</pre>
<p>You can also write tests specifically for FFI::Platypus, if your alien is going to be used to write FFI bindings. (the test below is the FFI equivalent to the XS example above).</p>

<pre> use Test2::V0;
 use Test::Alien;
 use Alien::Libfoo;
 
 alien_ok 'Alien::Libfoo';
 ffi_ok { symbols =&gt; [ 'something' ] }, with_subtest {
   # $ffi is an instance of FFI::Platypus with the lib
   # set appropriately.
   my($ffi) = @_;
   my $something = $ffi-&gt;function( something =&gt; [] =&gt; 'int' );
   is $something-&gt;call(), 1, 'Foo::something() returns 1';
 };
</pre>
<p>If you do use &quot;ffi_ok&quot; you want to make sure that your alien reliably produces dynamic libraries. If it isn't consistent (if for example some platforms tend not to provide or build dynamic libraries), you can check that &quot;dynamic_libs&quot; doesn't return an empty list.</p>

<pre> ...
 alien_ok 'Alien::Libfoo';
 SKIP: {
   skip &quot;This test requires a dynamic library&quot;
     unless Alien::Libfoo-&gt;dynamic_libs;
   ffi_ok { symbols [ 'something' ] }, with_subtest {
     ...
   };
 }
</pre>
<p>More details on testing Alien modules can be found in the Test::Alien documentation.</p>
<p>You can also run the tests that come with the package that you are alienizing, by using a &quot;test&quot; block in your alienfile. Keep in mind that some packages use testing tools or have other prerequisites that will not be available on your users machines when they attempt to install your alien. So you do not want to blindly add a test block without checking what the prereqs are. For Autoconf style packages you typically test a package using the &quot;make check&quot; command:</p>

<pre> use alienfile;
 
 plugin 'PkgConfig' =&gt; 'libfoo';
 
 share {
   ... # standard build steps.
   test [ '%{make} check' ];
 };
</pre> <h3>Dist::Zilla</h3>
<p>(optional, mildly recommended)</p>
<p>You can also use the Alien::Build Dist::Zilla plugin Dist::Zilla::Plugin::AlienBuild:</p>

<pre> name    = Alien-Libfoo
 author  = E. Xavier Ample &lt;example@cpan.org&gt;
 license = Perl_5
 copyright_holder = E. Xavier Ample &lt;example@cpan.org&gt;
 copyright_year   = 2017
 version = 0.01
 
 [@Basic]
 [AlienBuild]
</pre>
<p>The plugin takes care of a lot of details like making sure that the correct minimum versions of Alien::Build and Alien::Base are used. See the plugin documentation for additional details.</p> <h3>Using your Alien</h3>
<p>Once you have installed you can use your Alien. See Alien::Build::Manual::AlienUser for guidance on that.</p> <h2>SEE ALSO</h2>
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
