---

title: "perlwin32(1)"
name: "perlwin32"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlwin32/"
description: "perlwin32 – Perl under Windows"
---

<p>perlwin32 – Perl under Windows</p> <h2>SYNOPSIS</h2>
<pre><code>These are instructions for building Perl under Windows 7 and later.</code></pre><h2>DESCRIPTION</h2>
<p>Before you start, you should glance through the README file found in the top-level directory to which the Perl distribution was extracted. Make sure you read and understand the terms under which this software is being distributed.</p>
<p>Also make sure you read &quot;BUGS AND CAVEATS&quot; below for the known limitations of this port.</p>
<p>The INSTALL file in the perl top-level has much information that is only relevant to people building Perl on Unix-like systems. In particular, you can safely ignore any information that talks about &quot;Configure&quot;.</p>
<p>You may also want to look at one other option for building a perl that will work on Windows: the README.cygwin file, which give a different set of rules to build a perl for Windows. This method will probably enable you to build a more Unix-compatible perl, but you will also need to download and use various other build-time and run-time support software described in that file.</p>
<p>This set of instructions is meant to describe a so-called &quot;native&quot; port of Perl to the Windows platform. This includes both 32-bit and 64-bit Windows operating systems. The resulting Perl requires no additional software to run (other than what came with your operating system). Currently, this port is capable of using one of the following compilers on the Intel x86 and x86_64 architectures:</p>

<pre>      Microsoft Visual C++    Visual C++ 2015 (version 14.0) or later
      Intel C++ Compiler      (experimental)
      Gcc by mingw.org        gcc version 3.4.5-5.3.0
      Gcc by mingw-w64.org    gcc version 4.4.3 or later
