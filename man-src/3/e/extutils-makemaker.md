---
title: "ExtUtils::MakeMaker(3)"
name: "extutils-makemaker"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-makemaker/"
description: "ExtUtils::MakeMaker – Create a module Makefile"
---

<p>ExtUtils::MakeMaker – Create a module Makefile</p> <h2>SYNOPSIS</h2>
<pre><code>  use ExtUtils::MakeMaker;
  WriteMakefile(
      NAME              =&gt; "Foo::Bar",
      VERSION_FROM      =&gt; "lib/Foo/Bar.pm",
  );</code></pre><h2>DESCRIPTION</h2>
<p>This utility is designed to write a Makefile for an extension module from a Makefile.PL. It is based on the Makefile.SH model provided by Andy Dougherty and the perl5-porters.</p>
<p>It splits the task of generating the Makefile into several subroutines that can be individually overridden. Each subroutine returns the text it wishes to have written to the Makefile.</p>
<p>As there are various Make programs with incompatible syntax, which use operating system shells, again with incompatible syntax, it is important for users of this module to know which flavour of Make a Makefile has been written for so they'll use the correct one and won't have to face the possibly bewildering errors resulting from using the wrong one.</p>
<p>On POSIX systems, that program will likely be GNU Make; on Microsoft Windows, it will be either Microsoft NMake, DMake or GNU Make. See the section on the &quot;MAKE&quot; parameter for details.</p>
<p>ExtUtils::MakeMaker (EUMM) is object oriented. Each directory below the current directory that contains a Makefile.PL is treated as a separate object. This makes it possible to write an unlimited number of Makefiles with a single invocation of <b>WriteMakefile()</b>.</p>
<p>All inputs to WriteMakefile are Unicode characters, not just octets. EUMM seeks to handle all of these correctly. It is currently still not possible to portably use Unicode characters in module names, because this requires Perl to handle Unicode filenames, which is not yet the case on Windows.</p>
<p>See ExtUtils::MakeMaker::FAQ for details of the design and usage.</p> <h3>How To Write A Makefile.PL</h3>
<p>See ExtUtils::MakeMaker::Tutorial.</p>
<p>The long answer is the rest of the manpage :-)</p> <h3>Default Makefile Behaviour</h3>
<p>The generated Makefile enables the user of the extension to invoke</p>

<pre>  perl Makefile.PL # optionally &quot;perl Makefile.PL verbose&quot;
  make
  make test        # optionally set TEST_VERBOSE=1
  make install     # See below
</pre>
<p>The Makefile to be produced may be altered by adding arguments of the form &quot;KEY=VALUE&quot;. E.g.</p>

<pre>  perl Makefile.PL INSTALL_BASE=~
</pre>
<p>Other interesting targets in the generated Makefile are</p>

<pre>  make config     # to check if the Makefile is up-to-date
  make clean      # delete local temp files (Makefile gets renamed)
  make realclean  # delete derived files (including ./blib)
  make ci         # check in all the files in the MANIFEST file
  make dist       # see below the Distribution Support section
