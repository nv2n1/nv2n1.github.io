---
title: "ExtUtils::MakeMaker::FAQ(3)"
name: "extutils-makemaker-faq"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-makemaker-faq/"
description: "ExtUtils::MakeMaker::FAQ – Frequently Asked Questions About MakeMaker"
---

<p>ExtUtils::MakeMaker::FAQ – Frequently Asked Questions About MakeMaker</p> <h2>DESCRIPTION</h2>
<p>FAQs, tricks and tips for ExtUtils::MakeMaker.</p> <h3>Module Installation</h3>
<dl> 
<dt>How do I install a module into my home directory?</dt> 
<dd>If you're not the Perl administrator you probably don't have permission to install a module to its default location. Ways of handling this with a <b>lot</b> less manual effort on your part are perlbrew and local::lib. <p>Otherwise, you can install it for your own use into your home directory like so:</p>  <pre>    # Non-unix folks, replace ~ with /path/to/your/home/dir
    perl Makefile.PL INSTALL_BASE=~
    </pre> <p>This will put modules into <i>~/lib/perl5</i>, man pages into <i>~/man</i> and programs into <i>~/bin</i>.</p> <p>To ensure your Perl programs can see these newly installed modules, set your &quot;PERL5LIB&quot; environment variable to <i>~/lib/perl5</i> or tell each of your programs to look in that directory with the following:</p>  <pre>    use lib &quot;$ENV{HOME}/lib/perl5&quot;;
    </pre> <p>or if $ENV{HOME} isn't set and you don't want to set it for some reason, do it the long way.</p>  <pre>    use lib &quot;/path/to/your/home/dir/lib/perl5&quot;;
    </pre> </dd> 
<dt>How do I get MakeMaker and Module::Build to install to the same place?</dt> 
<dd>Module::Build, as of 0.28, supports two ways to install to the same location as MakeMaker. <p>We highly recommend the install_base method, its the simplest and most closely approximates the expected behavior of an installation prefix.</p> <p>1) Use INSTALL_BASE / &quot;--install_base&quot;</p> <p>MakeMaker (as of 6.31) and Module::Build (as of 0.28) both can install to the same locations using the &quot;install_base&quot; concept. See &quot;INSTALL_BASE&quot; in ExtUtils::MakeMaker for details. To get MM and MB to install to the same location simply set INSTALL_BASE in MM and &quot;--install_base&quot; in MB to the same location.</p>  <pre>    perl Makefile.PL INSTALL_BASE=/whatever
    perl Build.PL    --install_base /whatever
    </pre> <p>This works most like other language's behavior when you specify a prefix. We recommend this method.</p> <p>2) Use PREFIX / &quot;--prefix&quot;</p> <p>Module::Build 0.28 added support for &quot;--prefix&quot; which works like MakeMaker's PREFIX.</p>  <pre>    perl Makefile.PL PREFIX=/whatever
    perl Build.PL    --prefix /whatever
    </pre> <p>We highly discourage this method. It should only be used if you know what you're doing and specifically need the PREFIX behavior. The PREFIX algorithm is complicated and focused on matching the system installation.</p> </dd> 
<dt>How do I keep from installing man pages?</dt> 
<dd>Recent versions of MakeMaker will only install man pages on Unix-like operating systems by default. To generate manpages on non-Unix operating systems, make the &quot;manifypods&quot; target. <p>For an individual module:</p>  <pre>        perl Makefile.PL INSTALLMAN1DIR=none INSTALLMAN3DIR=none
    </pre> <p>If you want to suppress man page installation for all modules you have to reconfigure Perl and tell it 'none' when it asks where to install man pages.</p> </dd> 