</pre>
<p>Note that the last two of these are actually competing projects both delivering complete gcc toolchain for MS Windows:</p>
<dl> 
<dt>&lt;https://osdn.net/projects/mingw/&gt;</dt> 
<dd>Delivers gcc toolchain building 32-bit executables (which can be used both 32 and 64 bit Windows platforms)</dd> 
<dt>&lt;https://mingw-w64.org&gt;</dt> 
<dd>Delivers gcc toolchain targeting both 64-bit Windows and 32-bit Windows platforms (despite the project name &quot;mingw-w64&quot; they are not only 64-bit oriented). They deliver the native gcc compilers and cross-compilers that are also supported by perl's makefile.</dd>
</dl>
<p>The Microsoft Visual C++ compilers are also now being given away free. They are available as &quot;Visual C++ 2015-2022 Community Edition&quot; and are the same compilers that ship with &quot;Visual C++ 2015-2022 Professional&quot;.</p>
<p>The MinGW64 compiler is available at &lt;https://mingw-w64.org&gt;. The latter is actually a cross-compiler targeting Win64. There's also a trimmed down compiler (no java, or gfortran) suitable for building perl available at: &lt;https://strawberryperl.com/package/kmx/64_gcctoolchain/&gt;</p>
<p>NOTE: If you're using a 32-bit compiler to build perl on a 64-bit Windows operating system, then you should set the WIN64 environment variable to &quot;undef&quot;. Also, the trimmed down compiler only passes tests when USE_ITHREADS *= define (as opposed to undef) and when the CFG *= Debug line is commented out.</p>
<p>This port fully supports MakeMaker (the set of modules that is used to build extensions to perl). Therefore, you should be able to build and install most extensions found in the CPAN sites. See &quot;Usage Hints for Perl on Windows&quot; below for general hints about this.</p> <h3>Setting Up Perl on Windows</h3>
<dl> 
<dt>Make</dt> 
<dd>You need a &quot;make&quot; program to build the sources. If you are using Visual C++, you can use nmake supplied with Visual C++. You may also use gmake instead of nmake. Builds using gcc need gmake. nmake is not supported for gcc builds. Parallel building is only supported with gmake, not nmake.</dd> 
<dt>Command Shell</dt> 
<dd>Use the default &quot;cmd&quot; shell that comes with Windows. Some versions of the popular 4DOS/NT shell have incompatibilities that may cause you trouble. If the build fails under that shell, try building again with the cmd shell. <p>Make sure the path to the build directory does not contain spaces. The build usually works in this circumstance, but some tests will fail.</p> </dd> 
<dt>Microsoft Visual C++</dt> 
<dd>The nmake that comes with Visual C++ will suffice for building. Visual C++ requires that certain things be set up in the console before Visual C++ will successfully run. To make a console box be able to run the C compiler, you will need to beforehand, run &quot;vcvarsall.bat x86&quot; to compile for x86-32 and for x86-64 &quot;vcvarsall.bat amd64&quot;. On a typical install of a Microsoft C++ compiler product, these batch files will already be in your &quot;PATH&quot; environment variable so you may just type them without an absolute path into your console. If you need to find the absolute path to the batch file, it is usually found somewhere like C:\Program Files (x86)\Microsoft Visual Studio 14.0\VC. With some newer Microsoft C products (released after ~2004), the installer will put a shortcut in the start menu to launch a new console window with the console already set up for your target architecture (x86-32 or x86-64 or IA64). With the newer compilers, you may also use the older batch files if you choose so.</dd> 
<dt>Microsoft Visual C++ 2015-2022 Community Edition</dt> 
<dd>These free versions of Visual C++ 2015-2022 Professional contain the same compilers and linkers that ship with the full versions, and also contain everything necessary to build Perl. <p>These packages can be downloaded from &lt;https://visualstudio.microsoft.com/&gt;.</p> <p>Install Visual C++ 2015-2022 Community, then setup your environment using, e.g.</p> <p><i>C:\Program Files\Microsoft Visual Studio 14.0\Common7\Tools\vsvars32.bat</i></p> <p>(assuming the default installation location was chosen).</p> <p>Perl should now build using the <i>win32/Makefile</i>. You will need to edit that file to set &quot;CCTYPE&quot; to one of &quot;MSVC140&quot;-&quot;MSVC143&quot; first.</p> </dd> 
<dt>Microsoft C++ Build Tools</dt> 
<dd>There's also a standalone (IDE-less) version of the build tools mentioned above containing the MSVC compiler available for download from &lt;https://visualstudio.microsoft.com/visual-cpp-build-tools/&gt;. <p>This is also referred to as <i>Build Tools for Visual Studio</i>.</p> </dd> 
<dt>GCC</dt> 
<dd>Perl can be compiled with gcc from MinGW (version 3.4.5 or later) or from MinGW64 (version 4.4.3 or later). It can be downloaded here: <p>&lt;https://osdn.net/projects/mingw/&gt; &lt;https://www.mingw-w64.org/&gt;</p> <p>You also need gmake. Usually it comes with MinGW but its executable may have a different name, such as mingw32-make.exe.</p> <p>Note that the MinGW build currently fails with version 6.3.0 or later.</p> <p>Note also that the C++ mode build currently fails with MinGW 3.4.5 and 4.7.2 or later, and with MinGW64 64-bit 6.3.0 or later.</p> </dd> 
<dt>Intel C++ Compiler</dt> 
<dd>Experimental support for using Intel C++ Compiler has been added. Edit <i>win32/Makefile</i> and pick the correct &quot;CCTYPE&quot; for the Visual C that Intel C was installed into. Also uncomment &quot;__ICC&quot; to enable Intel C on Visual C support. To set up the build environment, from the Start Menu run IA-32 Visual Studio 20__ mode or Intel 64 Visual Studio 20__ mode as appropriate. Then run &quot;nmake&quot; as usual in that prompt box. <p>Only Intel C++ Compiler v12.1 has been tested. Other versions probably will work. Using Intel C++ Compiler instead of Visual C has the benefit of C99 compatibility which is needed by some CPAN XS modules, while maintaining compatibility with Visual C object code and Visual C debugging infrastructure unlike GCC.</p> </dd>
</dl> <h3>Building</h3>
<ul> <li>Make sure you are in the <i>win32</i> subdirectory under the perl toplevel. This directory contains a <i>Makefile</i> that will work with versions of &quot;nmake&quot; that come with Visual C++, and a GNU make <i>GNUmakefile</i> that will work for all supported compilers. The defaults in the &quot;gmake&quot; makefile are set up to build with MinGW/gcc.</li> <li>Edit the <i>GNUmakefile</i> (or <i>Makefile</i>, if you're using <i>nmake</i>) and change the values of <i>INST_DRV</i> and &quot;INST_TOP&quot;. You can also enable various build flags. These are explained in the makefiles. <p>Note that it is generally not a good idea to try to build a &quot;perl&quot; with &quot;INST_DRV&quot; and &quot;INST_TOP&quot; set to a path that already exists from a previous build. In particular, this may cause problems with the <i>lib/ExtUtils/t/Embed.t</i> test, which attempts to build a test program and may end up building against the installed &quot;perl&quot;'s <i>lib/CORE</i> directory rather than the one being tested.</p> <p>You will have to make sure that &quot;CCTYPE&quot; is set correctly and that &quot;CCHOME&quot; points to wherever you installed your compiler. For GCC this should be the directory that contains the <i>bin</i>, <i>include</i> and <i>lib</i> directories.</p> <p>If building with the cross-compiler provided by mingw-w64.org you'll need to uncomment the line that sets &quot;GCCCROSS&quot; in the <i>GNUmakefile</i>. Do this only if it's the cross-compiler, ie. only if the <i>bin</i> folder doesn't contain a <i>gcc.exe</i>. (The cross-compiler does not provide a <i>gcc.exe</i>, <i>g++.exe</i>, <i>ar.exe</i>, etc. Instead, all of these executables are prefixed with &quot;x86_64-w64-mingw32-&quot;.)</p> <p>The default value for &quot;CCHOME&quot; in the makefiles for Visual C++ may not be correct for some versions. Make sure the default exists and is valid.</p> <p>If you want build some core extensions statically into &quot;perl&quot;'s DLL, specify them in the &quot;STATIC_EXT&quot; macro.</p> <p>Be sure to read the instructions near the top of the makefiles carefully.</p> </li> <li>Type &quot;gmake&quot; (or &quot;nmake&quot; if you are using that version of &quot;make&quot;). <p>This should build everything. Specifically, it will create <i>perl.exe</i>, <i>perl542.dll</i> at the perl toplevel, and various other extension DLL's under the <i>lib\auto</i> directory. If the build fails for any reason, make sure you have done the previous steps correctly.</p> <p>To try &quot;gmake&quot;'s parallel mode, type &quot;gmake -j2&quot; where 2 is the maximum number of parallel jobs you want to run. A number of things in the build process will run in parallel, but there are serialization points where you will see just 1 CPU maxed out. This is normal.</p> <p>If you are advanced enough with building C code, here is a suggestion to speed up building &quot;perl&quot;, and the later &quot;make test&quot;. Try to keep your &quot;PATH&quot; environment variable with the least number of folders possible (remember to keep your C compiler's folders there). <i>C:\WINDOWS\system32</i> or <i>C:\WINNT\system32</i> depending on your OS version should be first folder in &quot;PATH&quot;, since &quot;cmd.exe&quot; is the most commonly launched program during the build and later testing.</p> </li>
</ul> <h3>Testing Perl on Windows</h3>
<p>Type &quot;gmake test&quot; (or &quot;nmake test&quot;). This will run most of the tests from the testsuite (many tests will be skipped).</p>
<p>There should be no test failures.</p>
<p>If you build with Visual C++ 2015 or later then <i>ext/XS-APItest/t/locale.t</i> may crash (after all its tests have passed). This is due to a regression in the Universal CRT introduced in the Windows 10 April 2018 Update, and will be fixed in the May 2019 Update, as explained here: &lt;https://developercommunity.visualstudio.com/content/problem/519486/setlocalelc-numeric-iso-latin-16-fails-then-succee.html&gt;.</p>
<p>If you build with certain versions (e.g. 4.8.1) of gcc from mingw then <i>ext/POSIX/t/time.t</i> may fail test 17 due to a known bug in those gcc builds: see &lt;https://sourceforge.net/p/mingw/bugs/2152/&gt;.</p>
<p>Some test failures may occur if you use a command shell other than the native &quot;cmd.exe&quot;, or if you are building from a path that contains spaces. So don't do that.</p>
<p>If you are running the tests from a emacs shell window, you may see failures in op/stat.t. Run &quot;gmake test-notty&quot; in that case.</p>
<p>Furthermore, you should make sure that during &quot;make test&quot; you do not have any GNU tool packages in your path: some toolkits like Unixutils include some tools (&quot;type&quot; for instance) which override the Windows ones and makes tests fail. Remove them from your path while testing to avoid these errors.</p>
<p>To see the output of specific failing tests run the harness from the t directory:</p>

<pre>  # assuming you're starting from the win32 directory
  cd ..\win32
  .\perl harness &lt;list of tests&gt;
</pre>
<p>Please report any other failures as described under &quot;BUGS AND CAVEATS&quot;.</p> <h3>Installation of Perl on Windows</h3>
<p>Type &quot;gmake install&quot; (&quot;nmake install&quot;). This will put the newly built perl and the libraries under whatever &quot;INST_TOP&quot; points to in the Makefile. It will also install the pod documentation under &quot;$INST_TOP\$INST_VER\lib\pod&quot; and HTML versions of the same under &quot;$INST_TOP\$INST_VER\lib\pod\html&quot;.</p>
<p>To use the Perl you just installed you will need to add a new entry to your PATH environment variable: &quot;$INST_TOP\bin&quot;, e.g.</p>

<pre>    set PATH=c:\perl\bin;%PATH%
</pre>
<p>If you opted to uncomment &quot;INST_VER&quot; and &quot;INST_ARCH&quot; in the makefile then the installation structure is a little more complicated and you will need to add two new PATH components instead: &quot;$INST_TOP\$INST_VER\bin&quot; and &quot;$INST_TOP\$INST_VER\bin\$ARCHNAME&quot;, e.g.</p>

<pre>    set PATH=c:\perl\5.6.0\bin;c:\perl\5.6.0\bin\MSWin32-x86;%PATH%
</pre> <h3>Usage Hints for Perl on Windows</h3>
<dl> 
<dt>Environment Variables</dt> 
<dd>The installation paths that you set during the build get compiled into perl, so you don't have to do anything additional to start using that perl (except add its location to your PATH variable). <p>If you put extensions in unusual places, you can set PERL5LIB to a list of paths separated by semicolons where you want perl to look for libraries. Look for descriptions of other environment variables you can set in perlrun.</p> <p>You can also control the shell that perl uses to run <b>system()</b> and backtick commands via PERL5SHELL. See perlrun.</p> <p>Perl does not depend on the registry, but it can look up certain default values if you choose to put them there unless disabled at build time with USE_NO_REGISTRY. On Perl process start Perl checks if &quot;HKEY_CURRENT_USER\Software\Perl&quot; and &quot;HKEY_LOCAL_MACHINE\Software\Perl&quot; exist. If the keys exists, they will be checked for remainder of the Perl process's run life for certain entries. Entries in &quot;HKEY_CURRENT_USER\Software\Perl&quot; override entries in &quot;HKEY_LOCAL_MACHINE\Software\Perl&quot;. One or more of the following entries (of type REG_SZ or REG_EXPAND_SZ) may be set in the keys:</p>  <pre> lib-$]        version-specific standard library path to add to @INC
 lib           standard library path to add to @INC
 sitelib-$]    version-specific site library path to add to @INC
 sitelib       site library path to add to @INC
 vendorlib-$]  version-specific vendor library path to add to @INC
 vendorlib     vendor library path to add to @INC
 PERL*         fallback for all %ENV lookups that begin with &quot;PERL&quot;
    </pre> <p>Note the $] in the above is not literal. Substitute whatever version of perl you want to honor that entry, e.g. 5.6.0. Paths must be separated with semicolons, as usual on Windows.</p> </dd> 
