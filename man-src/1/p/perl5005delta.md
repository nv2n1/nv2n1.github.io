---

title: "perl5005delta(1)"
name: "perl5005delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5005delta/"
description: "perl5005delta – what's new for perl5.005"
---

<p>perl5005delta – what's new for perl5.005</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.004 release and this one.</p> <h2>About the new versioning system</h2>
<p>Perl is now developed on two tracks: a maintenance track that makes small, safe updates to released production versions with emphasis on compatibility; and a development track that pursues more aggressive evolution. Maintenance releases (which should be considered production quality) have subversion numbers that run from 1 to 49, and development releases (which should be considered &quot;alpha&quot; quality) run from 50 to 99.</p>
<p>Perl 5.005 is the combined product of the new dual-track development scheme.</p> <h2>Incompatible Changes</h2> <h3>WARNING: This version is not binary compatible with Perl 5.004</h3>
<p>Starting with Perl 5.004_50 there were many deep and far-reaching changes to the language internals. If you have dynamically loaded extensions that you built under perl 5.003 or 5.004, you can continue to use them with 5.004, but you will need to rebuild and reinstall those extensions to use them 5.005. See <i>INSTALL</i> for detailed instructions on how to upgrade.</p> <h3>Default installation structure has changed</h3>
<p>The new Configure defaults are designed to allow a smooth upgrade from 5.004 to 5.005, but you should read <i>INSTALL</i> for a detailed discussion of the changes in order to adapt them to your system.</p> <h3>Perl Source Compatibility</h3>
<p>When none of the experimental features are enabled, there should be very few user-visible Perl source compatibility issues.</p>
<p>If threads are enabled, then some caveats apply. @_ and $_ become lexical variables. The effect of this should be largely transparent to the user, but there are some boundary conditions under which user will need to be aware of the issues. For example, local(@_) results in a &quot;Can't localize lexical variable @_ ...&quot; message. This may be enabled in a future version.</p>
<p>Some new keywords have been introduced. These are generally expected to have very little impact on compatibility. See &quot;New &quot;INIT&quot; keyword&quot;, &quot;New &quot;lock&quot; keyword&quot;, and &quot;New &quot;qr//&quot; operator&quot;.</p>
<p>Certain barewords are now reserved. Use of these will provoke a warning if you have asked for them with the &quot;-w&quot; switch. See &quot;&quot;our&quot; is now a reserved word&quot;.</p> <h3>C Source Compatibility</h3>
<p>There have been a large number of changes in the internals to support the new features in this release.</p>
<ul> <li>Core sources now require ANSI C compiler <p>An ANSI C compiler is now <b>required</b> to build perl. See <i>INSTALL</i>.</p> </li> <li>All Perl global variables must now be referenced with an explicit prefix <p>All Perl global variables that are visible for use by extensions now have a &quot;PL_&quot; prefix. New extensions should &quot;not&quot; refer to perl globals by their unqualified names. To preserve sanity, we provide limited backward compatibility for globals that are being widely used like &quot;sv_undef&quot; and &quot;na&quot; (which should now be written as &quot;PL_sv_undef&quot;, &quot;PL_na&quot; etc.)</p> <p>If you find that your XS extension does not compile anymore because a perl global is not visible, try adding a &quot;PL_&quot; prefix to the global and rebuild.</p> <p>It is strongly recommended that all functions in the Perl API that don't begin with &quot;perl&quot; be referenced with a &quot;Perl_&quot; prefix. The bare function names without the &quot;Perl_&quot; prefix are supported with macros, but this support may cease in a future release.</p> <p>See perlapi.</p> </li> <li>Enabling threads has source compatibility issues <p>Perl built with threading enabled requires extensions to use the new &quot;dTHR&quot; macro to initialize the handle to access per-thread data. If you see a compiler error that talks about the variable &quot;thr&quot; not being declared (when building a module that has XS code), you need to add &quot;dTHR;&quot; at the beginning of the block that elicited the error.</p> <p>The API function &quot;perl_get_sv(&quot;@&quot;,GV_ADD)&quot; should be used instead of directly accessing perl globals as GvSV(errgv). The API call is backward compatible with existing perls and provides source compatibility with threading is enabled.</p> <p>See &quot;C Source Compatibility&quot; for more information.</p> </li>
</ul> <h3>Binary Compatibility</h3>
<p>This version is NOT binary compatible with older versions. All extensions will need to be recompiled. Further binaries built with threads enabled are incompatible with binaries built without. This should largely be transparent to the user, as all binary incompatible configurations have their own unique architecture name, and extension binaries get installed at unique locations. This allows coexistence of several configurations in the same directory hierarchy. See <i>INSTALL</i>.</p> <h3>Security fixes may affect compatibility</h3>
<p>A few taint leaks and taint omissions have been corrected. This may lead to &quot;failure&quot; of scripts that used to work with older versions. Compiling with -DINCOMPLETE_TAINTS provides a perl with minimal amounts of changes to the tainting behavior. But note that the resulting perl will have known insecurities.</p>
<p>Oneliners with the &quot;-e&quot; switch do not create temporary files anymore.</p> <h3>Relaxed new mandatory warnings introduced in 5.004</h3>
<p>Many new warnings that were introduced in 5.004 have been made optional. Some of these warnings are still present, but perl's new features make them less often a problem. See &quot;New Diagnostics&quot;.</p> <h3>Licensing</h3>
<p>Perl has a new Social Contract for contributors. See <i>Porting/Contract</i>.</p>
<p>The license included in much of the Perl documentation has changed. Most of the Perl documentation was previously under the implicit GNU General Public License or the Artistic License (at the user's choice). Now much of the documentation unambiguously states the terms under which it may be distributed. Those terms are in general much less restrictive than the GNU GPL. See perl and the individual perl manpages listed therein.</p> <h2>Core Changes</h2> <h3>Threads</h3>
<p>WARNING: Threading is considered an <b>experimental</b> feature. Details of the implementation may change without notice. There are known limitations and some bugs. These are expected to be fixed in future versions.</p>
<p>See <i>README.threads</i>.</p> <h3>Compiler</h3>
<p>WARNING: The Compiler and related tools are considered <b>experimental</b>. Features may change without notice, and there are known limitations and bugs. Since the compiler is fully external to perl, the default configuration will build and install it.</p>
<p>The Compiler produces three different types of transformations of a perl program. The C backend generates C code that captures perl's state just before execution begins. It eliminates the compile-time overheads of the regular perl interpreter, but the run-time performance remains comparatively the same. The CC backend generates optimized C code equivalent to the code path at run-time. The CC backend has greater potential for big optimizations, but only a few optimizations are implemented currently. The Bytecode backend generates a platform independent bytecode representation of the interpreter's state just before execution. Thus, the Bytecode back end also eliminates much of the compilation overhead of the interpreter.</p>
<p>The compiler comes with several valuable utilities.</p>
<p>&quot;B::Lint&quot; is an experimental module to detect and warn about suspicious code, especially the cases that the &quot;-w&quot; switch does not detect.</p>
<p>&quot;B::Deparse&quot; can be used to demystify perl code, and understand how perl optimizes certain constructs.</p>
<p>&quot;B::Xref&quot; generates cross reference reports of all definition and use of variables, subroutines and formats in a program.</p>
<p>&quot;B::Showlex&quot; show the lexical variables used by a subroutine or file at a glance.</p>
<p>&quot;perlcc&quot; is a simple frontend for compiling perl.</p>
<p>See &quot;ext/B/README&quot;, B, and the respective compiler modules.</p> <h3>Regular Expressions</h3>
<p>Perl's regular expression engine has been seriously overhauled, and many new constructs are supported. Several bugs have been fixed.</p>
<p>Here is an itemized summary:</p>
<dl> 
<dt>Many new and improved optimizations</dt> 
<dd>Changes in the RE engine:  <pre>        Unneeded nodes removed;
        Substrings merged together;
        New types of nodes to process (SUBEXPR)* and similar expressions
            quickly, used if the SUBEXPR has no side effects and matches
            strings of the same length;
        Better optimizations by lookup for constant substrings;
        Better search for constants substrings anchored by $ ;
    </pre> <p>Changes in Perl code using RE engine:</p>  <pre>        More optimizations to s/longer/short/;
        study() was not working;
        /blah/ may be optimized to an analogue of index() if $&amp; $` $' not seen;
        Unneeded copying of matched-against string removed;
        Only matched part of the string is copying if $` $' were not seen;
    </pre> </dd> 
<dt>Many bug fixes</dt> 
<dd>Note that only the major bug fixes are listed here. See <i>Changes</i> for others.  <pre>        Backtracking might not restore start of $3.
        No feedback if max count for * or + on &quot;complex&quot; subexpression
            was reached, similarly (but at compile time) for {3,34567}
        Primitive restrictions on max count introduced to decrease a 
            possibility of a segfault;
        (ZERO-LENGTH)* could segfault;
        (ZERO-LENGTH)* was prohibited;
        Long REs were not allowed;
        /RE/g could skip matches at the same position after a 
          zero-length match;
    </pre> </dd> 
<dt>New regular expression constructs</dt> 
<dd>The following new syntax elements are supported:  <pre>        (?&lt;=RE)
        (?&lt;!RE)
        (?{ CODE })
        (?i-x)
        (?i:RE)
        (?(COND)YES_RE|NO_RE)
        (?&gt;RE)
        \z
    </pre> </dd> 
<dt>New operator for precompiled regular expressions</dt> 
<dd>See &quot;New &quot;qr//&quot; operator&quot;.</dd> 
<dt>Other improvements</dt> 
<dd> <pre>        Better debugging output (possibly with colors),
            even from non-debugging Perl;
        RE engine code now looks like C, not like assembler;
        Behaviour of RE modifiable by `use re' directive;
        Improved documentation;
        Test suite significantly extended;
        Syntax [:^upper:] etc., reserved inside character classes;
    </pre> </dd> 
<dt>Incompatible changes</dt> 
<dd> <pre>        (?i) localized inside enclosing group;
        $( is not interpolated into RE any more;
        /RE/g may match at the same position (with non-zero length)
            after a zero-length match (bug fix).
    </pre> </dd>
</dl>
<p>See perlre and perlop.</p> <h3>Improved <b>malloc()</b></h3>
<p>See banner at the beginning of &quot;malloc.c&quot; for details.</p> <h3>Quicksort is internally implemented</h3>
<p>Perl now contains its own highly optimized <b>qsort()</b> routine. The new <b>qsort()</b> is resistant to inconsistent comparison functions, so Perl's sort() will not provoke coredumps any more when given poorly written sort subroutines. (Some C library qsort()s that were being used before used to have this problem.) In our testing, the new qsort() required the minimal number of pair-wise compares on average, among all known qsort() implementations.</p>
<p>See &quot;perlfunc/sort&quot;.</p> <h3>Reliable signals</h3>
<p>Perl's signal handling is susceptible to random crashes, because signals arrive asynchronously, and the Perl runtime is not reentrant at arbitrary times.</p>
<p>However, one experimental implementation of reliable signals is available when threads are enabled. See &quot;Thread::Signal&quot;. Also see <i>INSTALL</i> for how to build a Perl capable of threads.</p> <h3>Reliable stack pointers</h3>
<p>The internals now reallocate the perl stack only at predictable times. In particular, magic calls never trigger reallocations of the stack, because all reentrancy of the runtime is handled using a &quot;stack of stacks&quot;. This should improve reliability of cached stack pointers in the internals and in XSUBs.</p> <h3>More generous treatment of carriage returns</h3>
<p>Perl used to complain if it encountered literal carriage returns in scripts. Now they are mostly treated like whitespace within program text. Inside string literals and here documents, literal carriage returns are ignored if they occur paired with linefeeds, or get interpreted as whitespace if they stand alone. This behavior means that literal carriage returns in files should be avoided. You can get the older, more compatible (but less generous) behavior by defining the preprocessor symbol &quot;PERL_STRICT_CR&quot; when building perl. Of course, all this has nothing whatever to do with how escapes like &quot;\r&quot; are handled within strings.</p>
<p>Note that this doesn't somehow magically allow you to keep all text files in DOS format. The generous treatment only applies to files that perl itself parses. If your C compiler doesn't allow carriage returns in files, you may still be unable to build modules that need a C compiler.</p> <h3>Memory leaks</h3>
<p>&quot;substr&quot;, &quot;pos&quot; and &quot;vec&quot; don't leak memory anymore when used in lvalue context. Many small leaks that impacted applications that embed multiple interpreters have been fixed.</p> <h3>Better support for multiple interpreters</h3>
<p>The build-time option &quot;-DMULTIPLICITY&quot; has had many of the details reworked. Some previously global variables that should have been per-interpreter now are. With care, this allows interpreters to call each other. See the &quot;PerlInterp&quot; extension on CPAN.</p> <h3>Behavior of <b>local()</b> on array and hash elements is now well-defined</h3>
<p>See &quot;Temporary Values via <b>local()</b>&quot; in perlsub.</p> <h3>&quot;%!&quot; is transparently tied to the Errno module</h3>
<p>See perlvar, and Errno.</p> <h3>Pseudo-hashes are supported</h3>
<p>See perlref.</p> <h3>&quot;EXPR foreach EXPR&quot; is supported</h3>
<p>See perlsyn.</p> <h3>Keywords can be globally overridden</h3>
<p>See perlsub.</p> <h3>$^E is meaningful on Win32</h3>
<p>See perlvar.</p> <h3>&quot;foreach (1..1000000)&quot; optimized</h3>
<p>&quot;foreach (1..1000000)&quot; is now optimized into a counting loop. It does not try to allocate a 1000000-size list anymore.</p> <h3>&quot;Foo::&quot; can be used as implicitly quoted package name</h3>
<p>Barewords caused unintuitive behavior when a subroutine with the same name as a package happened to be defined. Thus, &quot;new Foo @args&quot;, use the result of the call to Foo() instead of &quot;Foo&quot; being treated as a literal. The recommended way to write barewords in the indirect object slot is &quot;new Foo:: @args&quot;. Note that the method new() is called with a first argument of &quot;Foo&quot;, not &quot;Foo::&quot; when you do that.</p> <h3>&quot;exists $Foo::{Bar::}&quot; tests existence of a package</h3>
<p>It was impossible to test for the existence of a package without actually creating it before. Now &quot;exists $Foo::{Bar::}&quot; can be used to test if the &quot;Foo::Bar&quot; namespace has been created.</p> <h3>Better locale support</h3>
<p>See perllocale.</p> <h3>Experimental support for 64-bit platforms</h3>
<p>Perl5 has always had 64-bit support on systems with 64-bit longs. Starting with 5.005, the beginnings of experimental support for systems with 32-bit long and 64-bit 'long long' integers has been added. If you add -DUSE_LONG_LONG to your ccflags in config.sh (or manually define it in perl.h) then perl will be built with 'long long' support. There will be many compiler warnings, and the resultant perl may not work on all systems. There are many other issues related to third-party extensions and libraries. This option exists to allow people to work on those issues.</p> <h3><b>prototype()</b> returns useful results on builtins</h3>
<p>See &quot;prototype&quot; in perlfunc.</p> <h3>Extended support for exception handling</h3>
<p>die() now accepts a reference value, and $@ gets set to that value in exception traps. This makes it possible to propagate exception objects. This is an undocumented <b>experimental</b> feature.</p> <h3>Re-blessing in <b>DESTROY()</b> supported for chaining <b>DESTROY()</b> methods</h3>
<p>See &quot;Destructors&quot; in perlobj.</p> <h3>All &quot;printf&quot; format conversions are handled internally</h3>
<p>See &quot;printf&quot; in perlfunc.</p> <h3>New &quot;INIT&quot; keyword</h3>
<p>&quot;INIT&quot; subs are like &quot;BEGIN&quot; and &quot;END&quot;, but they get run just before the perl runtime begins execution. e.g., the Perl Compiler makes use of &quot;INIT&quot; blocks to initialize and resolve pointers to XSUBs.</p> <h3>New &quot;lock&quot; keyword</h3>
<p>The &quot;lock&quot; keyword is the fundamental synchronization primitive in threaded perl. When threads are not enabled, it is currently a noop.</p>
<p>To minimize impact on source compatibility this keyword is &quot;weak&quot;, i.e., any user-defined subroutine of the same name overrides it, unless a &quot;use Thread&quot; has been seen.</p> <h3>New &quot;qr//&quot; operator</h3>
<p>The &quot;qr//&quot; operator, which is syntactically similar to the other quote-like operators, is used to create precompiled regular expressions. This compiled form can now be explicitly passed around in variables, and interpolated in other regular expressions. See perlop.</p> <h3>&quot;our&quot; is now a reserved word</h3>
<p>Calling a subroutine with the name &quot;our&quot; will now provoke a warning when using the &quot;-w&quot; switch.</p> <h3>Tied arrays are now fully supported</h3>
<p>See Tie::Array.</p> <h3>Tied handles support is better</h3>
<p>Several missing hooks have been added. There is also a new base class for TIEARRAY implementations. See Tie::Array.</p> <h3>4th argument to substr</h3>
<p><b>substr()</b> can now both return and replace in one operation. The optional 4th argument is the replacement string. See &quot;substr&quot; in perlfunc.</p> <h3>Negative LENGTH argument to splice</h3>
<p><b>splice()</b> with a negative LENGTH argument now work similar to what the LENGTH did for <b>substr()</b>. Previously a negative LENGTH was treated as 0. See &quot;splice&quot; in perlfunc.</p> <h3>Magic lvalues are now more magical</h3>
<p>When you say something like &quot;substr($x, 5) = &quot;hi&quot;&quot;, the scalar returned by <b>substr()</b> is special, in that any modifications to it affect $x. (This is called a 'magic lvalue' because an 'lvalue' is something on the left side of an assignment.) Normally, this is exactly what you would expect to happen, but Perl uses the same magic if you use <b>substr()</b>, <b>pos()</b>, or <b>vec()</b> in a context where they might be modified, like taking a reference with &quot;\&quot; or as an argument to a sub that modifies @_. In previous versions, this 'magic' only went one way, but now changes to the scalar the magic refers to ($x in the above example) affect the magic lvalue too. For instance, this code now acts differently:</p>

<pre>    $x = &quot;hello&quot;;
    sub printit {
        $x = &quot;g'bye&quot;;
        print $_[0], &quot;\n&quot;;
    }
    printit(substr($x, 0, 5));
</pre>
<p>In previous versions, this would print &quot;hello&quot;, but it now prints &quot;g'bye&quot;.</p> <h3>&lt;&gt; now reads in records</h3>
<p>If $/ is a reference to an integer, or a scalar that holds an integer, &lt;&gt; will read in records instead of lines. For more info, see &quot;$/&quot; in perlvar.</p> <h2>Supported Platforms</h2>
<p>Configure has many incremental improvements. Site-wide policy for building perl can now be made persistent, via Policy.sh. Configure also records the command-line arguments used in <i>config.sh</i>.</p> <h3>New Platforms</h3>
<p>BeOS is now supported. See <i>README.beos</i>.</p>
<p>DOS is now supported under the DJGPP tools. See <i>README.dos</i> (installed as perldos on some systems).</p>
<p>MiNT is now supported. See <i>README.mint</i>.</p>
<p>MPE/iX is now supported. See README.mpeix.</p>
<p>MVS (aka OS390, aka Open Edition) is now supported. See <i>README.os390</i> (installed as perlos390 on some systems).</p>
<p>Stratus VOS is now supported. See <i>README.vos</i>.</p> <h3>Changes in existing support</h3>
<p>Win32 support has been vastly enhanced. Support for Perl Object, a C++ encapsulation of Perl. GCC and EGCS are now supported on Win32. See <i>README.win32</i>, aka perlwin32.</p>
<p>VMS configuration system has been rewritten. See <i>README.vms</i> (installed as <i>README_vms</i> on some systems).</p>
<p>The hints files for most Unix platforms have seen incremental improvements.</p> <h2>Modules and Pragmata</h2> <h3>New Modules</h3>
<dl> 
<dt>B</dt> 
<dd>Perl compiler and tools. See B.</dd> 
<dt>Data::Dumper</dt> 
<dd>A module to pretty print Perl data. See Data::Dumper.</dd> 
<dt>Dumpvalue</dt> 
<dd>A module to dump perl values to the screen. See Dumpvalue.</dd> 
<dt>Errno</dt> 
<dd>A module to look up errors more conveniently. See Errno.</dd> 
<dt>File::Spec</dt> 
<dd>A portable API for file operations.</dd> 
<dt>ExtUtils::Installed</dt> 
<dd>Query and manage installed modules.</dd> 
<dt>ExtUtils::Packlist</dt> 
<dd>Manipulate .packlist files.</dd> 
<dt>Fatal</dt> 
<dd>Make functions/builtins succeed or die.</dd> 
<dt>IPC::SysV</dt> 
<dd>Constants and other support infrastructure for System V IPC operations in perl.</dd> 
<dt>Test</dt> 
<dd>A framework for writing test suites.</dd> 
<dt>Tie::Array</dt> 
<dd>Base class for tied arrays.</dd> 
<dt>Tie::Handle</dt> 
<dd>Base class for tied handles.</dd> 
<dt>Thread</dt> 
<dd>Perl thread creation, manipulation, and support.</dd> 
<dt>attrs</dt> 
<dd>Set subroutine attributes.</dd> 
<dt>fields</dt> 
<dd>Compile-time class fields.</dd> 
<dt>re</dt> 
<dd>Various pragmata to control behavior of regular expressions.</dd>
</dl> <h3>Changes in existing modules</h3>
<dl> 
<dt>Benchmark</dt> 
<dd>You can now run tests for <i>x</i> seconds instead of guessing the right number of tests to run. <p>Keeps better time.</p> </dd> 
<dt>Carp</dt> 
<dd>Carp has a new function <b>cluck()</b>. <b>cluck()</b> warns, like <b>carp()</b>, but also adds a stack backtrace to the error message, like <b>confess()</b>.</dd> 
<dt>CGI</dt> 
<dd>CGI has been updated to version 2.42.</dd> 
<dt>Fcntl</dt> 
<dd>More Fcntl constants added: F_SETLK64, F_SETLKW64, O_LARGEFILE for large (more than 4G) file access (the 64-bit support is not yet working, though, so no need to get overly excited), Free/Net/OpenBSD locking behaviour flags F_FLOCK, F_POSIX, Linux F_SHLCK, and O_ACCMODE: the mask of O_RDONLY, O_WRONLY, and O_RDWR.</dd> 
<dt>Math::Complex</dt> 
<dd>The accessors methods Re, Im, arg, abs, rho, theta, methods can ($z-&gt;<b>Re()</b>) now also act as mutators ($z-&gt;<b>Re</b>(3)).</dd> 
<dt>Math::Trig</dt> 
<dd>A little bit of radial trigonometry (cylindrical and spherical) added, for example the great circle distance.</dd> 
<dt>POSIX</dt> 
<dd>POSIX now has its own platform-specific hints files.</dd> 
<dt>DB_File</dt> 
<dd>DB_File supports version 2.x of Berkeley DB. See &quot;ext/DB_File/Changes&quot;.</dd> 
<dt>MakeMaker</dt> 
<dd>MakeMaker now supports writing empty makefiles, provides a way to specify that site <b>umask()</b> policy should be honored. There is also better support for manipulation of .packlist files, and getting information about installed modules. <p>Extensions that have both architecture-dependent and architecture-independent files are now always installed completely in the architecture-dependent locations. Previously, the shareable parts were shared both across architectures and across perl versions and were therefore liable to be overwritten with newer versions that might have subtle incompatibilities.</p> </dd> 
<dt>CPAN</dt> 
<dd>See perlmodinstall and CPAN.</dd> 
<dt>Cwd</dt> 
<dd>Cwd::cwd is faster on most platforms.</dd>
</dl> <h2>Utility Changes</h2>
<p>&quot;h2ph&quot; and related utilities have been vastly overhauled.</p>
<p>&quot;perlcc&quot;, a new experimental front end for the compiler is available.</p>
<p>The crude GNU &quot;configure&quot; emulator is now called &quot;configure.gnu&quot; to avoid trampling on &quot;Configure&quot; under case-insensitive filesystems.</p>
<p>&quot;perldoc&quot; used to be rather slow. The slower features are now optional. In particular, case-insensitive searches need the &quot;-i&quot; switch, and recursive searches need &quot;-r&quot;. You can set these switches in the &quot;PERLDOC&quot; environment variable to get the old behavior.</p> <h2>Documentation Changes</h2>
<p>Config.pm now has a glossary of variables.</p>
<p><i>Porting/patching.pod</i> has detailed instructions on how to create and submit patches for perl.</p>
<p>perlport specifies guidelines on how to write portably.</p>
<p>perlmodinstall describes how to fetch and install modules from &quot;CPAN&quot; sites.</p>
<p>Some more Perl traps are documented now. See perltrap.</p>
<p>perlopentut gives a tutorial on using <b>open()</b>.</p>
<p>perlreftut gives a tutorial on references.</p>
<p>perlthrtut gives a tutorial on threads.</p> <h2>New Diagnostics</h2>
<dl> 
<dt>Ambiguous call resolved as CORE::%s(), qualify as such or use &amp;</dt> 
<dd>(W) A subroutine you have declared has the same name as a Perl keyword, and you have used the name without qualification for calling one or the other. Perl decided to call the builtin because the subroutine is not imported. <p>To force interpretation as a subroutine call, either put an ampersand before the subroutine name, or qualify the name with its package. Alternatively, you can import the subroutine (or pretend that it's imported with the &quot;use subs&quot; pragma).</p> <p>To silently interpret it as the Perl operator, use the &quot;CORE::&quot; prefix on the operator (e.g. CORE::log($x)) or by declaring the subroutine to be an object method (see &quot;attrs&quot;).</p> </dd> 
<dt>Bad index while coercing array into hash</dt> 
<dd>(F) The index looked up in the hash found as the 0'th element of a pseudo-hash is not legal. Index values must be at 1 or greater. See perlref.</dd> 
<dt>Bareword &quot;%s&quot; refers to nonexistent package</dt> 
<dd>(W) You used a qualified bareword of the form &quot;Foo::&quot;, but the compiler saw no other uses of that namespace before that point. Perhaps you need to predeclare a package?</dd> 
<dt>Can't call method &quot;%s&quot; on an undefined value</dt> 
<dd>(F) You used the syntax of a method call, but the slot filled by the object reference or package name contains an undefined value. Something like this will reproduce the error:  <pre>    $BADREF = 42;
    process $BADREF 1,2,3;
    $BADREF-&gt;process(1,2,3);
    </pre> </dd> 
<dt>Can't check filesystem of script &quot;%s&quot; for nosuid</dt> 
<dd>(P) For some reason you can't check the filesystem of the script for nosuid.</dd> 
<dt>Can't coerce array into hash</dt> 
<dd>(F) You used an array where a hash was expected, but the array has no information on how to map from keys to array indices. You can do that only with arrays that have a hash reference at index 0.</dd> 
<dt>Can't goto subroutine from an eval-string</dt> 
<dd>(F) The &quot;goto subroutine&quot; call can't be used to jump out of an eval &quot;string&quot;. (You can use it to jump out of an eval {BLOCK}, but you probably don't want to.)</dd> 
<dt>Can't localize pseudo-hash element</dt> 
<dd>(F) You said something like &quot;local $ar-&gt;{'key'}&quot;, where $ar is a reference to a pseudo-hash. That hasn't been implemented yet, but you can get a similar effect by localizing the corresponding array element directly: &quot;local $ar-&gt;[$ar-&gt;[0]{'key'}]&quot;.</dd> 
<dt>Can't use %%! because Errno.pm is not available</dt> 
<dd>(F) The first time the %! hash is used, perl automatically loads the Errno.pm module. The Errno module is expected to tie the %! hash to provide symbolic names for $! errno values.</dd> 
<dt>Cannot find an opnumber for &quot;%s&quot;</dt> 
<dd>(F) A string of a form &quot;CORE::word&quot; was given to <b>prototype()</b>, but there is no builtin with the name &quot;word&quot;.</dd> 
<dt>Character class syntax [. .] is reserved for future extensions</dt> 
<dd>(W) Within regular expression character classes ([]) the syntax beginning with &quot;[.&quot; and ending with &quot;.]&quot; is reserved for future extensions. If you need to represent those character sequences inside a regular expression character class, just quote the square brackets with the backslash: &quot;\[.&quot; and &quot;.\]&quot;.</dd> 
<dt>Character class syntax [: :] is reserved for future extensions</dt> 
<dd>(W) Within regular expression character classes ([]) the syntax beginning with &quot;[:&quot; and ending with &quot;:]&quot; is reserved for future extensions. If you need to represent those character sequences inside a regular expression character class, just quote the square brackets with the backslash: &quot;\[:&quot; and &quot;:\]&quot;.</dd> 
<dt>Character class syntax [= =] is reserved for future extensions</dt> 
<dd>(W) Within regular expression character classes ([]) the syntax beginning with &quot;[=&quot; and ending with &quot;=]&quot; is reserved for future extensions. If you need to represent those character sequences inside a regular expression character class, just quote the square brackets with the backslash: &quot;\[=&quot; and &quot;=\]&quot;.</dd> 
<dt>%s: Eval-group in insecure regular expression</dt> 
<dd>(F) Perl detected tainted data when trying to compile a regular expression that contains the &quot;(?{ ... })&quot; zero-width assertion, which is unsafe. See &quot;(?{ code })&quot; in perlre, and perlsec.</dd> 
<dt>%s: Eval-group not allowed, use re 'eval'</dt> 
<dd>(F) A regular expression contained the &quot;(?{ ... })&quot; zero-width assertion, but that construct is only allowed when the &quot;use re 'eval'&quot; pragma is in effect. See &quot;(?{ code })&quot; in perlre.</dd> 
<dt>%s: Eval-group not allowed at run time</dt> 
<dd>(F) Perl tried to compile a regular expression containing the &quot;(?{ ... })&quot; zero-width assertion at run time, as it would when the pattern contains interpolated values. Since that is a security risk, it is not allowed. If you insist, you may still do this by explicitly building the pattern from an interpolated string at run time and using that in an <b>eval()</b>. See &quot;(?{ code })&quot; in perlre.</dd> 
<dt>Explicit blessing to '' (assuming package main)</dt> 
<dd>(W) You are blessing a reference to a zero length string. This has the effect of blessing the reference into the package main. This is usually not what you want. Consider providing a default target package, e.g. bless($ref, $p || 'MyPackage');</dd> 
<dt>Illegal hex digit ignored</dt> 
<dd>(W) You may have tried to use a character other than 0 - 9 or A - F in a hexadecimal number. Interpretation of the hexadecimal number stopped before the illegal character.</dd> 
<dt>No such array field</dt> 
<dd>(F) You tried to access an array as a hash, but the field name used is not defined. The hash at index 0 should map all valid field names to array indices for that to work.</dd> 
<dt>No such field &quot;%s&quot; in variable %s of type %s</dt> 
<dd>(F) You tried to access a field of a typed variable where the type does not know about the field name. The field names are looked up in the %FIELDS hash in the type package at compile time. The %FIELDS hash is usually set up with the 'fields' pragma.</dd> 
<dt>Out of memory during ridiculously large request</dt> 
<dd>(F) You can't allocate more than 2^31+&quot;small amount&quot; bytes. This error is most likely to be caused by a typo in the Perl program. e.g., $arr[time] instead of $arr[$time].</dd> 
<dt>Range iterator outside integer range</dt> 
<dd>(F) One (or both) of the numeric arguments to the range operator &quot;..&quot; are outside the range which can be represented by integers internally. One possible workaround is to force Perl to use magical string increment by prepending &quot;0&quot; to your numbers.</dd> 
<dt>Recursive inheritance detected while looking for method '%s' %s</dt> 
<dd>(F) More than 100 levels of inheritance were encountered while invoking a method. Probably indicates an unintended loop in your inheritance hierarchy.</dd> 
<dt>Reference found where even-sized list expected</dt> 
<dd>(W) You gave a single reference where Perl was expecting a list with an even number of elements (for assignment to a hash). This usually means that you used the anon hash constructor when you meant to use parens. In any case, a hash requires key/value <b>pairs</b>.  <pre>    %hash = { one =&gt; 1, two =&gt; 2, };   # WRONG
    %hash = [ qw/ an anon array / ];   # WRONG
    %hash = ( one =&gt; 1, two =&gt; 2, );   # right
    %hash = qw( one 1 two 2 );                 # also fine
    </pre> </dd> 
<dt>Undefined value assigned to typeglob</dt> 
<dd>(W) An undefined value was assigned to a typeglob, a la &quot;*foo = undef&quot;. This does nothing. It's possible that you really mean &quot;undef *foo&quot;.</dd> 
<dt>Use of reserved word &quot;%s&quot; is deprecated</dt> 
<dd>(D) The indicated bareword is a reserved word. Future versions of perl may use it as a keyword, so you're better off either explicitly quoting the word in a manner appropriate for its context of use, or using a different name altogether. The warning can be suppressed for subroutine names by either adding a &quot;&amp;&quot; prefix, or using a package qualifier, e.g. &amp;our(), or Foo::our().</dd> 
<dt>perl: warning: Setting locale failed.</dt> 
<dd>(S) The whole warning message will look something like:  <pre>       perl: warning: Setting locale failed.
       perl: warning: Please check that your locale settings:
               LC_ALL = &quot;En_US&quot;,
               LANG = (unset)
           are supported and installed on your system.
       perl: warning: Falling back to the standard locale (&quot;C&quot;).
    </pre> <p>Exactly what were the failed locale settings varies. In the above the settings were that the LC_ALL was &quot;En_US&quot; and the LANG had no value. This error means that Perl detected that you and/or your system administrator have set up the so-called variable system but Perl could not use those settings. This was not dead serious, fortunately: there is a &quot;default locale&quot; called &quot;C&quot; that Perl can and will use, the script will be run. Before you really fix the problem, however, you will get the same error message each time you run Perl. How to really fix the problem can be found in &quot;LOCALE PROBLEMS&quot; in perllocale.</p> </dd>
</dl> <h2>Obsolete Diagnostics</h2>
<dl> 
<dt>Can't <b>mktemp()</b></dt> 
<dd>(F) The <b>mktemp()</b> routine failed for some reason while trying to process a <b>-e</b> switch. Maybe your /tmp partition is full, or clobbered. <p>Removed because <b>-e</b> doesn't use temporary files any more.</p> </dd> 
<dt>Can't write to temp file for <b>-e</b>: %s</dt> 
<dd>(F) The write routine failed for some reason while trying to process a <b>-e</b> switch. Maybe your /tmp partition is full, or clobbered. <p>Removed because <b>-e</b> doesn't use temporary files any more.</p> </dd> 
<dt>Cannot open temporary file</dt> 
<dd>(F) The create routine failed for some reason while trying to process a <b>-e</b> switch. Maybe your /tmp partition is full, or clobbered. <p>Removed because <b>-e</b> doesn't use temporary files any more.</p> </dd> 
<dt>regexp too big</dt> 
<dd>(F) The current implementation of regular expressions uses shorts as address offsets within a string. Unfortunately this means that if the regular expression compiles to longer than 32767, it'll blow up. Usually when you want a regular expression this big, there is a better way to do it with multiple statements. See perlre.</dd>
</dl> <h2>Configuration Changes</h2>
<p>You can use &quot;Configure -Uinstallusrbinperl&quot; which causes installperl to skip installing perl also as /usr/bin/perl. This is useful if you prefer not to modify /usr/bin for some reason or another but harmful because many scripts assume to find Perl in /usr/bin/perl.</p> <h2>BUGS</h2>
<p>If you find what you think is a bug, you might check the headers of recently posted articles in the comp.lang.perl.misc newsgroup. There may also be information at http://www.perl.com/perl/ , the Perl Home Page.</p>
<p>If you believe you have an unreported bug, please run the <b>perlbug</b> program included with your release. Make sure you trim your bug down to a tiny but sufficient test case. Your bug report, along with the output of &quot;perl -V&quot;, will be sent off to &lt;<i>perlbug@perl.com</i>&gt; to be analysed by the Perl porting team.</p> <h2>SEE ALSO</h2>
<p>The <i>Changes</i> file for exhaustive details on what changed.</p>
<p>The <i>INSTALL</i> file for how to build Perl.</p>
<p>The <i>README</i> file for general stuff.</p>
<p>The <i>Artistic</i> and <i>Copying</i> files for copyright information.</p> <h2>HISTORY</h2>
<p>Written by Gurusamy Sarathy &lt;<i>gsar@activestate.com</i>&gt;, with many contributions from The Perl Porters.</p>
<p>Send omissions or corrections to &lt;<i>perlbug@perl.com</i>&gt;.</p>