<dt>How do I use a module without installing it?</dt> 
<dd>Two ways. One is to build the module normally...  <pre>        perl Makefile.PL
        make
        make test
    </pre> <p>...and then use blib to point Perl at the built but uninstalled module:</p>  <pre>        perl -Mblib script.pl
        perl -Mblib -e '...'
    </pre> <p>The other is to install the module in a temporary location.</p>  <pre>        perl Makefile.PL INSTALL_BASE=~/tmp
        make
        make test
        make install
    </pre> <p>And then set PERL5LIB to <i>~/tmp/lib/perl5</i>. This works well when you have multiple modules to work with. It also ensures that the module goes through its full installation process which may modify it. Again, local::lib may assist you here.</p> </dd> 
<dt>How can I organize tests into subdirectories and have them run?</dt> 
<dd>Let's take the following test directory structure:  <pre>    t/foo/sometest.t
    t/bar/othertest.t
    t/bar/baz/anothertest.t
    </pre> <p>Now, inside of the WriteMakefile() function in your <i>Makefile.PL</i>, specify where your tests are located with the &quot;test&quot; directive:</p>  <pre>    test =&gt; {TESTS =&gt; 't/*.t t/*/*.t t/*/*/*.t'}
    </pre> <p>The first entry in the string will run all tests in the top-level <i>t/</i> directory. The second will run all test files located in any subdirectory under <i>t/</i>. The third, runs all test files within any subdirectory within any other subdirectory located under <i>t/</i>.</p> <p>Note that you do not have to use wildcards. You can specify explicitly which subdirectories to run tests in:</p>  <pre>    test =&gt; {TESTS =&gt; 't/*.t t/foo/*.t t/bar/baz/*.t'}
    </pre> </dd> 
<dt>PREFIX vs INSTALL_BASE from Module::Build::Cookbook</dt> 
<dd>The behavior of PREFIX is complicated and depends closely on how your Perl is configured. The resulting installation locations will vary from machine to machine and even different installations of Perl on the same machine. Because of this, its difficult to document where prefix will place your modules. <p>In contrast, INSTALL_BASE has predictable, easy to explain installation locations. Now that Module::Build and MakeMaker both have INSTALL_BASE there is little reason to use PREFIX other than to preserve your existing installation locations. If you are starting a fresh Perl installation we encourage you to use INSTALL_BASE. If you have an existing installation installed via PREFIX, consider moving it to an installation structure matching INSTALL_BASE and using that instead.</p> </dd> 
<dt>Generating *.pm files with substitutions eg of $VERSION</dt> 
<dd>If you want to configure your module files for local conditions, or to automatically insert a version number, you can use EUMM's &quot;PL_FILES&quot; capability, where it will automatically run each <i>*.PL</i> it finds to generate its basename. For instance:  <pre>    # Makefile.PL:
    require 'common.pl';
    my $version = get_version();
    my @pms = qw(Foo.pm);
    WriteMakefile(
      NAME =&gt; 'Foo',
      VERSION =&gt; $version,
      PM =&gt; { map { ($_ =&gt; &quot;\$(INST_LIB)/$_&quot;) } @pms },
      clean =&gt; { FILES =&gt; join ' ', @pms },
    );
    # common.pl:
    sub get_version { '0.04' }
    sub process { my $v = get_version(); s/__VERSION__/$v/g; }
    1;
    # Foo.pm.PL:
    require 'common.pl';
    $_ = join '', &lt;DATA&gt;;
    process();
    my $file = shift;
    open my $fh, '&gt;', $file or die &quot;$file: $!&quot;;
    print $fh $_;
    __DATA__
    package Foo;
    our $VERSION = '__VERSION__';
    1;
    </pre> <p>You may notice that &quot;PL_FILES&quot; is not specified above, since the default of mapping each .PL file to its basename works well.</p> <p>If the generated module were architecture-specific, you could replace &quot;$(INST_LIB)&quot; above with &quot;$(INST_ARCHLIB)&quot;, although if you locate modules under <i>lib</i>, that would involve ensuring any &quot;lib/&quot; in front of the module location were removed.</p> </dd>