<dt>File Globbing</dt> 
<dd>By default, perl handles file globbing using the File::Glob extension, which provides portable globbing. <p>If you want perl to use globbing that emulates the quirks of DOS filename conventions, you might want to consider using File::DosGlob to override the internal <b>glob()</b> implementation. See File::DosGlob for details.</p> </dd> 
<dt>Using perl from the command line</dt> 
<dd>If you are accustomed to using perl from various command-line shells found in UNIX environments, you will be less than pleased with what Windows offers by way of a command shell. <p>The crucial thing to understand about the Windows environment is that the command line you type in is processed twice before Perl sees it. First, your command shell (usually CMD.EXE) preprocesses the command line, to handle redirection, environment variable expansion, and location of the executable to run. Then, the perl executable splits the remaining command line into individual arguments, using the C runtime library upon which Perl was built.</p> <p>It is particularly important to note that neither the shell nor the C runtime do any wildcard expansions of command-line arguments (so wildcards need not be quoted). Also, the quoting behaviours of the shell and the C runtime are rudimentary at best (and may, if you are using a non-standard shell, be inconsistent). The only (useful) quote character is the double quote (&quot;). It can be used to protect spaces and other special characters in arguments.</p> <p>The Windows documentation describes the shell parsing rules here: &lt;https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/cmd&gt; and the C runtime parsing rules here: &lt;https://msdn.microsoft.com/en-us/library/17w5ykft%28v=VS.100%29.aspx&gt;.</p> <p>Here are some further observations based on experiments: The C runtime breaks arguments at spaces and passes them to programs in argc/argv. Double quotes can be used to prevent arguments with spaces in them from being split up. You can put a double quote in an argument by escaping it with a backslash and enclosing the whole argument within double quotes. The backslash and the pair of double quotes surrounding the argument will be stripped by the C runtime.</p> <p>The file redirection characters &quot;&lt;&quot;, &quot;&gt;&quot;, and &quot;|&quot; can be quoted by double quotes (although there are suggestions that this may not always be true). Single quotes are not treated as quotes by the shell or the C runtime, they don't get stripped by the shell (just to make this type of quoting completely useless). The caret &quot;^&quot; has also been observed to behave as a quoting character, but this appears to be a shell feature, and the caret is not stripped from the command line, so Perl still sees it (and the C runtime phase does not treat the caret as a quote character).</p> <p>Here are some examples of usage of the &quot;cmd&quot; shell:</p> <p>This prints two doublequotes:</p>  <pre>    perl -e &quot;print '\&quot;\&quot;' &quot;
    </pre> <p>This does the same:</p>  <pre>    perl -e &quot;print \&quot;\\\&quot;\\\&quot;\&quot; &quot;
    </pre> <p>This prints &quot;bar&quot; and writes &quot;foo&quot; to the file &quot;blurch&quot;:</p>  <pre>    perl -e &quot;print 'foo'; print STDERR 'bar'&quot; &gt; blurch
    </pre> <p>This prints &quot;foo&quot; (&quot;bar&quot; disappears into nowhereland):</p>  <pre>    perl -e &quot;print 'foo'; print STDERR 'bar'&quot; 2&gt; nul
    </pre> <p>This prints &quot;bar&quot; and writes &quot;foo&quot; into the file &quot;blurch&quot;:</p>  <pre>    perl -e &quot;print 'foo'; print STDERR 'bar'&quot; 1&gt; blurch
    </pre> <p>This pipes &quot;foo&quot; to the &quot;less&quot; pager and prints &quot;bar&quot; on the console:</p>  <pre>    perl -e &quot;print 'foo'; print STDERR 'bar'&quot; | less
    </pre> <p>This pipes &quot;foo\nbar\n&quot; to the less pager:</p>  <pre>    perl -le &quot;print 'foo'; print STDERR 'bar'&quot; 2&gt;&amp;1 | less
    </pre> <p>This pipes &quot;foo&quot; to the pager and writes &quot;bar&quot; in the file &quot;blurch&quot;:</p>  <pre>    perl -e &quot;print 'foo'; print STDERR 'bar'&quot; 2&gt; blurch | less
    </pre> <p>Discovering the usefulness of the &quot;command.com&quot; shell on Windows 9x is left as an exercise to the reader :)</p> <p>One particularly pernicious problem with the 4NT command shell for Windows is that it (nearly) always treats a % character as indicating that environment variable expansion is needed. Under this shell, it is therefore important to always double any % characters which you want Perl to see (for example, for hash variables), even when they are quoted.</p> </dd> 