</pre> <h3>make test</h3>
<p>MakeMaker checks for the existence of a file named <i>test.pl</i> in the current directory, and if it exists it executes the script with the proper set of perl &quot;-I&quot; options.</p>
<p>MakeMaker also checks for any files matching glob(&quot;t/*.t&quot;). It will execute all matching files in alphabetical order via the Test::Harness module with the &quot;-I&quot; switches set correctly.</p>
<p>You can also organize your tests within subdirectories in the <i>t/</i> directory. To do so, use the <i>test</i> directive in your <i>Makefile.PL</i>. For example, if you had tests in:</p>

<pre>    t/foo
    t/foo/bar
</pre>
<p>You could tell make to run tests in both of those directories with the following directives:</p>

<pre>    test =&gt; {TESTS =&gt; 't/*/*.t t/*/*/*.t'}
    test =&gt; {TESTS =&gt; 't/foo/*.t t/foo/bar/*.t'}
</pre>
<p>The first will run all test files in all first-level subdirectories and all subdirectories they contain. The second will run tests in only the <i>t/foo</i> and <i>t/foo/bar</i>.</p>
<p>If you'd like to see the raw output of your tests, set the &quot;TEST_VERBOSE&quot; variable to true.</p>

<pre>  make test TEST_VERBOSE=1
</pre>
<p>If you want to run particular test files, set the &quot;TEST_FILES&quot; variable. It is possible to use globbing with this mechanism.</p>

<pre>  make test TEST_FILES='t/foobar.t t/dagobah*.t'
</pre>
<p>Windows users who are using &quot;nmake&quot; should note that due to a bug in &quot;nmake&quot;, when specifying &quot;TEST_FILES&quot; you must use back-slashes instead of forward-slashes.</p>

<pre>  nmake test TEST_FILES='t\foobar.t t\dagobah*.t'
</pre> <h3>make testdb</h3>
<p>A useful variation of the above is the target &quot;testdb&quot;. It runs the test under the Perl debugger (see perldebug). If the file <i>test.pl</i> exists in the current directory, it is used for the test.</p>
<p>If you want to debug some other testfile, set the &quot;TEST_FILE&quot; variable thusly:</p>

<pre>  make testdb TEST_FILE=t/mytest.t
</pre>
<p>By default the debugger is called using &quot;-d&quot; option to perl. If you want to specify some other option, set the &quot;TESTDB_SW&quot; variable:</p>

<pre>  make testdb TESTDB_SW=-Dx
</pre> <h3>make install</h3>
<p>make alone puts all relevant files into directories that are named by the macros INST_LIB, INST_ARCHLIB, INST_SCRIPT, INST_MAN1DIR and INST_MAN3DIR. All these default to something below ./blib if you are <i>not</i> building below the perl source directory. If you <i>are</i> building below the perl source, INST_LIB and INST_ARCHLIB default to ../../lib, and INST_SCRIPT is not defined.</p>
<p>The <i>install</i> target of the generated Makefile copies the files found below each of the INST_* directories to their INSTALL* counterparts. Which counterparts are chosen depends on the setting of INSTALLDIRS according to the following table:</p>

<pre>                                 INSTALLDIRS set to
                           perl        site          vendor
                 PERLPREFIX      SITEPREFIX          VENDORPREFIX
  INST_ARCHLIB   INSTALLARCHLIB  INSTALLSITEARCH     INSTALLVENDORARCH
  INST_LIB       INSTALLPRIVLIB  INSTALLSITELIB      INSTALLVENDORLIB
  INST_BIN       INSTALLBIN      INSTALLSITEBIN      INSTALLVENDORBIN
  INST_SCRIPT    INSTALLSCRIPT   INSTALLSITESCRIPT   INSTALLVENDORSCRIPT
  INST_MAN1DIR   INSTALLMAN1DIR  INSTALLSITEMAN1DIR  INSTALLVENDORMAN1DIR
  INST_MAN3DIR   INSTALLMAN3DIR  INSTALLSITEMAN3DIR  INSTALLVENDORMAN3DIR
</pre>
<p>The INSTALL... macros in turn default to their %Config ($Config{installprivlib}, $Config{installarchlib}, etc.) counterparts.</p>
<p>You can check the values of these variables on your system with</p>

<pre>    perl '-V:install.*'
</pre>
<p>And to check the sequence in which the library directories are searched by perl, run</p>

<pre>    perl -le 'print join $/, @INC'
</pre>
<p>Sometimes older versions of the module you're installing live in other directories in @INC. Because Perl loads the first version of a module it finds, not the newest, you might accidentally get one of these older versions even after installing a brand new version. To delete <i>all other</i> <i>versions of the module you're installing</i> (not simply older ones) set the &quot;UNINST&quot; variable.</p>

<pre>    make install UNINST=1
</pre> <h3>INSTALL_BASE</h3>
<p>INSTALL_BASE can be passed into Makefile.PL to change where your module will be installed. INSTALL_BASE is more like what everyone else calls &quot;prefix&quot; than PREFIX is.</p>
<p>To have everything installed in your home directory, do the following.</p>

<pre>    # Unix users, INSTALL_BASE=~ works fine
    perl Makefile.PL INSTALL_BASE=/path/to/your/home/dir
</pre>
<p>Like PREFIX, it sets several INSTALL* attributes at once. Unlike PREFIX it is easy to predict where the module will end up. The installation pattern looks like this:</p>

<pre>    INSTALLARCHLIB     INSTALL_BASE/lib/perl5/$Config{archname}
    INSTALLPRIVLIB     INSTALL_BASE/lib/perl5
    INSTALLBIN         INSTALL_BASE/bin
    INSTALLSCRIPT      INSTALL_BASE/bin
    INSTALLMAN1DIR     INSTALL_BASE/man/man1
    INSTALLMAN3DIR     INSTALL_BASE/man/man3
</pre>
<p>INSTALL_BASE in MakeMaker and &quot;--install_base&quot; in Module::Build (as of 0.28) install to the same location. If you want MakeMaker and Module::Build to install to the same location simply set INSTALL_BASE and &quot;--install_base&quot; to the same location.</p>
<p>INSTALL_BASE was added in 6.31.</p> <h3>PREFIX and LIB attribute</h3>
<p>PREFIX and LIB can be used to set several INSTALL* attributes in one go. Here's an example for installing into your home directory.</p>

<pre>    # Unix users, PREFIX=~ works fine
    perl Makefile.PL PREFIX=/path/to/your/home/dir
</pre>
<p>This will install all files in the module under your home directory, with man pages and libraries going into an appropriate place (usually ~/man and ~/lib). How the exact location is determined is complicated and depends on how your Perl was configured. INSTALL_BASE works more like what other build systems call &quot;prefix&quot; than PREFIX and we recommend you use that instead.</p>
<p>Another way to specify many INSTALL directories with a single parameter is LIB.</p>

<pre>    perl Makefile.PL LIB=~/lib
</pre>
<p>This will install the module's architecture-independent files into ~/lib, the architecture-dependent files into ~/lib/$archname.</p>
<p>Note, that in both cases the tilde expansion is done by MakeMaker, not by perl by default, nor by make.</p>
<p>Conflicts between parameters LIB, PREFIX and the various INSTALL* arguments are resolved so that:</p>
<ul> <li>setting LIB overrides any setting of INSTALLPRIVLIB, INSTALLARCHLIB, INSTALLSITELIB, INSTALLSITEARCH (and they are not affected by PREFIX);</li> <li>without LIB, setting PREFIX replaces the initial $Config{prefix} part of those INSTALL* arguments, even if the latter are explicitly set (but are set to still start with $Config{prefix}).</li>
</ul>
<p>If the user has superuser privileges, and is not working on AFS or relatives, then the defaults for INSTALLPRIVLIB, INSTALLARCHLIB, INSTALLSCRIPT, etc. will be appropriate, and this incantation will be the best:</p>

<pre>    perl Makefile.PL;
    make;
    make test
    make install
</pre>
<p>make install by default writes some documentation of what has been done into the file &quot;$(INSTALLARCHLIB)/perllocal.pod&quot;. This feature can be bypassed by calling make pure_install.</p> <h3>AFS users</h3>
<p>will have to specify the installation directories as these most probably have changed since perl itself has been installed. They will have to do this by calling</p>

<pre>    perl Makefile.PL INSTALLSITELIB=/afs/here/today \
        INSTALLSCRIPT=/afs/there/now INSTALLMAN3DIR=/afs/for/manpages
    make
</pre>
<p>Be careful to repeat this procedure every time you recompile an extension, unless you are sure the AFS installation directories are still valid.</p> <h3>Static Linking of a new Perl Binary</h3>
<p>An extension that is built with the above steps is ready to use on systems supporting dynamic loading. On systems that do not support dynamic loading, any newly created extension has to be linked together with the available resources. MakeMaker supports the linking process by creating appropriate targets in the Makefile whenever an extension is built. You can invoke the corresponding section of the makefile with</p>

<pre>    make perl
</pre>
<p>That produces a new perl binary in the current directory with all extensions linked in that can be found in INST_ARCHLIB, SITELIBEXP, and PERL_ARCHLIB. To do that, MakeMaker writes a new Makefile, on UNIX, this is called <i>Makefile.aperl</i> (may be system dependent). If you want to force the creation of a new perl, it is recommended that you delete this <i>Makefile.aperl</i>, so the directories are searched through for linkable libraries again.</p>
<p>The binary can be installed into the directory where perl normally resides on your machine with</p>

<pre>    make inst_perl
</pre>
<p>To produce a perl binary with a different name than &quot;perl&quot;, either say</p>

<pre>    perl Makefile.PL MAP_TARGET=myperl
    make myperl
    make inst_perl
</pre>
<p>or say</p>

<pre>    perl Makefile.PL
    make myperl MAP_TARGET=myperl
    make inst_perl MAP_TARGET=myperl
</pre>
<p>In any case you will be prompted with the correct invocation of the &quot;inst_perl&quot; target that installs the new binary into INSTALLBIN.</p>
<p>make inst_perl by default writes some documentation of what has been done into the file &quot;$(INSTALLARCHLIB)/perllocal.pod&quot;. This can be bypassed by calling make pure_inst_perl.</p>
<p>Warning: the inst_perl: target will most probably overwrite your existing perl binary. Use with care!</p>
<p>Sometimes you might want to build a statically linked perl although your system supports dynamic loading. In this case you may explicitly set the linktype with the invocation of the Makefile.PL or make:</p>

<pre>    perl Makefile.PL LINKTYPE=static    # recommended
</pre>
<p>or</p>

<pre>    make LINKTYPE=static                # works on most systems
</pre> <h3>Determination of Perl Library and Installation Locations</h3>
<p>MakeMaker needs to know, or to guess, where certain things are located. Especially INST_LIB and INST_ARCHLIB (where to put the files during the <b><a href="/docs/linux/man/1-make/">make</a></b>(1) run), PERL_LIB and PERL_ARCHLIB (where to read existing modules from), and PERL_INC (header files and &quot;libperl*.*&quot;).</p>
<p>Extensions may be built either using the contents of the perl source directory tree or from the installed perl library. The recommended way is to build extensions after you have run 'make install' on perl itself. You can do that in any directory on your hard disk that is not below the perl source tree. The support for extensions below the ext directory of the perl distribution is only good for the standard extensions that come with perl.</p>
<p>If an extension is being built below the &quot;ext/&quot; directory of the perl source then MakeMaker will set PERL_SRC automatically (e.g., &quot;../..&quot;). If PERL_SRC is defined and the extension is recognized as a standard extension, then other variables default to the following:</p>

<pre>  PERL_INC     = PERL_SRC
  PERL_LIB     = PERL_SRC/lib
  PERL_ARCHLIB = PERL_SRC/lib
  INST_LIB     = PERL_LIB
  INST_ARCHLIB = PERL_ARCHLIB
</pre>
<p>If an extension is being built away from the perl source then MakeMaker will leave PERL_SRC undefined and default to using the installed copy of the perl library. The other variables default to the following:</p>

<pre>  PERL_INC     = $archlibexp/CORE
  PERL_LIB     = $privlibexp
  PERL_ARCHLIB = $archlibexp
  INST_LIB     = ./blib/lib
  INST_ARCHLIB = ./blib/arch
</pre>
<p>If perl has not yet been installed then PERL_SRC can be defined on the command line as shown in the previous section.</p> <h3>Which architecture dependent directory?</h3>
<p>If you don't want to keep the defaults for the INSTALL* macros, MakeMaker helps you to minimize the typing needed: the usual relationship between INSTALLPRIVLIB and INSTALLARCHLIB is determined by Configure at perl compilation time. MakeMaker supports the user who sets INSTALLPRIVLIB. If INSTALLPRIVLIB is set, but INSTALLARCHLIB not, then MakeMaker defaults the latter to be the same subdirectory of INSTALLPRIVLIB as Configure decided for the counterparts in %Config, otherwise it defaults to INSTALLPRIVLIB. The same relationship holds for INSTALLSITELIB and INSTALLSITEARCH.</p>
<p>MakeMaker gives you much more freedom than needed to configure internal variables and get different results. It is worth mentioning that <b><a href="/docs/linux/man/1-make/">make</a></b>(1) also lets you configure most of the variables that are used in the Makefile. But in the majority of situations this will not be necessary, and should only be done if the author of a package recommends it (or you know what you're doing).</p> <h3>Using Attributes and Parameters</h3>
<p>The following attributes may be specified as arguments to <b>WriteMakefile()</b> or as NAME=VALUE pairs on the command line. Attributes that became available with later versions of MakeMaker are indicated.</p>
<p>A computer-readable list of recognized attributes is available as %ExtUtils::MakeMakers::Recognized_Att_Keys, supported since 7.72. You can check whether a particular parameter is supported by the current version of ExtUtils::MakeMaker by checking whether it exists in the hash.</p>
<p>In order to maintain portability of attributes with older versions of MakeMaker you may want to use App::EUMM::Upgrade with your &quot;Makefile.PL&quot;.</p>
<dl> 
<dt>ABSTRACT</dt> 
<dd>One line description of the module. Will be included in PPD file.</dd> 
<dt>ABSTRACT_FROM</dt> 
<dd>Name of the file that contains the package description. MakeMaker looks for a line in the POD matching /^($package\s-\s)(.*)/. This is typically the first line in the &quot;=head1 NAME&quot; section. $2 becomes the abstract.</dd> 
<dt>AUTHOR</dt> 
<dd>Array of strings containing name (and email address) of package author(s). Is used in CPAN Meta files (META.yml or META.json) and PPD (Perl Package Description) files for PPM (Perl Package Manager).</dd> 
<dt>BINARY_LOCATION</dt> 
<dd>Used when creating PPD files for binary packages. It can be set to a full or relative path or URL to the binary archive for a particular architecture. For example:  <pre>        perl Makefile.PL BINARY_LOCATION=x86/Agent.tar.gz
    </pre> <p>builds a PPD package that references a binary of the &quot;Agent&quot; package, located in the &quot;x86&quot; directory relative to the PPD itself.</p> </dd> 
<dt>BUILD_REQUIRES</dt> 
<dd>Available in version 6.55_03 and above. <p>A hash of modules that are needed to build your module but not run it.</p> <p>This will go into the &quot;build_requires&quot; field of your <i>META.yml</i> and the &quot;build&quot; of the &quot;prereqs&quot; field of your <i>META.json</i>.</p> <p>Defaults to &quot;{ &quot;ExtUtils::MakeMaker&quot; =&gt; 0 }&quot; if this attribute is not specified.</p> <p>The format is the same as PREREQ_PM.</p> </dd> 
<dt>C</dt> 
<dd>Ref to array of *.c file names. Initialised from a directory scan and the values portion of the XS attribute hash. This is not currently used by MakeMaker but may be handy in Makefile.PLs.</dd> 
<dt>CCFLAGS</dt> 
<dd>String that will be included in the compiler call command line between the arguments INC and OPTIMIZE. Note that setting this will overwrite its default value ($Config::Config{ccflags}); to preserve that, include the default value directly, e.g.:  <pre>    CCFLAGS =&gt; &quot;$Config::Config{ccflags} ...&quot;
    </pre> <p>The default value is taken from $Config{ccflags}. When overriding CCFLAGS, make sure to include the $Config{ccflags} settings to avoid binary incompatibilities.</p> </dd> 
<dt>CONFIG</dt> 
<dd>Arrayref. E.g. [qw(archname manext)] defines ARCHNAME &amp; MANEXT from config.sh. MakeMaker will add to CONFIG the following values anyway: ar cc cccdlflags ccdlflags cpprun dlext dlsrc ld lddlflags ldflags libc lib_ext obj_ext ranlib sitelibexp sitearchexp so</dd> 
<dt>CONFIGURE</dt> 
<dd>CODE reference. The subroutine should return a hash reference. The hash may contain further attributes, e.g. {LIBS =&gt; ...}, that have to be determined by some evaluation method.</dd> 
<dt>CONFIGURE_REQUIRES</dt> 
<dd>Available in version 6.52 and above. <p>A hash of modules that are required to run Makefile.PL itself, but not to run your distribution.</p> <p>This will go into the &quot;configure_requires&quot; field of your <i>META.yml</i> and the &quot;configure&quot; of the &quot;prereqs&quot; field of your <i>META.json</i>.</p> <p>Defaults to &quot;{ &quot;ExtUtils::MakeMaker&quot; =&gt; 0 }&quot; if this attribute is not specified.</p> <p>The format is the same as PREREQ_PM.</p> </dd> 
<dt>DEFINE</dt> 
<dd>Something like &quot;-DHAVE_UNISTD_H&quot;</dd> 
<dt>DESTDIR</dt> 
<dd>This is the root directory into which the code will be installed. It <i>prepends itself to the normal prefix</i>. For example, if your code would normally go into <i>/usr/local/lib/perl</i> you could set DESTDIR=~/tmp/ and installation would go into <i>~/tmp/usr/local/lib/perl</i>. <p>This is primarily of use for people who repackage Perl modules.</p> <p>NOTE: Due to the nature of make, it is important that you put the trailing slash on your DESTDIR. <i>~/tmp/</i> not <i>~/tmp</i>.</p> </dd> 
<dt>DIR</dt> 
<dd>Ref to array of subdirectories containing Makefile.PLs e.g. ['sdbm'] in ext/SDBM_File</dd> 
<dt>DISTNAME</dt> 
<dd>A safe filename for the package. <p>Defaults to NAME below but with :: replaced with -.</p> <p>For example, Foo::Bar becomes Foo-Bar.</p> </dd> 
<dt>DISTVNAME</dt> 
<dd>Your name for distributing the package with the version number included. This is used by 'make dist' to name the resulting archive file. <p>Defaults to DISTNAME-VERSION.</p> <p>For example, version 1.04 of Foo::Bar becomes Foo-Bar-1.04.</p> <p>On some OS's where . has special meaning VERSION_SYM may be used in place of VERSION.</p> </dd> 
<dt>DLEXT</dt> 
<dd>Specifies the extension of the module's loadable object. For example:  <pre>  DLEXT =&gt; 'unusual_ext', # Default value is $Config{so}
    </pre> <p>NOTE: When using this option to alter the extension of a module's loadable object, it is also necessary that the module's pm file specifies the same change:</p>  <pre>  local $DynaLoader::dl_dlext = 'unusual_ext';
    </pre> </dd> 
<dt>DL_FUNCS</dt> 
<dd>Hashref of symbol names for routines to be made available as universal symbols. Each key/value pair consists of the package name and an array of routine names in that package. Used only under AIX, OS/2, VMS and Win32 at present. The routine names supplied will be expanded in the same way as XSUB names are expanded by the <b>XS()</b> macro. Defaults to  <pre>  {&quot;$(NAME)&quot; =&gt; [&quot;boot_$(NAME)&quot; ] }
    </pre> <p>e.g.</p>  <pre>  {&quot;RPC&quot; =&gt; [qw( boot_rpcb rpcb_gettime getnetconfigent )],
   &quot;NetconfigPtr&quot; =&gt; [ 'DESTROY'] }
    </pre> <p>Please see the ExtUtils::Mksymlists documentation for more information about the DL_FUNCS, DL_VARS and FUNCLIST attributes.</p> </dd> 
<dt>DL_VARS</dt> 
<dd>Array of symbol names for variables to be made available as universal symbols. Used only under AIX, OS/2, VMS and Win32 at present. Defaults to []. (e.g. [ qw(Foo_version Foo_numstreams Foo_tree ) ])</dd> 
<dt>EXCLUDE_EXT</dt> 
<dd>Array of extension names to exclude when doing a static build. This is ignored if INCLUDE_EXT is present. Consult INCLUDE_EXT for more details. (e.g. [ qw( Socket POSIX ) ] ) <p>This attribute may be most useful when specified as a string on the command line: perl Makefile.PL EXCLUDE_EXT='Socket Safe'</p> </dd> 
<dt>EXE_FILES</dt> 
<dd>Ref to array of executable files. The files will be copied to the INST_SCRIPT directory. Make realclean will delete them from there again. <p>If your executables start with something like #!perl or #!/usr/bin/perl MakeMaker will change this to the path of the perl 'Makefile.PL' was invoked with so the programs will be sure to run properly even if perl is not in /usr/bin/perl.</p> </dd> 
<dt>FIRST_MAKEFILE</dt> 
<dd>The name of the Makefile to be produced. This is used for the second Makefile that will be produced for the MAP_TARGET. <p>Defaults to 'Makefile' or 'Descrip.MMS' on VMS.</p> <p>(Note: we couldn't use MAKEFILE because dmake uses this for something else).</p> </dd> 
<dt>FULLPERL</dt> 
<dd>Perl binary able to run this extension, load XS modules, etc...</dd> 
<dt>FULLPERLRUN</dt> 
<dd>Like PERLRUN, except it uses FULLPERL.</dd> 
<dt>FULLPERLRUNINST</dt> 
<dd>Like PERLRUNINST, except it uses FULLPERL.</dd> 
<dt>FUNCLIST</dt> 
<dd>This provides an alternate means to specify function names to be exported from the extension. Its value is a reference to an array of function names to be exported by the extension. These names are passed through unaltered to the linker options file.</dd> 
<dt>H</dt> 
<dd>Ref to array of *.h file names. Similar to C.</dd> 
<dt>IMPORTS</dt> 
<dd>This attribute is used to specify names to be imported into the extension. Takes a hash ref. <p>It is only used on OS/2 and Win32.</p> </dd> 
<dt>INC</dt> 
<dd>Include file dirs eg: &quot;-I/usr/5include -I/path/to/inc&quot;</dd> 
<dt>INCLUDE_EXT</dt> 
<dd>Array of extension names to be included when doing a static build. MakeMaker will normally build with all of the installed extensions when doing a static build, and that is usually the desired behavior. If INCLUDE_EXT is present then MakeMaker will build only with those extensions which are explicitly mentioned. (e.g. [ qw( Socket POSIX ) ]) <p>It is not necessary to mention DynaLoader or the current extension when filling in INCLUDE_EXT. If the INCLUDE_EXT is mentioned but is empty then only DynaLoader and the current extension will be included in the build.</p> <p>This attribute may be most useful when specified as a string on the command line: perl Makefile.PL INCLUDE_EXT='POSIX Socket Devel::Peek'</p> </dd> 
<dt>INSTALLARCHLIB</dt> 
<dd>Used by 'make install', which copies files from INST_ARCHLIB to this directory if INSTALLDIRS is set to perl.</dd> 
<dt>INSTALLBIN</dt> 
<dd>Directory to install binary files (e.g. tkperl) into if INSTALLDIRS=perl.</dd> 
<dt>INSTALLDIRS</dt> 
<dd>Determines which of the sets of installation directories to choose: perl, site or vendor. Defaults to site.</dd> 
<dt>INSTALLMAN1DIR</dt> 
 
<dt>INSTALLMAN3DIR</dt> 
<dd>These directories get the man pages at 'make install' time if INSTALLDIRS=perl. Defaults to $Config{installman*dir}. <p>If set to 'none', no man pages will be installed.</p> </dd> 
<dt>INSTALLPRIVLIB</dt> 
<dd>Used by 'make install', which copies files from INST_LIB to this directory if INSTALLDIRS is set to perl. <p>Defaults to $Config{installprivlib}.</p> </dd> 
<dt>INSTALLSCRIPT</dt> 
<dd>Available in version 6.30_02 and above. <p>Used by 'make install' which copies files from INST_SCRIPT to this directory if INSTALLDIRS=perl.</p> </dd> 
<dt>INSTALLSITEARCH</dt> 
<dd>Used by 'make install', which copies files from INST_ARCHLIB to this directory if INSTALLDIRS is set to site (default).</dd> 
<dt>INSTALLSITEBIN</dt> 
<dd>Used by 'make install', which copies files from INST_BIN to this directory if INSTALLDIRS is set to site (default).</dd> 
<dt>INSTALLSITELIB</dt> 
<dd>Used by 'make install', which copies files from INST_LIB to this directory if INSTALLDIRS is set to site (default).</dd> 
<dt>INSTALLSITEMAN1DIR</dt> 
 
<dt>INSTALLSITEMAN3DIR</dt> 
<dd>These directories get the man pages at 'make install' time if INSTALLDIRS=site (default). Defaults to $(SITEPREFIX)/man/man$(MAN*EXT). <p>If set to 'none', no man pages will be installed.</p> </dd> 
<dt>INSTALLSITESCRIPT</dt> 
<dd>Used by 'make install' which copies files from INST_SCRIPT to this directory if INSTALLDIRS is set to site (default).</dd> 
<dt>INSTALLVENDORARCH</dt> 
<dd>Used by 'make install', which copies files from INST_ARCHLIB to this directory if INSTALLDIRS is set to vendor. Note that if you do not set this, the value of INSTALLVENDORLIB will be used, which is probably not what you want.</dd> 
<dt>INSTALLVENDORBIN</dt> 
<dd>Used by 'make install', which copies files from INST_BIN to this directory if INSTALLDIRS is set to vendor.</dd> 
<dt>INSTALLVENDORLIB</dt> 
<dd>Used by 'make install', which copies files from INST_LIB to this directory if INSTALLDIRS is set to vendor.</dd> 
<dt>INSTALLVENDORMAN1DIR</dt> 
 
<dt>INSTALLVENDORMAN3DIR</dt> 
<dd>These directories get the man pages at 'make install' time if INSTALLDIRS=vendor. Defaults to $(VENDORPREFIX)/man/man$(MAN*EXT). <p>If set to 'none', no man pages will be installed.</p> </dd> 
<dt>INSTALLVENDORSCRIPT</dt> 
<dd>Available in version 6.30_02 and above. <p>Used by 'make install' which copies files from INST_SCRIPT to this directory if INSTALLDIRS is set to vendor.</p> </dd> 
<dt>INST_ARCHLIB</dt> 
<dd>Same as INST_LIB for architecture dependent files.</dd> 
<dt>INST_BIN</dt> 
<dd>Directory to put real binary files during 'make'. These will be copied to INSTALLBIN during 'make install'</dd> 
<dt>INST_LIB</dt> 
<dd>Directory where we put library files of this extension while building it.</dd> 
<dt>INST_MAN1DIR</dt> 
<dd>Directory to hold the man pages at 'make' time</dd> 
<dt>INST_MAN3DIR</dt> 
<dd>Directory to hold the man pages at 'make' time</dd> 
<dt>INST_SCRIPT</dt> 
<dd>Directory where executable files should be installed during 'make'. Defaults to &quot;./blib/script&quot;, just to have a dummy location during testing. make install will copy the files in INST_SCRIPT to INSTALLSCRIPT.</dd> 
<dt>LD</dt> 
<dd>Program to be used to link libraries for dynamic loading. <p>Defaults to $Config{ld}.</p> </dd> 
<dt>LDDLFLAGS</dt> 
<dd>Any special flags that might need to be passed to ld to create a shared library suitable for dynamic loading. It is up to the makefile to use it. (See &quot;lddlflags&quot; in Config) <p>Defaults to $Config{lddlflags}.</p> </dd> 
<dt>LDFROM</dt> 
<dd>Defaults to &quot;$(OBJECT)&quot; and is used in the ld command to specify what files to link/load from (also see dynamic_lib below for how to specify ld flags)</dd> 
<dt>LIB</dt> 
<dd>LIB should only be set at &quot;perl Makefile.PL&quot; time but is allowed as a MakeMaker argument. It has the effect of setting both INSTALLPRIVLIB and INSTALLSITELIB to that value regardless any explicit setting of those arguments (or of PREFIX). INSTALLARCHLIB and INSTALLSITEARCH are set to the corresponding architecture subdirectory.</dd> 
<dt>LIBPERL_A</dt> 
<dd>The filename of the perllibrary that will be used together with this extension. Defaults to libperl.a.</dd> 
<dt>LIBS</dt> 
<dd>An anonymous array of alternative library specifications to be searched for (in order) until at least one library is found. E.g.  <pre>  'LIBS' =&gt; [&quot;-lgdbm&quot;, &quot;-ldbm -lfoo&quot;, &quot;-L/path -ldbm.nfs&quot;]
    </pre> <p>Mind, that any element of the array contains a complete set of arguments for the ld command. So do not specify</p>  <pre>  'LIBS' =&gt; [&quot;-ltcl&quot;, &quot;-ltk&quot;, &quot;-lX11&quot;]
    </pre> <p>See ODBM_File/Makefile.PL for an example, where an array is needed. If you specify a scalar as in</p>  <pre>  'LIBS' =&gt; &quot;-ltcl -ltk -lX11&quot;
    </pre> <p>MakeMaker will turn it into an array with one element.</p> </dd> 
<dt>LICENSE</dt> 
<dd>Available in version 6.31 and above. <p>The licensing terms of your distribution. Generally it's &quot;perl_5&quot; for the same license as Perl itself.</p> <p>See CPAN::Meta::Spec for the list of options.</p> <p>Defaults to &quot;unknown&quot;.</p> </dd> 
<dt>LINKTYPE</dt> 
<dd>'static' or 'dynamic' (default unless usedl=undef in config.sh). Should only be used to force static linking (also see linkext below).</dd> 
<dt>MAGICXS</dt> 
<dd>Available in version 6.8305 and above. <p>When this is set to 1, &quot;OBJECT&quot; will be automagically derived from &quot;O_FILES&quot;.</p> </dd> 
<dt>MAKE</dt> 
<dd>Available in version 6.30_01 and above. <p>Variant of make you intend to run the generated Makefile with. This parameter lets Makefile.PL know what make quirks to account for when generating the Makefile.</p> <p>MakeMaker also honors the MAKE environment variable. This parameter takes precedence.</p> <p>Currently the only significant values are 'dmake' and 'nmake' for Windows users, instructing MakeMaker to generate a Makefile in the flavour of DMake (&quot;Dennis Vadura's Make&quot;) or Microsoft NMake respectively.</p> <p>Defaults to $Config{make}, which may go looking for a Make program in your environment.</p> <p>How are you supposed to know what flavour of Make a Makefile has been generated for if you didn't specify a value explicitly? Search the generated Makefile for the definition of the MAKE variable, which is used to recursively invoke the Make utility. That will tell you what Make you're supposed to invoke the Makefile with.</p> </dd> 
<dt>MAKEAPERL</dt> 
<dd>Boolean which tells MakeMaker that it should include the rules to make a perl. This is handled automatically as a switch by MakeMaker. The user normally does not need it.</dd> 
<dt>MAKEFILE_OLD</dt> 
<dd>When 'make clean' or similar is run, the $(FIRST_MAKEFILE) will be backed up at this location. <p>Defaults to $(FIRST_MAKEFILE).old or $(FIRST_MAKEFILE)_old on VMS.</p> </dd> 
<dt>MAN1PODS</dt> 
<dd>Hashref of pod-containing files. MakeMaker will default this to all EXE_FILES files that include POD directives. The files listed here will be converted to man pages and installed as was requested at Configure time. <p>This hash should map POD files (or scripts containing POD) to the man file names under the &quot;blib/man1/&quot; directory, as in the following example:</p>  <pre>  MAN1PODS            =&gt; {
    'doc/command.pod'    =&gt; 'blib/man1/command.1',
    'scripts/script.pl'  =&gt; 'blib/man1/script.1',
  }
    </pre> </dd> 
<dt>MAN3PODS</dt> 
<dd>Hashref that assigns to *.pm and *.pod files the files into which the manpages are to be written. MakeMaker parses all *.pod and *.pm files for POD directives. Files that contain POD will be the default keys of the MAN3PODS hashref. These will then be converted to man pages during &quot;make&quot; and will be installed during &quot;make install&quot;. <p>Example similar to MAN1PODS.</p> </dd> 
<dt>MAP_TARGET</dt> 
<dd>If it is intended that a new perl binary be produced, this variable may hold a name for that binary. Defaults to perl</dd> 
<dt>META_ADD</dt> 
 
<dt>META_MERGE</dt> 
<dd>Available in version 6.46 and above. <p>A hashref of items to add to the CPAN Meta file (<i>META.yml</i> or <i>META.json</i>).</p> <p>They differ in how they behave if they have the same key as the default metadata. META_ADD will override the default value with its own. META_MERGE will merge its value with the default.</p> <p>Unless you want to override the defaults, prefer META_MERGE so as to get the advantage of any future defaults.</p> <p>Where prereqs are concerned, if META_MERGE is used, prerequisites are merged with their counterpart WriteMakefile() argument (PREREQ_PM is merged into {prereqs}{runtime}{requires}, BUILD_REQUIRES into &quot;{prereqs}{build}{requires}&quot;, CONFIGURE_REQUIRES into &quot;{prereqs}{configure}{requires}&quot;, and TEST_REQUIRES into &quot;{prereqs}{test}{requires})&quot;. When prereqs are specified with META_ADD, the only prerequisites added to the file come from the metadata, not WriteMakefile() arguments.</p> <p>Note that these configuration options are only used for generating <i>META.yml</i> and <i>META.json</i> -- they are NOT used for <i>MYMETA.yml</i> and <i>MYMETA.json</i>. Therefore data in these fields should NOT be used for dynamic (user-side) configuration.</p> <p>By default CPAN Meta specification 1.4 is used. In order to use CPAN Meta specification 2.0, indicate with &quot;meta-spec&quot; the version you want to use.</p>  <pre>  META_MERGE        =&gt; {
    &quot;meta-spec&quot; =&gt; { version =&gt; 2 },
    resources =&gt; {
      repository =&gt; {
          type =&gt; 'git',
          url =&gt; 'git://github.com/Perl-Toolchain-Gang/ExtUtils-MakeMaker.git',
          web =&gt; 'https://github.com/Perl-Toolchain-Gang/ExtUtils-MakeMaker',
      },
    },
  },
    </pre> </dd> 
<dt>MIN_PERL_VERSION</dt> 
<dd>Available in version 6.48 and above. <p>The minimum required version of Perl for this distribution.</p> <p>Either the 5.006001 or the 5.6.1 format is acceptable.</p> </dd> 
<dt>MYEXTLIB</dt> 
<dd>If the extension links to a library that it builds, set this to the name of the library (see SDBM_File)</dd> 
<dt>NAME</dt> 
<dd>The package representing the distribution. For example, &quot;Test::More&quot; or &quot;ExtUtils::MakeMaker&quot;. It will be used to derive information about the distribution such as the &quot;DISTNAME&quot;, installation locations within the Perl library and where XS files will be looked for by default (see &quot;XS&quot;). <p>&quot;NAME&quot; <i>must</i> be a valid Perl package name and it <i>must</i> have an associated &quot;.pm&quot; file. For example, &quot;Foo::Bar&quot; is a valid &quot;NAME&quot; and there must exist <i>Foo/Bar.pm</i>. Any XS code should be in <i>Bar.xs</i> unless stated otherwise.</p> <p>Your distribution <b>must</b> have a &quot;NAME&quot;.</p> </dd> 
<dt>NEEDS_LINKING</dt> 
<dd>MakeMaker will figure out if an extension contains linkable code anywhere down the directory tree, and will set this variable accordingly, but you can speed it up a very little bit if you define this boolean variable yourself.</dd> 
<dt>NOECHO</dt> 
<dd>Command so make does not print the literal commands it's running. <p>By setting it to an empty string you can generate a Makefile that prints all commands. Mainly used in debugging MakeMaker itself.</p> <p>Defaults to &quot;@&quot;.</p> </dd> 
<dt>NORECURS</dt> 
<dd>Boolean. Attribute to inhibit descending into subdirectories.</dd> 
<dt>NO_META</dt> 
<dd>When true, suppresses the generation and addition to the MANIFEST of the META.yml and META.json module meta-data files during 'make distdir'. <p>Defaults to false.</p> </dd> 
<dt>NO_MYMETA</dt> 
<dd>Available in version 6.57_02 and above. <p>When true, suppresses the generation of MYMETA.yml and MYMETA.json module meta-data files during 'perl Makefile.PL'.</p> <p>Defaults to false.</p> </dd> 
<dt>NO_PACKLIST</dt> 
<dd>Available in version 6.7501 and above. <p>When true, suppresses the writing of &quot;packlist&quot; files for installs.</p> <p>Defaults to false.</p> </dd> 
<dt>NO_PERLLOCAL</dt> 
<dd>Available in version 6.7501 and above. <p>When true, suppresses the appending of installations to &quot;perllocal&quot;.</p> <p>Defaults to false.</p> </dd> 
<dt>NO_VC</dt> 
<dd>In general, any generated Makefile checks for the current version of MakeMaker and the version the Makefile was built under. If NO_VC is set, the version check is neglected. Do not write this into your Makefile.PL, use it interactively instead.</dd> 
<dt>OBJECT</dt> 
<dd>List of object files, defaults to '$(BASEEXT)$(OBJ_EXT)', but can be a long string or an array containing all object files, e.g. &quot;tkpBind.o tkpButton.o tkpCanvas.o&quot; or [&quot;tkpBind.o&quot;, &quot;tkpButton.o&quot;, &quot;tkpCanvas.o&quot;] <p>(Where BASEEXT is the last component of NAME, and OBJ_EXT is $Config{obj_ext}.)</p> </dd> 
<dt>OPTIMIZE</dt> 
<dd>Defaults to &quot;-O&quot;. Set it to &quot;-g&quot; to turn debugging on. The flag is passed to subdirectory makes.</dd> 
<dt>PERL</dt> 
<dd>Perl binary for tasks that can be done by miniperl. If it contains spaces or other shell metacharacters, it needs to be quoted in a way that protects them, since this value is intended to be inserted in a shell command line in the Makefile. E.g.:  <pre>  # Perl executable lives in &quot;C:/Program Files/Perl/bin&quot;
  # Normally you don't need to set this yourself!
  $ perl Makefile.PL PERL='&quot;C:/Program Files/Perl/bin/perl.exe&quot; -w'
    </pre> </dd> 
<dt>PERL_CORE</dt> 
<dd>Set only when MakeMaker is building the extensions of the Perl core distribution.</dd> 
<dt>PERLMAINCC</dt> 
<dd>The call to the program that is able to compile perlmain.c. Defaults to $(CC).</dd> 
<dt>PERL_ARCHLIB</dt> 
<dd>Same as for PERL_LIB, but for architecture dependent files. <p>Used only when MakeMaker is building the extensions of the Perl core distribution (because normally $(PERL_ARCHLIB) is automatically in @INC, and adding it would get in the way of PERL5LIB).</p> </dd> 
<dt>PERL_LIB</dt> 
<dd>Directory containing the Perl library to use. <p>Used only when MakeMaker is building the extensions of the Perl core distribution (because normally $(PERL_LIB) is automatically in @INC, and adding it would get in the way of PERL5LIB).</p> </dd> 
<dt>PERL_MALLOC_OK</dt> 
<dd>defaults to 0. Should be set to TRUE if the extension can work with the memory allocation routines substituted by the Perl <b>malloc()</b> subsystem. This should be applicable to most extensions with exceptions of those</dd>
</dl> <ul> <li>with bugs in memory allocations which are caught by Perl's <b>malloc()</b>;</li> <li>which interact with the memory allocator in other ways than via <b>malloc()</b>, <b>realloc()</b>, <b>free()</b>, <b>calloc()</b>, <b>sbrk()</b> and <b>brk()</b>;</li> <li>which rely on special alignment which is not provided by Perl's <b>malloc()</b>.</li>
</ul> <p><b>NOTE.</b> Neglecting to set this flag in <i>any one</i> of the loaded extension nullifies many advantages of Perl's <b>malloc()</b>, such as better usage of system resources, error detection, memory usage reporting, catchable failure of memory allocations, etc.</p> <dl> 
<dt>PERLPREFIX</dt> 
<dd>Directory under which core modules are to be installed. <p>Defaults to $Config{installprefixexp}, falling back to $Config{installprefix}, $Config{prefixexp} or $Config{prefix} should $Config{installprefixexp} not exist.</p> <p>Overridden by PREFIX.</p> </dd> 
<dt>PERLRUN</dt> 
<dd>Use this instead of $(PERL) when you wish to run perl. It will set up extra necessary flags for you.</dd> 
<dt>PERLRUNINST</dt> 
<dd>Use this instead of $(PERL) when you wish to run perl to work with modules. It will add things like -I$(INST_ARCH) and other necessary flags so perl can see the modules you're about to install.</dd> 
<dt>PERL_SRC</dt> 
<dd>Directory containing the Perl source code (use of this should be avoided, it may be undefined)</dd> 
<dt>PERM_DIR</dt> 
<dd>Available in version 6.51_01 and above. <p>Desired permission for directories. Defaults to 755.</p> </dd> 
<dt>PERM_RW</dt> 
<dd>Desired permission for read/writable files. Defaults to 644.</dd> 
<dt>PERM_RWX</dt> 
<dd>Desired permission for executable files. Defaults to 755.</dd> 
<dt>PL_FILES</dt> 
<dd>MakeMaker can run programs to generate files for you at build time. By default any file named *.PL (except Makefile.PL and Build.PL) in the top level directory will be assumed to be a Perl program and run passing its own basename in as an argument. This basename is actually a build target, and there is an intention, but not a requirement, that the *.PL file make the file passed to to as an argument. For example...  <pre>    perl foo.PL foo
    </pre> <p>This behavior can be overridden by supplying your own set of files to search. PL_FILES accepts a hash ref, the key being the file to run and the value is passed in as the first argument when the PL file is run.</p>  <pre>    PL_FILES =&gt; {'bin/foobar.PL' =&gt; 'bin/foobar'}
    PL_FILES =&gt; {'foo.PL' =&gt; 'foo.c'}
    </pre> <p>Would run bin/foobar.PL like this:</p>  <pre>    perl bin/foobar.PL bin/foobar
    </pre> <p>If multiple files from one program are desired an array ref can be used.</p>  <pre>    PL_FILES =&gt; {'bin/foobar.PL' =&gt; [qw(bin/foobar1 bin/foobar2)]}
    </pre> <p>In this case the program will be run multiple times using each target file.</p>  <pre>    perl bin/foobar.PL bin/foobar1
    perl bin/foobar.PL bin/foobar2
    </pre> <p>If an output file depends on extra input files beside the script itself, a hash ref can be used in version 7.36 and above:</p>  <pre>    PL_FILES =&gt; { 'foo.PL' =&gt; {
        'foo.out' =&gt; 'foo.in',
        'bar.out' =&gt; [qw(bar1.in bar2.in)],
    }
    </pre> <p>In this case the extra input files will be passed to the program after the target file:</p>  <pre>   perl foo.PL foo.out foo.in
   perl foo.PL bar.out bar1.in bar2.in
    </pre> <p>PL files are normally run <b>after</b> pm_to_blib and include INST_LIB and INST_ARCH in their @INC, so the just built modules can be accessed... unless the PL file is making a module (or anything else in PM) in which case it is run <b>before</b> pm_to_blib and does not include INST_LIB and INST_ARCH in its @INC. This apparently odd behavior is there for backwards compatibility (and it's somewhat DWIM). The argument passed to the .PL is set up as a target to build in the Makefile. In other sections such as &quot;postamble&quot; you can specify a dependency on the filename/argument that the .PL is supposed (or will have, now that that is is a dependency) to generate. Note the file to be generated will still be generated and the .PL will still run even without an explicit dependency created by you, since the &quot;all&quot; target still depends on running all eligible to run.PL files.</p> </dd> 
<dt>PM</dt> 
<dd>Hashref of .pm files and *.pl files to be installed. e.g.  <pre>  {'name_of_file.pm' =&gt; '$(INST_LIB)/install_as.pm'}
    </pre> <p>By default this will include *.pm and *.pl and the files found in the PMLIBDIRS directories. Defining PM in the Makefile.PL will override PMLIBDIRS.</p> </dd> 
<dt>PMLIBDIRS</dt> 
<dd>Ref to array of subdirectories containing library files. Defaults to [ 'lib', $(BASEEXT) ]. The directories will be scanned and <i>any</i> files they contain will be installed in the corresponding location in the library. A <b>libscan()</b> method can be used to alter the behaviour. Defining PM in the Makefile.PL will override PMLIBDIRS. <p>(Where BASEEXT is the last component of NAME.)</p> </dd> 
<dt>PM_FILTER</dt> 
<dd>A filter program, in the traditional Unix sense (input from stdin, output to stdout) that is passed on each .pm file during the build (in the <b>pm_to_blib()</b> phase). It is empty by default, meaning no filtering is done. You could use:  <pre>  PM_FILTER =&gt; 'perl -ne &quot;print unless /^#/&quot;',
    </pre> <p>to remove all the leading comments on the fly during the build. In order to be as portable as possible, please consider using a Perl one-liner rather than Unix (or other) utilities, as above. MakeMaker will escape the &quot;#&quot; for the Makefile, since what goes in the Makefile will depend on which &quot;make&quot; implementation is being targeted.</p> <p>You will almost certainly be better off using the &quot;PL_FILES&quot; system, instead. See above, or the ExtUtils::MakeMaker::FAQ entry.</p> </dd> 
<dt>POLLUTE</dt> 
<dd>Prior to 5.6 various interpreter variables were available without a &quot;PL_&quot; prefix, eg. &quot;PL_undef&quot; was available as &quot;undef&quot;. As of release 5.6, these are only defined if the POLLUTE flag is enabled:  <pre>  perl Makefile.PL POLLUTE=1
    </pre> <p>Please inform the module author if this is necessary to successfully install a module under 5.6 or later.</p> </dd> 
<dt>PPM_INSTALL_EXEC</dt> 
<dd>Name of the executable used to run &quot;PPM_INSTALL_SCRIPT&quot; below. (e.g. perl)</dd> 
<dt>PPM_INSTALL_SCRIPT</dt> 
<dd>Name of the script that gets executed by the Perl Package Manager after the installation of a package.</dd> 
<dt>PPM_UNINSTALL_EXEC</dt> 
<dd>Available in version 6.8502 and above. <p>Name of the executable used to run &quot;PPM_UNINSTALL_SCRIPT&quot; below. (e.g. perl)</p> </dd> 
<dt>PPM_UNINSTALL_SCRIPT</dt> 
<dd>Available in version 6.8502 and above. <p>Name of the script that gets executed by the Perl Package Manager before the removal of a package.</p> </dd> 
<dt>PREFIX</dt> 
<dd>This overrides all the default install locations. Man pages, libraries, scripts, etc... MakeMaker will try to make an educated guess about where to place things under the new PREFIX based on your Config defaults. Failing that, it will fall back to a structure which should be sensible for your platform. <p>If you specify LIB or any INSTALL* variables they will not be affected by the PREFIX.</p> </dd> 
<dt>PREREQ_FATAL</dt> 
<dd>Bool. If this parameter is true, failing to have the required modules (or the right versions thereof) will be fatal. &quot;perl Makefile.PL&quot; will &quot;die&quot; instead of simply informing the user of the missing dependencies. <p>It is <i>extremely</i> rare to have to use &quot;PREREQ_FATAL&quot;. Its use by module authors is <i>strongly discouraged</i> and should never be used lightly.</p> <p>For dependencies that are required in order to run &quot;Makefile.PL&quot;, see &quot;CONFIGURE_REQUIRES&quot;.</p> <p>Module installation tools have ways of resolving unmet dependencies but to do that they need a <i>Makefile</i>. Using &quot;PREREQ_FATAL&quot; breaks this. That's bad.</p> <p>Assuming you have good test coverage, your tests should fail with missing dependencies informing the user more strongly that something is wrong. You can write a <i>t/00compile.t</i> test which will simply check that your code compiles and stop &quot;make test&quot; prematurely if it doesn't. See &quot;BAIL_OUT&quot; in Test::More for more details.</p> </dd> 
<dt>PREREQ_PM</dt> 
<dd>A hash of modules that are needed to run your module. The keys are the module names ie. Test::More, and the minimum version is the value. If the required version number is 0 any version will do. The versions given may be a Perl v-string (see version) or a range (see CPAN::Meta::Requirements). <p>This will go into the &quot;requires&quot; field of your <i>META.yml</i> and the &quot;runtime&quot; of the &quot;prereqs&quot; field of your <i>META.json</i>.</p>  <pre>    PREREQ_PM =&gt; {
        # Require Test::More at least 0.47
        &quot;Test::More&quot; =&gt; &quot;0.47&quot;,
        # Require any version of Acme::Buffy
        &quot;Acme::Buffy&quot; =&gt; 0,
    }
    </pre> </dd> 
<dt>PREREQ_PRINT</dt> 
<dd>Bool. If this parameter is true, the prerequisites will be printed to stdout and MakeMaker will exit. The output format is an evalable hash ref.  <pre>  $PREREQ_PM = {
                 'A::B' =&gt; Vers1,
                 'C::D' =&gt; Vers2,
                 ...
               };
    </pre> <p>If a distribution defines a minimal required perl version, this is added to the output as an additional line of the form:</p>  <pre>  $MIN_PERL_VERSION = '5.008001';
    </pre> <p>If BUILD_REQUIRES is not empty, it will be dumped as $BUILD_REQUIRES hashref.</p> </dd> 
<dt>PRINT_PREREQ</dt> 
<dd>RedHatism for &quot;PREREQ_PRINT&quot;. The output format is different, though:  <pre>    perl(A::B)&gt;=Vers1 perl(C::D)&gt;=Vers2 ...
    </pre> <p>A minimal required perl version, if present, will look like this:</p>  <pre>    perl(perl)&gt;=5.008001
    </pre> </dd> 
<dt>SITEPREFIX</dt> 
<dd>Like PERLPREFIX, but only for the site install locations. <p>Defaults to $Config{siteprefixexp}. Perls prior to 5.6.0 didn't have an explicit siteprefix in the Config. In those cases $Config{installprefix} will be used.</p> <p>Overridable by PREFIX</p> </dd> 
<dt>SIGN</dt> 
<dd>Available in version 6.18 and above. <p>When true, perform the generation and addition to the MANIFEST of the SIGNATURE file in the distdir during 'make distdir', via 'cpansign -s'.</p> <p>Note that you need to install the Module::Signature module to perform this operation.</p> <p>Defaults to false.</p> </dd> 
<dt>SKIP</dt> 
<dd>Arrayref. E.g. [qw(name1 name2)] skip (do not write) sections of the Makefile. Caution! Do not use the SKIP attribute for the negligible speedup. It may seriously damage the resulting Makefile. Only use it if you really need it.</dd> 
<dt>TEST_REQUIRES</dt> 
<dd>Available in version 6.64 and above. <p>A hash of modules that are needed to test your module but not run or build it.</p> <p>This will go into the &quot;build_requires&quot; field of your <i>META.yml</i> and the &quot;test&quot; of the &quot;prereqs&quot; field of your <i>META.json</i>.</p> <p>The format is the same as PREREQ_PM.</p> </dd> 
<dt>TYPEMAPS</dt> 
<dd>Ref to array of typemap file names. Use this when the typemaps are in some directory other than the current directory or when they are not named <b>typemap</b>. The last typemap in the list takes precedence. A typemap in the current directory has highest precedence, even if it isn't listed in TYPEMAPS. The default system typemap has lowest precedence.</dd> 
<dt>VENDORPREFIX</dt> 
<dd>Like PERLPREFIX, but only for the vendor install locations. <p>Defaults to $Config{vendorprefixexp}.</p> <p>Overridable by PREFIX</p> </dd> 
<dt>VERBINST</dt> 
<dd>If true, make install will be verbose</dd> 
<dt>VERSION</dt> 
<dd>Your version number for distributing the package. This defaults to 0.1.</dd> 
<dt>VERSION_FROM</dt> 
<dd>Instead of specifying the VERSION in the Makefile.PL you can let MakeMaker parse a file to determine the version number. The parsing routine requires that the file named by VERSION_FROM contains one single line to compute the version number. The first line in the file that contains something like a $VERSION assignment or &quot;package Name VERSION&quot; will be used. The following lines will be parsed o.k.:  <pre>    # Good
    package Foo::Bar 1.23;                      # 1.23
    $VERSION   = '1.00';                        # 1.00
    *VERSION   = \'1.01';                       # 1.01
    ($VERSION) = q$Revision$ =~ /(\d+)/g;       # The digits in $Revision$
    $FOO::VERSION = '1.10';                     # 1.10
    *FOO::VERSION = \'1.11';                    # 1.11
    </pre> <p>but these will fail:</p>  <pre>    # Bad
    my $VERSION         = '1.01';
    local $VERSION      = '1.02';
    local $FOO::VERSION = '1.30';
    </pre> <p>(Putting &quot;my&quot; or &quot;local&quot; on the preceding line will work o.k.)</p> <p>&quot;Version strings&quot; are incompatible and should not be used.</p>  <pre>    # Bad
    $VERSION = 1.2.3;
    $VERSION = v1.2.3;
    </pre> <p>version objects are fine. As of MakeMaker 6.35 version.pm will be automatically loaded, but you must declare the dependency on version.pm. For compatibility with older MakeMaker you should load on the same line as $VERSION is declared.</p>  <pre>    # All on one line
    use version; our $VERSION = qv(1.2.3);
    </pre> <p>The file named in VERSION_FROM is not added as a dependency to Makefile. This is not really correct, but it would be a major pain during development to have to rewrite the Makefile for any smallish change in that file. If you want to make sure that the Makefile contains the correct VERSION macro after any change of the file, you would have to do something like</p>  <pre>    depend =&gt; { Makefile =&gt; '$(VERSION_FROM)' }
    </pre> <p>See attribute &quot;depend&quot; below.</p> </dd> 
<dt>VERSION_SYM</dt> 
<dd>A sanitized VERSION with . replaced by _. For places where . has special meaning (some filesystems, RCS labels, etc...)</dd> 
<dt>XS</dt> 
<dd>Hashref of .xs files. MakeMaker will default this. e.g.  <pre>  {'name_of_file.xs' =&gt; 'name_of_file.c'}
    </pre> <p>The .c files will automatically be included in the list of files deleted by a make clean.</p> </dd> 
<dt>XSBUILD</dt> 
<dd>Available in version 7.12 and above. <p>Hashref with options controlling the operation of &quot;XSMULTI&quot;:</p>  <pre>  {
    xs =&gt; {
        all =&gt; {
            # options applying to all .xs files for this distribution
        },
        'lib/Class/Name/File' =&gt; { # specifically for this file
            DEFINE =&gt; '-Dfunktastic', # defines for only this file
            INC =&gt; &quot;-I$funkyliblocation&quot;, # include flags for only this file
            # OBJECT =&gt; 'lib/Class/Name/File$(OBJ_EXT)', # default
            LDFROM =&gt; &quot;lib/Class/Name/File\$(OBJ_EXT) $otherfile\$(OBJ_EXT)&quot;, # what's linked
        },
    },
  }
    </pre> <p>Note &quot;xs&quot; is the file-extension. More possibilities may arise in the future. Note that object names are specified without their XS extension.</p> <p>&quot;LDFROM&quot; defaults to the same as &quot;OBJECT&quot;. &quot;OBJECT&quot; defaults to, for &quot;XSMULTI&quot;, just the XS filename with the extension replaced with the compiler-specific object-file extension.</p> <p>The distinction between &quot;OBJECT&quot; and &quot;LDFROM&quot;: &quot;OBJECT&quot; is the make target, so make will try to build it. However, &quot;LDFROM&quot; is what will actually be linked together to make the shared object or static library (SO/SL), so if you override it, make sure it includes what you want to make the final SO/SL, almost certainly including the XS basename with &quot;$(OBJ_EXT)&quot; appended.</p> </dd> 
<dt>XSMULTI</dt> 
<dd>Available in version 7.12 and above. <p>When this is set to 1, multiple XS files may be placed under <i>lib/</i> next to their corresponding &quot;*.pm&quot; files (this is essential for compiling with the correct &quot;VERSION&quot; values). This feature should be considered experimental, and details of it may change.</p> <p>This feature was inspired by, and small portions of code copied from, ExtUtils::MakeMaker::BigHelper. Hopefully this feature will render that module mainly obsolete.</p> </dd> 
<dt>XSOPT</dt> 
<dd>String of options to pass to xsubpp. This might include &quot;-C++&quot; or &quot;-extern&quot;. Do not include typemaps here; the TYPEMAP parameter exists for that purpose.</dd> 
<dt>XSPROTOARG</dt> 
<dd>May be set to &quot;-prototypes&quot;, &quot;-noprototypes&quot; or the empty string. The empty string is equivalent to the xsubpp default, or &quot;-noprototypes&quot;. See the xsubpp documentation for details. MakeMaker defaults to the empty string.</dd> 
<dt>XS_VERSION</dt> 
<dd>Your version number for the .xs file of this package. This defaults to the value of the VERSION attribute.</dd>
</dl> <h3>Additional lowercase attributes</h3>
<p>can be used to pass parameters to the methods which implement that part of the Makefile. Parameters are specified as a hash ref but are passed to the method as a hash.</p>
<dl> 
<dt>clean</dt> 
<dd> <pre>  {FILES =&gt; &quot;*.xyz foo&quot;}
    </pre> </dd> 
<dt>depend</dt> 
<dd> <pre>  {ANY_TARGET =&gt; ANY_DEPENDENCY, ...}
    </pre> <p>(ANY_TARGET must not be given a double-colon rule by MakeMaker.)</p> </dd> 
<dt>dist</dt> 
<dd> <pre>  {TARFLAGS =&gt; 'cvfF', COMPRESS =&gt; 'gzip', SUFFIX =&gt; '.gz',
  SHAR =&gt; 'shar -m', DIST_CP =&gt; 'ln', ZIP =&gt; '/bin/zip',
  ZIPFLAGS =&gt; '-rl', DIST_DEFAULT =&gt; 'private tardist' }
    </pre> <p>If you specify COMPRESS, then SUFFIX should also be altered, as it is needed to tell make the target file of the compression. Setting DIST_CP to ln can be useful, if you need to preserve the timestamps on your files. DIST_CP can take the values 'cp', which copies the file, 'ln', which links the file, and 'best' which copies symbolic links and links the rest. Default is 'best'.</p> </dd> 
<dt>dynamic_lib</dt> 
<dd> <pre>  {ARMAYBE =&gt; 'ar', OTHERLDFLAGS =&gt; '...', INST_DYNAMIC_DEP =&gt; '...'}
    </pre> </dd> 
<dt>linkext</dt> 
<dd> <pre>  {LINKTYPE =&gt; 'static', 'dynamic' or ''}
    </pre> <p>NB: Extensions that have nothing but *.pm files had to say</p>  <pre>  {LINKTYPE =&gt; ''}
    </pre> <p>with Pre-5.0 MakeMakers. Since version 5.00 of MakeMaker such a line can be deleted safely. MakeMaker recognizes when there's nothing to be linked.</p> </dd> 
<dt>macro</dt> 
<dd> <pre>  {ANY_MACRO =&gt; ANY_VALUE, ...}
    </pre> </dd> 
<dt>postamble</dt> 
<dd>Anything put here will be passed to <b>MY::postamble()</b> if you have one.</dd> 
<dt>realclean</dt> 
<dd> <pre>  {FILES =&gt; '$(INST_ARCHAUTODIR)/*.xyz'}
    </pre> </dd> 
<dt>test</dt> 
<dd>Specify the targets for testing.  <pre>  {TESTS =&gt; 't/*.t'}
    </pre> <p>&quot;RECURSIVE_TEST_FILES&quot; can be used to include all directories recursively under &quot;t&quot; that contain &quot;.t&quot; files. It will be ignored if you provide your own &quot;TESTS&quot; attribute, defaults to false.</p>  <pre>  {RECURSIVE_TEST_FILES=&gt;1}
    </pre> <p>This is supported since 6.76</p> </dd> 
<dt>tool_autosplit</dt> 
<dd> <pre>  {MAXLEN =&gt; 8}
    </pre> </dd>
</dl> <h3>Overriding MakeMaker Methods</h3>
<p>If you cannot achieve the desired Makefile behaviour by specifying attributes you may define private subroutines in the Makefile.PL. Each subroutine returns the text it wishes to have written to the Makefile. To override a section of the Makefile you can either say:</p>

<pre>        sub MY::c_o { &quot;new literal text&quot; }
</pre>
<p>or you can edit the default by saying something like:</p>

<pre>        package MY; # so that &quot;SUPER&quot; works right
        sub c_o {
            my $inherited = shift-&gt;SUPER::c_o(@_);
            $inherited =~ s/old text/new text/;
            $inherited;
        }
</pre>
<p>If you are running experiments with embedding perl as a library into other applications, you might find MakeMaker is not sufficient. You'd better have a look at ExtUtils::Embed which is a collection of utilities for embedding.</p>
<p>If you still need a different solution, try to develop another subroutine that fits your needs and submit the diffs to &quot;makemaker@perl.org&quot;</p>
<p>For a complete description of all MakeMaker methods see ExtUtils::MM_Unix.</p>
<p>Here is a simple example of how to add a new target to the generated Makefile:</p>

<pre>    sub MY::postamble {
        return &lt;&lt;'MAKE_FRAG';
    $(MYEXTLIB): sdbm/Makefile
            cd sdbm &amp;&amp; $(MAKE) all
    MAKE_FRAG
    }
</pre> <h3>The End Of Cargo Cult Programming</h3>
<p><b>WriteMakefile()</b> now does some basic sanity checks on its parameters to protect against typos and malformatted values. This means some things which happened to work in the past will now throw warnings and possibly produce internal errors.</p>
<p>Some of the most common mistakes:</p>
<dl> 
<dt>&quot;MAN3PODS =&gt; ' '&quot;</dt> 
<dd>This is commonly used to suppress the creation of man pages. MAN3PODS takes a hash ref not a string, but the above worked by accident in old versions of MakeMaker. <p>The correct code is &quot;MAN3PODS =&gt; { }&quot;.</p> </dd>
</dl> <h3>Hintsfile support</h3>
<p>MakeMaker.pm uses the architecture-specific information from Config.pm. In addition it evaluates architecture specific hints files in a &quot;hints/&quot; directory. The hints files are expected to be named like their counterparts in &quot;PERL_SRC/hints&quot;, but with an &quot;.pl&quot; file name extension (eg. &quot;next_3_2.pl&quot;). They are simply &quot;eval&quot;ed by MakeMaker within the <b>WriteMakefile()</b> subroutine, and can be used to execute commands as well as to include special variables. The rules which hintsfile is chosen are the same as in Configure.</p>
<p>The hintsfile is <b>eval()</b>ed immediately after the arguments given to WriteMakefile are stuffed into a hash reference $self but before this reference becomes blessed. So if you want to do the equivalent to override or create an attribute you would say something like</p>

<pre>    $self-&gt;{LIBS} = ['-ldbm -lucb -lc'];
</pre> <h3>Distribution Support</h3>
<p>For authors of extensions MakeMaker provides several Makefile targets. Most of the support comes from the ExtUtils::Manifest module, where additional documentation can be found.</p>
<dl> 
<dt>make distcheck</dt> 
<dd>reports which files are below the build directory but not in the MANIFEST file and vice versa. (See &quot;fullcheck&quot; in ExtUtils::Manifest for details)</dd> 
<dt>make skipcheck</dt> 
<dd>reports which files are skipped due to the entries in the &quot;MANIFEST.SKIP&quot; file (See &quot;skipcheck&quot; in ExtUtils::Manifest for details)</dd> 
<dt>make distclean</dt> 
<dd>does a realclean first and then the distcheck. Note that this is not needed to build a new distribution as long as you are sure that the MANIFEST file is ok.</dd> 
<dt>make veryclean</dt> 
<dd>does a realclean first and then removes backup files such as &quot;*~&quot;, &quot;*.bak&quot;, &quot;*.old&quot; and &quot;*.orig&quot;</dd> 
<dt>make manifest</dt> 
<dd>rewrites the MANIFEST file, adding all remaining files found (See &quot;mkmanifest&quot; in ExtUtils::Manifest for details)</dd> 
<dt>make distdir</dt> 
<dd>Copies all the files that are in the MANIFEST file to a newly created directory with the name &quot;$(DISTNAME)-$(VERSION)&quot;. If that directory exists, it will be removed first. <p>Additionally, it will create META.yml and META.json module meta-data file in the distdir and add this to the distdir's MANIFEST. You can shut this behavior off with the NO_META flag.</p> </dd> 
<dt>make disttest</dt> 
<dd>Makes a distdir first, and runs a &quot;perl Makefile.PL&quot;, a make, and a make test in that directory.</dd> 
<dt>make tardist</dt> 
<dd>First does a distdir. Then a command $(PREOP) which defaults to a null command, followed by $(TO_UNIX), which defaults to a null command under UNIX, and will convert files in distribution directory to UNIX format otherwise. Next it runs &quot;tar&quot; on that directory into a tarfile and deletes the directory. Finishes with a command $(POSTOP) which defaults to a null command.</dd> 
<dt>make dist</dt> 
<dd>Defaults to $(DIST_DEFAULT) which in turn defaults to tardist.</dd> 
<dt>make uutardist</dt> 
<dd>Runs a tardist first and uuencodes the tarfile.</dd> 
<dt>make shdist</dt> 
<dd>First does a distdir. Then a command $(PREOP) which defaults to a null command. Next it runs &quot;shar&quot; on that directory into a sharfile and deletes the intermediate directory again. Finishes with a command $(POSTOP) which defaults to a null command. Note: For shdist to work properly a &quot;shar&quot; program that can handle directories is mandatory.</dd> 
<dt>make zipdist</dt> 
<dd>First does a distdir. Then a command $(PREOP) which defaults to a null command. Runs &quot;$(ZIP) $(ZIPFLAGS)&quot; on that directory into a zipfile. Then deletes that directory. Finishes with a command $(POSTOP) which defaults to a null command.</dd> 
<dt>make ci</dt> 
<dd>Does a $(CI) and a $(RCS_LABEL) on all files in the MANIFEST file.</dd>
</dl>
<p>Customization of the dist targets can be done by specifying a hash reference to the dist attribute of the WriteMakefile call. The following parameters are recognized:</p>

<pre>    CI           ('ci -u')
    COMPRESS     ('gzip --best')
    POSTOP       ('@ :')
    PREOP        ('@ :')
    TO_UNIX      (depends on the system)
    RCS_LABEL    ('rcs -q -Nv$(VERSION_SYM):')
    SHAR         ('shar')
    SUFFIX       ('.gz')
    TAR          ('tar')
    TARFLAGS     ('cvf')
    ZIP          ('zip')
    ZIPFLAGS     ('-r')
</pre>
<p>An example:</p>

<pre>    WriteMakefile(
        ...other options...
        dist =&gt; {
            COMPRESS =&gt; &quot;bzip2&quot;,
            SUFFIX   =&gt; &quot;.bz2&quot;
        }
    );
</pre> <h3>Module Meta-Data (META and MYMETA)</h3>
<p>Long plaguing users of MakeMaker based modules has been the problem of getting basic information about the module out of the sources <i>without</i> running the <i>Makefile.PL</i> and doing a bunch of messy heuristics on the resulting <i>Makefile</i>. Over the years, it has become standard to keep this information in one or more CPAN Meta files distributed with each distribution.</p>
<p>The original format of CPAN Meta files was YAML and the corresponding file was called <i>META.yml</i>. In 2010, version 2 of the CPAN::Meta::Spec was released, which mandates JSON format for the metadata in order to overcome certain compatibility issues between YAML serializers and to avoid breaking older clients unable to handle a new version of the spec. The CPAN::Meta library is now standard for accessing old and new-style Meta files.</p>
<p>If CPAN::Meta is installed, MakeMaker will automatically generate <i>META.json</i> and <i>META.yml</i> files for you and add them to your <i>MANIFEST</i> as part of the 'distdir' target (and thus the 'dist' target). This is intended to seamlessly and rapidly populate CPAN with module meta-data. If you wish to shut this feature off, set the &quot;NO_META&quot; WriteMakefile() flag to true.</p>
<p>At the 2008 QA Hackathon in Oslo, Perl module toolchain maintainers agreed to use the CPAN Meta format to communicate post-configuration requirements between toolchain components. These files, <i>MYMETA.json</i> and <i>MYMETA.yml</i>, are generated when <i>Makefile.PL</i> generates a <i>Makefile</i> (if CPAN::Meta is installed). Clients like CPAN or CPANPLUS will read these files to see what prerequisites must be fulfilled before building or testing the distribution. If you wish to shut this feature off, set the &quot;NO_MYMETA&quot; WriteMakefile() flag to true.</p> <h3>Disabling an extension</h3>
<p>If some events detected in <i>Makefile.PL</i> imply that there is no way to create the Module, but this is a normal state of things, then you can create a <i>Makefile</i> which does nothing, but succeeds on all the &quot;usual&quot; build targets. To do so, use</p>

<pre>    use ExtUtils::MakeMaker qw(WriteEmptyMakefile);
    WriteEmptyMakefile();
</pre>
<p>instead of <b>WriteMakefile()</b>.</p>
<p>This may be useful if other modules expect this module to be <i>built</i> OK, as opposed to <i>work</i> OK (say, this system-dependent module builds in a subdirectory of some other distribution, or is listed as a dependency in a CPAN::Bundle, but the functionality is supported by different means on the current architecture).</p> <h3>Other Handy Functions</h3>
<dl> 
<dt>prompt</dt> 
<dd> <pre>    my $value = prompt($message);
    my $value = prompt($message, $default);
    </pre> <p>The prompt() function provides an easy way to request user input used to write a makefile. It displays the $message as a prompt for input. If a $default is provided it will be used as a default. The function returns the $value selected by the user.</p> <p>If prompt() detects that it is not running interactively and there is nothing on STDIN or if the PERL_MM_USE_DEFAULT environment variable is set to true, the $default will be used without prompting. This prevents automated processes from blocking on user input.</p> <p>If no $default is provided an empty string will be used instead.</p> </dd> 
<dt>os_unsupported</dt> 
<dd> <pre>  os_unsupported();
  os_unsupported if $^O eq 'MSWin32';
    </pre> <p>The os_unsupported() function provides a way to correctly exit your &quot;Makefile.PL&quot; before calling &quot;WriteMakefile&quot;. It is essentially a &quot;die&quot; with the message &quot;OS unsupported&quot;.</p> <p>This is supported since 7.26</p> </dd>
</dl> <h3>Supported versions of Perl</h3>
<p>Please note that while this module works on Perl 5.6, it is no longer being routinely tested on 5.6 - the earliest Perl version being routinely tested, and expressly supported, is 5.8.1. However, patches to repair any breakage on 5.6 are still being accepted.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>PERL_MM_OPT</dt> 
<dd>Command line options used by &quot;MakeMaker-&gt;new()&quot;, and thus by WriteMakefile(). The string is split as the shell would, and the result is processed before any actual command line arguments are processed.  <pre>  PERL_MM_OPT='CCFLAGS=&quot;-Wl,-rpath -Wl,/foo/bar/lib&quot; LIBS=&quot;-lwibble -lwobble&quot;'
    </pre> </dd> 
<dt>PERL_MM_USE_DEFAULT</dt> 
<dd>If set to a true value then MakeMaker's prompt function will always return the default without waiting for user input.</dd> 
<dt>PERL_CORE</dt> 
<dd>Same as the PERL_CORE parameter. The parameter overrides this.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Module::Build is a pure-Perl alternative to MakeMaker which does not rely on make or any other external utility. It may be easier to extend to suit your needs.</p>
<p>Module::Build::Tiny is a minimal pure-Perl alternative to MakeMaker that follows the Build.PL protocol of Module::Build but without its complexity and cruft, implementing only the installation of the module and leaving authoring to mbtiny or other authoring tools.</p>
<p>Module::Install is a (now discouraged) wrapper around MakeMaker which adds features not normally available.</p>
<p>ExtUtils::ModuleMaker and Module::Starter are both modules to help you setup your distribution.</p>
<p>CPAN::Meta and CPAN::Meta::Spec explain CPAN Meta files in detail.</p>
<p>File::ShareDir::Install makes it easy to install static, sometimes also referred to as 'shared' files. File::ShareDir helps accessing the shared files after installation. Test::File::ShareDir helps when writing tests to use the shared files both before and after installation.</p>
<p>Dist::Zilla is an authoring tool which allows great customization and extensibility of the author experience, relying on the existing install tools like ExtUtils::MakeMaker only for installation.</p>
<p>Dist::Milla is a Dist::Zilla bundle that greatly simplifies common usage.</p>
<p>Minilla is a minimal authoring tool that does the same things as Dist::Milla without the overhead of Dist::Zilla.</p> <h2>AUTHORS</h2>
<p>Andy Dougherty &quot;doughera@lafayette.edu&quot;, Andreas König &quot;andreas.koenig@mind.de&quot;, Tim Bunce &quot;timb@cpan.org&quot;. VMS support by Charles Bailey &quot;bailey@newman.upenn.edu&quot;. OS/2 support by Ilya Zakharevich &quot;ilya@math.ohio-state.edu&quot;.</p>
<p>Currently maintained by Michael G Schwern &quot;schwern@pobox.com&quot;</p>
<p>Send patches and ideas to &quot;makemaker@perl.org&quot;.</p>
<p>Send bug reports via http://rt.cpan.org/. Please send your generated Makefile along with your report.</p>
<p>For more up-to-date information, see &lt;https://metacpan.org/release/ExtUtils-MakeMaker&gt;.</p>
<p>Repository available at &lt;https://github.com/Perl-Toolchain-Gang/ExtUtils-MakeMaker&gt;.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