</dl> <h3>Common errors and problems</h3>
<dl> 
<dt>&quot;No rule to make target `/usr/lib/perl5/CORE/config.h', needed by `Makefile'&quot;</dt> 
<dd>Just what it says, you're missing that file. MakeMaker uses it to determine if perl has been rebuilt since the Makefile was made. It's a bit of a bug that it halts installation. <p>Some operating systems don't ship the CORE directory with their base perl install. To solve the problem, you likely need to install a perl development package such as perl-devel (CentOS, Fedora and other Redhat systems) or perl (Ubuntu and other Debian systems).</p> </dd>
</dl> <h3>Philosophy and History</h3>
<dl> 
<dt>Why not just use &lt;insert other build config tool here&gt;?</dt> 
<dd>Why did MakeMaker reinvent the build configuration wheel? Why not just use autoconf or automake or ppm or Ant or ... <p>There are many reasons, but the major one is cross-platform compatibility.</p> <p>Perl is one of the most ported pieces of software ever. It works on operating systems I've never even heard of (see perlport for details). It needs a build tool that can work on all those platforms and with any wacky C compilers and linkers they might have.</p> <p>No such build tool exists. Even make itself has wildly different dialects. So we have to build our own.</p> </dd> 
<dt>What is Module::Build and how does it relate to MakeMaker?</dt> 
<dd>Module::Build is a project by Ken Williams to supplant MakeMaker. Its primary advantages are:</dd>
</dl> <ul> <li>pure perl. no make, no shell commands</li> <li>easier to customize</li> <li>cleaner internals</li> <li>less cruft</li>
</ul> <p>Module::Build was long the official heir apparent to MakeMaker. The rate of both its development and adoption has slowed in recent years, though, and it is unclear what the future holds for it. That said, Module::Build set the stage for <i>something</i> to become the heir to MakeMaker. MakeMaker's maintainers have long said that it is a dead end and should be kept functioning, while being cautious about extending with new features.</p> <h3>Module Writing</h3>
<dl> 
<dt>How do I keep my $VERSION up to date without resetting it manually?</dt> 
<dd>Often you want to manually set the $VERSION in the main module distribution because this is the version that everybody sees on CPAN and maybe you want to customize it a bit. But for all the other modules in your dist, $VERSION is really just bookkeeping and all that's important is it goes up every time the module is changed. Doing this by hand is a pain and you often forget. <p>Probably the easiest way to do this is using <i>perl-reversion</i> in Perl::Version:</p>  <pre>  perl-reversion -bump
    </pre> <p>If your version control system supports revision numbers (git doesn't easily), the simplest way to do it automatically is to use its revision number (you are using version control, right?).</p> <p>In CVS, RCS and SVN you use $Revision$ (see the documentation of your version control system for details). Every time the file is checked in the $Revision$ will be updated, updating your $VERSION.</p> <p>SVN uses a simple integer for $Revision$ so you can adapt it for your $VERSION like so:</p>  <pre>    ($VERSION) = q$Revision$ =~ /(\d+)/;
    </pre> <p>In CVS and RCS version 1.9 is followed by 1.10. Since CPAN compares version numbers numerically we use a <b>sprintf()</b> to convert 1.9 to 1.009 and 1.10 to 1.010 which compare properly.</p>  <pre>    $VERSION = sprintf &quot;%d.%03d&quot;, q$Revision$ =~ /(\d+)\.(\d+)/g;
    </pre> <p>If branches are involved (ie. $Revision: 1.5.3.4$) it's a little more complicated.</p>  <pre>    # must be all on one line or MakeMaker will get confused.
    $VERSION = do { my @r = (q$Revision$ =~ /\d+/g); sprintf &quot;%d.&quot;.&quot;%03d&quot; x $#r, @r };
    </pre> <p>In SVN, $Revision$ should be the same for every file in the project so they would all have the same $VERSION. CVS and RCS have a different $Revision$ per file so each file will have a different $VERSION. Distributed version control systems, such as SVK, may have a different $Revision$ based on who checks out the file, leading to a different $VERSION on each machine! Finally, some distributed version control systems, such as darcs, have no concept of revision number at all.</p> </dd> 
<dt>What's this <i>META.yml</i> thing and how did it get in my <i>MANIFEST</i>?!</dt> 
<dd><i>META.yml</i> is a module meta-data file pioneered by Module::Build and automatically generated as part of the 'distdir' target (and thus 'dist'). See &quot;Module Meta-Data&quot; in ExtUtils::MakeMaker. <p>To shut off its generation, pass the &quot;NO_META&quot; flag to WriteMakefile().</p> </dd> 
<dt>How do I delete everything not in my <i>MANIFEST</i>?</dt> 
<dd>Some folks are surprised that &quot;make distclean&quot; does not delete everything not listed in their MANIFEST (thus making a clean distribution) but only tells them what they need to delete. This is done because it is considered too dangerous. While developing your module you might write a new file, not add it to the MANIFEST, then run a &quot;distclean&quot; and be sad because your new work was deleted. <p>If you really want to do this, you can use ExtUtils::Manifest::manifind() to read the MANIFEST and File::Find to delete the files. But you have to be careful. Here's a script to do that. Use at your own risk. Have fun blowing holes in your foot.</p>  <pre>    #!/usr/bin/perl -w
    use strict;
    use File::Spec;
    use File::Find;
    use ExtUtils::Manifest qw(maniread);
    my %manifest = map  {( $_ =&gt; 1 )}
                   grep { File::Spec-&gt;canonpath($_) }
                        keys %{ maniread() };
    if( !keys %manifest ) {
        print &quot;No files found in MANIFEST.  Stopping.\n&quot;;
        exit;
    }
    find({
          wanted   =&gt; sub {
              my $path = File::Spec-&gt;canonpath($_);
              return unless -f $path;
              return if exists $manifest{ $path };
              print &quot;unlink $path\n&quot;;
              unlink $path;
          },
          no_chdir =&gt; 1
         },
         &quot;.&quot;
    );
    </pre> </dd> 
<dt>Which tar should I use on Windows?</dt> 
<dd>We recommend ptar from Archive::Tar not older than 1.66 with '-C' option.</dd> 
<dt>Which zip should I use on Windows for '[ndg]make zipdist'?</dt> 
<dd>We recommend InfoZIP: &lt;http://www.info-zip.org/Zip.html&gt;</dd>
</dl> <h3>XS</h3>
<dl> 
<dt>How do I prevent &quot;object version X.XX does not match bootstrap parameter Y.YY&quot; errors?</dt> 
<dd>XS code is very sensitive to the module version number and will complain if the version number in your Perl module doesn't match. If you change your module's version # without rerunning Makefile.PL the old version number will remain in the Makefile, causing the XS code to be built with the wrong number. <p>To avoid this, you can force the Makefile to be rebuilt whenever you change the module containing the version number by adding this to your <b>WriteMakefile()</b> arguments.</p>  <pre>    depend =&gt; { '$(FIRST_MAKEFILE)' =&gt; '$(VERSION_FROM)' }
    </pre> </dd> 
<dt>How do I make two or more XS files coexist in the same directory?</dt> 
<dd>Sometimes you need to have two and more XS files in the same package. There are three ways: &quot;XSMULTI&quot;, separate directories, and bootstrapping one XS from another.</dd>
</dl> <dl> 
<dt>XSMULTI</dt> 
<dd>Structure your modules so they are all located under <i>lib</i>, such that &quot;Foo::Bar&quot; is in <i>lib/Foo/Bar.pm</i> and <i>lib/Foo/Bar.xs</i>, etc. Have your top-level &quot;WriteMakefile&quot; set the variable &quot;XSMULTI&quot; to a true value. <p>Er, that's it.</p> </dd> 
<dt>Separate directories</dt> 
<dd>Put each XS files into separate directories, each with their own <i>Makefile.PL</i>. Make sure each of those <i>Makefile.PL</i>s has the correct &quot;CFLAGS&quot;, &quot;INC&quot;, &quot;LIBS&quot; etc. You will need to make sure the top-level <i>Makefile.PL</i> refers to each of these using &quot;DIR&quot;.</dd> 
<dt>Bootstrapping</dt> 
<dd>Let's assume that we have a package &quot;Cool::Foo&quot;, which includes &quot;Cool::Foo&quot; and &quot;Cool::Bar&quot; modules each having a separate XS file. First we use the following <i>Makefile.PL</i>:  <pre>  use ExtUtils::MakeMaker;
  WriteMakefile(
      NAME              =&gt; 'Cool::Foo',
      VERSION_FROM      =&gt; 'Foo.pm',
      OBJECT              =&gt; q/$(O_FILES)/,
      # ... other attrs ...
  );
    </pre> <p>Notice the &quot;OBJECT&quot; attribute. MakeMaker generates the following variables in <i>Makefile</i>:</p>  <pre>  # Handy lists of source code files:
  XS_FILES= Bar.xs \
        Foo.xs
  C_FILES = Bar.c \
        Foo.c
  O_FILES = Bar.o \
        Foo.o
    </pre> <p>Therefore we can use the &quot;O_FILES&quot; variable to tell MakeMaker to use these objects into the shared library.</p> <p>That's pretty much it. Now write <i>Foo.pm</i> and <i>Foo.xs</i>, <i>Bar.pm</i> and <i>Bar.xs</i>, where <i>Foo.pm</i> bootstraps the shared library and <i>Bar.pm</i> simply loading <i>Foo.pm</i>.</p> <p>The only issue left is to how to bootstrap <i>Bar.xs</i>. This is done from <i>Foo.xs</i>:</p>  <pre>  MODULE = Cool::Foo PACKAGE = Cool::Foo
  BOOT:
  # boot the second XS file
  boot_Cool__Bar(aTHX_ cv);
    </pre> <p>If you have more than two files, this is the place where you should boot extra XS files from.</p> <p>The following four files sum up all the details discussed so far.</p>  <pre>  Foo.pm:
  -------
  package Cool::Foo;
  require DynaLoader;
  our @ISA = qw(DynaLoader);
  our $VERSION = '0.01';
  bootstrap Cool::Foo $VERSION;
  1;
  Bar.pm:
  -------
  package Cool::Bar;
  use Cool::Foo; # bootstraps Bar.xs
  1;
  Foo.xs:
  -------
  #include &quot;EXTERN.h&quot;
  #include &quot;perl.h&quot;
  #include &quot;XSUB.h&quot;
  MODULE = Cool::Foo  PACKAGE = Cool::Foo
  BOOT:
  # boot the second XS file
  boot_Cool__Bar(aTHX_ cv);
  MODULE = Cool::Foo  PACKAGE = Cool::Foo  PREFIX = cool_foo_
  void
  cool_foo_perl_rules()
      CODE:
      fprintf(stderr, &quot;Cool::Foo says: Perl Rules\n&quot;);
  Bar.xs:
  -------
  #include &quot;EXTERN.h&quot;
  #include &quot;perl.h&quot;
  #include &quot;XSUB.h&quot;
  MODULE = Cool::Bar  PACKAGE = Cool::Bar PREFIX = cool_bar_
  void
  cool_bar_perl_rules()
      CODE:
      fprintf(stderr, &quot;Cool::Bar says: Perl Rules\n&quot;);
    </pre> <p>And of course a very basic test:</p>  <pre>  t/cool.t:
  --------
  use Test::More tests =&gt; 1;
  use Cool::Foo;
  use Cool::Bar;
  Cool::Foo::perl_rules();
  Cool::Bar::perl_rules();
  ok 1;
    </pre> <p>This tip has been brought to you by Nick Ing-Simmons and Stas Bekman.</p> <p>An alternative way to achieve this can be seen in Gtk2::CodeGen and Glib::CodeGen.</p> </dd>
</dl>  <h2>DESIGN</h2> <h3>MakeMaker object hierarchy (simplified)</h3>
<p>What most people need to know (superclasses on top.)</p>

<pre>        ExtUtils::MM_Any
                |
        ExtUtils::MM_Unix
                |
        ExtUtils::MM_{Current OS}
                |
        ExtUtils::MakeMaker
                |
               MY
</pre>
<p>The object actually used is of the class MY which allows you to override bits of MakeMaker inside your Makefile.PL by declaring <b>MY::foo()</b> methods.</p> <h3>MakeMaker object hierarchy (real)</h3>
<p>Here's how it really works:</p>

<pre>                                    ExtUtils::MM_Any
                                            |
                                    ExtUtils::MM_Unix
                                            |
    ExtUtils::Liblist::Kid          ExtUtils::MM_{Current OS} (if necessary)
          |                                          |
    ExtUtils::Liblist     ExtUtils::MakeMaker        |
                    |     |                          |   
                    |     |   |-----------------------
                   ExtUtils::MM
                   |          |
        ExtUtils::MY         MM (created by ExtUtils::MM)
        |                                   |
        MY (created by ExtUtils::MY)        |
                    .                       |
                 (mixin)                    |
                    .                       |
               PACK### (created each call to ExtUtils::MakeMaker-&gt;new)
</pre>
<p>NOTE: Yes, this is a mess. See &lt;http://archive.develooper.com/makemaker@perl.org/msg00134.html&gt; for some history.</p>
<p>NOTE: When ExtUtils::MM is loaded it chooses a superclass for MM from amongst the ExtUtils::MM_* modules based on the current operating system.</p>
<p>NOTE: ExtUtils::MM_{Current OS} represents one of the ExtUtils::MM_* modules except ExtUtils::MM_Any chosen based on your operating system.</p>
<p>NOTE: The main object used by MakeMaker is a PACK### object, *not* ExtUtils::MakeMaker. It is, effectively, a subclass of MY, ExtUtils::MakeMaker, ExtUtils::Liblist and ExtUtils::MM_{Current OS}</p>
<p>NOTE: The methods in MY are simply copied into PACK### rather than MY being a superclass of PACK###. I don't remember the rationale.</p>
<p>NOTE: ExtUtils::Liblist should be removed from the inheritance hiearchy and simply be called as functions.</p>
<p>NOTE: Modules like File::Spec and Exporter have been omitted for clarity.</p> <h3>The MM_* hierarchy</h3>
<pre>                                MM_Win95   MM_NW5
                                     \      /
 MM_BeOS  MM_Cygwin  MM_OS2  MM_VMS  MM_Win32  MM_DOS  MM_UWIN
       \        |      |         |        /      /      /
        ------------------------------------------------
                           |       |
                        MM_Unix    |
                              |    |
                              MM_Any
</pre>
<p>NOTE: Each direct MM_Unix subclass is also an MM_Any subclass. This is a temporary hack because MM_Unix overrides some MM_Any methods with Unix specific code. It allows the non-Unix modules to see the original MM_Any implementations.</p>
<p>NOTE: Modules like File::Spec and Exporter have been omitted for clarity.</p> <h2>PATCHING</h2>
<p>If you have a question you'd like to see added to the FAQ (whether or not you have the answer) please either:</p>
<ul> <li>make a pull request on the MakeMaker github repository</li> <li>raise a issue on the MakeMaker github repository</li> <li>file an RT ticket</li> <li>email makemaker@perl.org</li>
</ul> <h2>AUTHOR</h2>
<p>The denizens of makemaker@perl.org.</p> <h2>SEE ALSO</h2>
<p>ExtUtils::MakeMaker</p>