<dt>Building Extensions</dt> 
<dd>The Comprehensive Perl Archive Network (CPAN) offers a wealth of extensions, some of which require a C compiler to build. Look in &lt;https://www.cpan.org/&gt; for more information on CPAN. <p>Note that not all of the extensions available from CPAN may work in the Windows environment; you should check the information at &lt;https://www.cpantesters.org/&gt; before investing too much effort into porting modules that don't readily build.</p> <p>Most extensions (whether they require a C compiler or not) can be built, tested and installed with the standard mantra:</p>  <pre>    perl Makefile.PL
    $MAKE
    $MAKE test
    $MAKE install
    </pre> <p>where $MAKE is whatever 'make' program you have configured perl to use. Use &quot;perl -V:make&quot; to find out what this is. Some extensions may not provide a testsuite (so &quot;$MAKE test&quot; may not do anything or fail), but most serious ones do.</p> <p>It is important that you use a supported 'make' program, and ensure Config.pm knows about it.</p> <p>Note that MakeMaker actually emits makefiles with different syntax depending on what 'make' it thinks you are using. Therefore, it is important that one of the following values appears in Config.pm:</p>  <pre>    make='nmake'        # MakeMaker emits nmake syntax
    any other value     # MakeMaker emits generic make syntax
                        #   (e.g., GNU make, or Perl make)
    </pre> <p>If the value doesn't match the 'make' program you want to use, edit Config.pm to fix it.</p> <p>If a module implements XSUBs, you will need one of the supported C compilers. You must make sure you have set up the environment for the compiler for command-line compilation before running &quot;perl Makefile.PL&quot; or any invocation of make.</p> <p>If a module does not build for some reason, look carefully for why it failed, and report problems to the module author. If it looks like the extension building support is at fault, report that with full details of how the build failed using the GitHub issue tracker at &lt;https://github.com/Perl/perl5/issues&gt;.</p> </dd> 
<dt>Command-line Wildcard Expansion</dt> 
<dd>The default command shells on DOS descendant operating systems (such as they are) usually do not expand wildcard arguments supplied to programs. They consider it the application's job to handle that. This is commonly achieved by linking the application (in our case, perl) with startup code that the C runtime libraries usually provide. However, doing that results in incompatible perl versions (since the behavior of the argv expansion code differs depending on the compiler, and it is even buggy on some compilers). Besides, it may be a source of frustration if you use such a perl binary with an alternate shell that *does* expand wildcards. <p>Instead, the following solution works rather well. The nice things about it are 1) you can start using it right away; 2) it is more powerful, because it will do the right thing with a pattern like */*/*.c; 3) you can decide whether you do/don't want to use it; and 4) you can extend the method to add any customizations (or even entirely different kinds of wildcard expansion).</p>  <pre> C:\&gt; copy con c:\perl\lib\Wild.pm
 # Wild.pm - emulate shell @ARGV expansion on shells that don't
 use File::DosGlob;
 @ARGV = map {
              my @g = File::DosGlob::glob($_) if /[*?]/;
              @g ? @g : $_;
            } @ARGV;
 1;
 ^Z
 C:\&gt; set PERL5OPT=-MWild
 C:\&gt; perl -le &quot;for (@ARGV) { print }&quot; */*/perl*.c
 p4view/perl/perl.c
 p4view/perl/perlio.c
 p4view/perl/perly.c
 perl5.005/win32/perlglob.c
 perl5.005/win32/perllib.c
 perl5.005/win32/perlglob.c
 perl5.005/win32/perllib.c
 perl5.005/win32/perlglob.c
 perl5.005/win32/perllib.c
    </pre> <p>Note there are two distinct steps there: 1) You'll have to create Wild.pm and put it in your perl lib directory. 2) You'll need to set the PERL5OPT environment variable. If you want argv expansion to be the default, just set PERL5OPT in your default startup environment.</p> <p>If you are using the Visual C compiler, you can get the C runtime's command line wildcard expansion built into perl binary. The resulting binary will always expand unquoted command lines, which may not be what you want if you use a shell that does that for you. The expansion done is also somewhat less powerful than the approach suggested above.</p> </dd> 
<dt>Notes on 64-bit Windows</dt> 
<dd>Windows .NET Server supports the LLP64 data model on the Intel Itanium architecture. <p>The LLP64 data model is different from the LP64 data model that is the norm on 64-bit Unix platforms. In the former, &quot;int&quot; and &quot;long&quot; are both 32-bit data types, while pointers are 64 bits wide. In addition, there is a separate 64-bit wide integral type, &quot;__int64&quot;. In contrast, the LP64 data model that is pervasive on Unix platforms provides &quot;int&quot; as the 32-bit type, while both the &quot;long&quot; type and pointers are of 64-bit precision. Note that both models provide for 64-bits of addressability.</p> <p>64-bit Windows running on Itanium is capable of running 32-bit x86 binaries transparently. This means that you could use a 32-bit build of Perl on a 64-bit system. Given this, why would one want to build a 64-bit build of Perl? Here are some reasons why you would bother:</p> </dd>
</dl> <ul> <li>A 64-bit native application will run much more efficiently on Itanium hardware.</li> <li>There is no 2GB limit on process size.</li> <li>Perl automatically provides large file support when built under 64-bit Windows.</li> <li>Embedding Perl inside a 64-bit application.</li>
</ul>  <h3>Running Perl Scripts</h3>
<p>Perl scripts on UNIX use the &quot;#!&quot; (a.k.a &quot;shebang&quot;) line to indicate to the OS that it should execute the file using perl. Windows has no comparable means to indicate arbitrary files are executables.</p>
<p>Instead, all available methods to execute plain text files on Windows rely on the file &quot;extension&quot;. There are three methods to use this to execute perl scripts:</p>
<dl> 
<dt>1.</dt> 
<dd>There is a facility called &quot;file extension associations&quot;. This can be manipulated via the two commands &quot;assoc&quot; and &quot;ftype&quot; that come standard with Windows. Type &quot;ftype /?&quot; for a complete example of how to set this up for perl scripts (Say what? You thought Windows wasn't perl-ready? :).</dd> 
<dt>2.</dt> 
<dd>Since file associations don't work everywhere, and there are reportedly bugs with file associations where it does work, the old method of wrapping the perl script to make it look like a regular batch file to the OS, may be used. The install process makes available the &quot;pl2bat.bat&quot; script which can be used to wrap perl scripts into batch files. For example:  <pre>        pl2bat foo.pl
    </pre> <p>will create the file &quot;FOO.BAT&quot;. Note &quot;pl2bat&quot; strips any .pl suffix and adds a .bat suffix to the generated file.</p> <p>If you use the 4DOS/NT or similar command shell, note that &quot;pl2bat&quot; uses the &quot;%*&quot; variable in the generated batch file to refer to all the command line arguments, so you may need to make sure that construct works in batch files. As of this writing, 4DOS/NT users will need a &quot;ParameterChar = *&quot; statement in their 4NT.INI file or will need to execute &quot;setdos /p*&quot; in the 4DOS/NT startup file to enable this to work.</p> </dd> 
<dt>3.</dt> 
<dd>Using &quot;pl2bat&quot; has a few problems: the file name gets changed, so scripts that rely on $0 to find what they must do may not run properly; running &quot;pl2bat&quot; replicates the contents of the original script, and so this process can be maintenance intensive if the originals get updated often. A different approach that avoids both problems is possible. <p>A script called &quot;runperl.bat&quot; is available that can be copied to any filename (along with the .bat suffix). For example, if you call it &quot;foo.bat&quot;, it will run the file &quot;foo&quot; when it is executed. Since you can run batch files on Windows platforms simply by typing the name (without the extension), this effectively runs the file &quot;foo&quot;, when you type either &quot;foo&quot; or &quot;foo.bat&quot;. With this method, &quot;foo.bat&quot; can even be in a different location than the file &quot;foo&quot;, as long as &quot;foo&quot; is available somewhere on the PATH. If your scripts are on a filesystem that allows symbolic links, you can even avoid copying &quot;runperl.bat&quot;.</p> <p>Here's a diversion: copy &quot;runperl.bat&quot; to &quot;runperl&quot;, and type &quot;runperl&quot;. Explain the observed behavior, or lack thereof. :) Hint: .gnidnats llits er'uoy fi ,&quot;lrepnur&quot; eteled :tniH</p> </dd>
</dl> <h3>Miscellaneous Things</h3>
<p>A full set of HTML documentation is installed, so you should be able to use it if you have a web browser installed on your system.</p>
<p>&quot;perldoc&quot; is also a useful tool for browsing information contained in the documentation, especially in conjunction with a pager like &quot;less&quot; (recent versions of which have Windows support). You may have to set the PAGER environment variable to use a specific pager. &quot;perldoc -f foo&quot; will print information about the perl operator &quot;foo&quot;.</p>
<p>One common mistake when using this port with a GUI library like &quot;Tk&quot; is assuming that Perl's normal behavior of opening a command-line window will go away. This isn't the case. If you want to start a copy of &quot;perl&quot; without opening a command-line window, use the &quot;wperl&quot; executable built during the installation process. Usage is exactly the same as normal &quot;perl&quot; on Windows, except that options like &quot;-h&quot; don't work (since they need a command-line window to print to).</p>
<p>If you find bugs in perl, you can report them to &lt;https://github.com/Perl/perl5/issues&gt;.</p> <h2>BUGS AND CAVEATS</h2>
<p>Norton AntiVirus interferes with the build process, particularly if set to &quot;AutoProtect, All Files, when Opened&quot;. Unlike large applications the perl build process opens and modifies a lot of files. Having the AntiVirus scan each and every one slows build the process significantly. Worse, with PERLIO=stdio the build process fails with peculiar messages as the virus checker interacts badly with miniperl.exe writing configure files (it seems to either catch file part written and treat it as suspicious, or virus checker may have it &quot;locked&quot; in a way which inhibits miniperl updating it). The build does complete with</p>

<pre>   set PERLIO=perlio
</pre>
<p>but that may be just luck. Other AntiVirus software may have similar issues.</p>
<p>A git GUI shell extension for Windows such as TortoiseGit will cause the build and later &quot;make test&quot; to run much slower since every file is checked for its git status as soon as it is created and/or modified. TortoiseGit doesn't cause any test failures or build problems unlike the antivirus software described above, but it does cause similar slowness. It is suggested to use Task Manager to look for background processes which use high CPU amounts during the building process.</p>
<p>Some of the built-in functions do not act exactly as documented in perlfunc, and a few are not implemented at all. To avoid surprises, particularly if you have had prior exposure to Perl in other operating environments or if you intend to write code that will be portable to other environments, see perlport for a reasonably definitive list of these differences.</p>
<p>Not all extensions available from CPAN may build or work properly in the Windows environment. See &quot;Building Extensions&quot;.</p>
<p>Most socket() related calls are supported, but they may not behave as on Unix platforms. See perlport for the full list.</p>
<p>Signal handling may not behave as on Unix platforms (where it doesn't exactly &quot;behave&quot;, either :). For instance, calling die() or exit() from signal handlers will cause an exception, since most implementations of signal() on Windows are severely crippled. Thus, signals may work only for simple things like setting a flag variable in the handler. Using signals under this port should currently be considered unsupported.</p>
<p>Please report detailed descriptions of any problems and solutions that you may find at &lt;&lt;https://github.com/Perl/perl5/issues&gt;&gt;, along with the output produced by &quot;perl -V&quot;.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>The use of a camel with the topic of Perl is a trademark of O'Reilly and Associates, Inc. Used with permission.</p> <h2>AUTHORS</h2>
<dl> 
<dt>Gary Ng &lt;71564.1743@CompuServe.COM&gt;</dt> 
 
<dt>Gurusamy Sarathy &lt;gsar@activestate.com&gt;</dt> 
 
<dt>Nick Ing-Simmons &lt;nick@ing-simmons.net&gt;</dt> 
 
<dt>Jan Dubois &lt;jand@activestate.com&gt;</dt> 
 
<dt>Steve Hay &lt;steve.m.hay@googlemail.com&gt;</dt> 

</dl>
<p>This document is maintained by Jan Dubois.</p> <h2>SEE ALSO</h2>
<p>perl</p> <h2>HISTORY</h2>
<p>This port was originally contributed by Gary Ng around 5.003_24, and borrowed from the Hip Communications port that was available at the time. Various people have made numerous and sundry hacks since then.</p>
<p>GCC/mingw32 support was added in 5.005 (Nick Ing-Simmons).</p>
<p>Support for PERL_OBJECT was added in 5.005 (ActiveState Tool Corp).</p>
<p>Support for <b>fork()</b> emulation was added in 5.6 (ActiveState Tool Corp).</p>
<p>Win9x support was added in 5.6 (Benjamin Stuhl).</p>
<p>Support for 64-bit Windows added in 5.8 (ActiveState Corp).</p>
<p>Last updated: 06 October 2021</p>
