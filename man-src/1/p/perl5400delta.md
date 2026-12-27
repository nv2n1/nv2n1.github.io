---
title: "perl5400delta(1)"
name: "perl5400delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5400delta/"
description: "perl5400delta – what is new for perl v5.40.0"
---

<p>perl5400delta – what is new for perl v5.40.0</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.38.0 release and the 5.40.0 release.</p> <h2>Core Enhancements</h2> <h3>New &quot;__CLASS__&quot; Keyword</h3>
<p>When using the new &quot;class&quot; feature, code inside a method, &quot;ADJUST&quot; block or field initializer expression is now permitted to use the new &quot;__CLASS__&quot; keyword. This yields a class name, similar to &quot;__PACKAGE__&quot;, but whereas that gives the compile-time package that the code appears in, the &quot;__CLASS__&quot; keyword is aware of the actual run-time class that the object instance is a member of. This makes it useful for method dispatch on that class, especially during constructors, where access to $self is not permitted.</p>
<p>For more information, see &quot;__CLASS__&quot; in perlfunc.</p> <h3>&quot;:reader&quot; attribute for field variables</h3>
<p>When using the &quot;class&quot; feature, field variables can now take a &quot;:reader&quot; attribute. This requests that an accessor method be automatically created that simply returns the value of the field variable from the given instance.</p>

<pre>    field $name :reader;
</pre>
<p>Is equivalent to</p>

<pre>    field $name;
    method name () { return $name; }
</pre>
<p>An alternative name can also be provided:</p>

<pre>    field $name :reader(get_name);
</pre>
<p>For more detail, see &quot;:reader&quot; in perlclass.</p> <h3>Permit a space in &quot;-M&quot; command-line option</h3>
<p>When processing command-line options, perl now allows a space between the &quot;-M&quot; switch and the name of the module after it.</p>

<pre>    $ perl -M Data::Dumper=Dumper -E 'say Dumper [1,2,3]'
</pre>
<p>This matches the existing behaviour of the &quot;-I&quot; option.</p> <h3>Restrictions to &quot;use VERSION&quot; declarations</h3>
<p>In Perl 5.36, a deprecation warning was added when downgrading a &quot;use VERSION&quot; declaration from one above version 5.11, to below. This has now been made a fatal error.</p>
<p>Additionally, it is now a fatal error to issue a subsequent &quot;use VERSION&quot; declaration when another is in scope, when either version is 5.39 or above. This is to avoid complications surrounding imported lexical functions from builtin. A deprecation warning has also been added for any other subsequent &quot;use VERSION&quot; declaration below version 5.39, to warn that it will no longer be permitted in Perl version 5.44.</p> <h3>New &quot;builtin::inf&quot; and &quot;builtin::nan&quot; functions (experimental)</h3>
<p>Two new functions, &quot;inf&quot; and &quot;nan&quot;, have been added to the &quot;builtin&quot; namespace. These act like constants that yield the floating-point infinity and Not-a-Number value respectively.</p> <h3>New &quot;^^&quot; logical xor operator</h3>
<p>Perl has always had three low-precedence logical operators &quot;and&quot;, &quot;or&quot; and &quot;xor&quot;, as well as three high-precedence bitwise versions &quot;&amp;&quot;, &quot;^&quot; and &quot;|&quot;. Until this release, while the medium-precedence logical operators of &quot;&amp;&amp;&quot; and &quot;||&quot; were also present, there was no exclusive-or equivalent. This release of Perl adds the final &quot;^^&quot; operator, completing the set.</p>

<pre>    $x ^^ $y and say &quot;One of x or y is true, but not both&quot;;
</pre> <h3>&quot;try&quot;/&quot;catch&quot; feature is no longer experimental</h3>
<p>Prior to this release, the &quot;try&quot;/&quot;catch&quot; feature for handling errors was considered experimental. Introduced in Perl version 5.34.0, this is now considered a stable language feature and its use no longer prints a warning. It still must be enabled with the 'try' feature.</p>
<p>See &quot;Try Catch Exception Handling&quot; in perlsyn.</p> <h3>&quot;for&quot; iterating over multiple values at a time is no longer experimental</h3>
<p>Prior to this release, iterating over multiple values at a time with &quot;for&quot; was considered experimental. Introduced in Perl version 5.36.0, this is now considered a stable language feature and its use no longer prints a warning. See &quot;Compound Statements&quot; in perlsyn.</p> <h3>&quot;builtin&quot; module is no longer experimental</h3>
<p>Prior to this release, the builtin module and all of its functions were considered experimental. Introduced in Perl version 5.36.0, this module is now considered stable its use no longer prints a warning. However, several of its functions are still considered experimental.</p> <h3>The &quot;:5.40&quot; feature bundle adds &quot;try&quot;</h3>
<p>The latest version feature bundle now contains the recently-stablized feature &quot;try&quot;. As this feature bundle is used by the &quot;-E&quot; commandline switch, these are immediately available in &quot;-E&quot; scripts.</p> <h3>&quot;use v5.40;&quot; imports builtin functions</h3>
<p>In addition to importing a feature bundle, &quot;use v5.40;&quot; (or later versions) imports the corresponding builtin version bundle.</p> <h2>Security</h2> <h3>CVE-2023-47038 - Write past buffer end via illegal user-defined Unicode property</h3>
<p>This vulnerability was reported directly to the Perl security team by Nathan Mills &quot;the.true.nathan.mills@gmail.com&quot;.</p>
<p>A crafted regular expression when compiled by perl 5.30.0 through 5.38.0 can cause a one-byte attacker controlled buffer overflow in a heap allocated buffer.</p> <h3>CVE-2023-47039 - Perl for Windows binary hijacking vulnerability</h3>
<p>This vulnerability was reported to the Intel Product Security Incident Response Team (PSIRT) by GitHub user ycdxsb &lt;https://github.com/ycdxsb/WindowsPrivilegeEscalation&gt;. PSIRT then reported it to the Perl security team.</p>
<p>Perl for Windows relies on the system path environment variable to find the shell (&quot;cmd.exe&quot;). When running an executable which uses Windows Perl interpreter, Perl attempts to find and execute &quot;cmd.exe&quot; within the operating system. However, due to path search order issues, Perl initially looks for cmd.exe in the current working directory.</p>
<p>An attacker with limited privileges can exploit this behavior by placing &quot;cmd.exe&quot; in locations with weak permissions, such as &quot;C:\ProgramData&quot;. By doing so, when an administrator attempts to use this executable from these compromised locations, arbitrary code can be executed.</p> <h2>Incompatible Changes</h2> <h3>reset EXPR now calls set-magic on scalars</h3>
<p>Previously &quot;reset EXPR&quot; did not call set magic when clearing scalar variables. This meant that changes did not propagate to the underlying internal state where needed, such as for $^W, and did not result in an exception where the underlying magic would normally throw an exception, such as for $1.</p>
<p>This means code that had no effect before may now actually have an effect, including possibly throwing an exception.</p>
<p>&quot;reset EXPR&quot; already called set magic when modifying arrays and hashes.</p>
<p>This has no effect on plain &quot;reset&quot; used to reset one-match searches as with &quot;m?pattern?&quot;.</p>
<p>[GH #20763 &lt;https://github.com/Perl/perl5/issues/20763&gt;]</p> <h3>Calling the import method of an unknown package produces a warning</h3>
<p>Historically, it has been possible to call the &quot;import&quot; or &quot;unimport&quot; method of any class, including ones which have not been defined, with an argument and not experience an error. For instance, this code will not throw an error in Perl 5.38:</p>

<pre>    Class::That::Does::Not::Exist-&gt;import(&quot;foo&quot;);
</pre>
<p>However, as of Perl 5.39.1 this is deprecated and will issue a warning. Note that calling these methods with no arguments continues to silently succeed and do nothing. For instance,</p>

<pre>    Class::That::Does::Not::Exist-&gt;import();
</pre>
<p>will continue to not throw an error. This is because every class implicitly inherits from the class UNIVERSAL which now defines an &quot;import&quot; method. In older perls there was no such method defined, and instead the method calls for &quot;import&quot; and &quot;unimport&quot; were special cased to not throw errors if there was no such method defined.</p>
<p>This change has been added because it makes it easier to detect case typos in &quot;use&quot; statements when running on case-insensitive file systems. For instance, on Windows or other platforms with case-insensitive file systems on older perls the following code</p>

<pre>    use STRICT 'refs';
</pre>
<p>would silently do nothing as the module is actually called <i>strict.pm</i>, not <i>STRICT.pm</i>, so it would be loaded but its import method would never be called. It will also detect cases where a user passes an argument when using a package that does not provide its own import, for instance most &quot;pure&quot; class definitions do not define an import method.</p> <h3>&quot;return&quot; no longer allows an indirect object</h3>
<p>The &quot;return&quot; operator syntax now rejects indirect objects. In most cases this would compile and even run, but wasn't documented and could produce confusing results, for example:</p>

<pre>    # note that sum hasn't been defined
    sub sum_positive {
        return sum grep $_ &gt; 0, @_;
        # unexpectedly parsed as:
        #   return *sum, grep $_ &gt; 0, @_;
        # ... with the bareword acting like an extra (typeglob) argument
    }
    say for sum_positive(-1, 2, 3)
</pre>
<p>produced:</p>

<pre>    *main::sum
    2
    3
</pre>
<p>[GH #21716 &lt;https://github.com/Perl/perl5/issues/21716&gt;]</p> <h3>Class barewords no longer resolved as file handles in method calls under &quot;no feature &quot;bareword_filehandles&quot;&quot;</h3>
<p>Under &quot;no feature &quot;bareword_filehandles&quot;&quot; bareword file handles continued to be resolved in method calls:</p>

<pre>    open FH, &quot;&lt;&quot;, $somefile or die;
    no feature 'bareword_filehandles';
    FH-&gt;binmode;
</pre>
<p>This has been fixed, so the:</p>

<pre>    FH-&gt;binmode;
</pre>
<p>will attempt to resolve &quot;FH&quot; as a class, typically resulting in a runtime error.</p>
<p>The standard file handles such as &quot;STDOUT&quot; continue to be resolved as a handle:</p>

<pre>    no feature 'bareword_filehandles';
    STDOUT-&gt;flush; # continues to work
</pre>
<p>Note that once perl resolves a bareword name as a class it will continue to do so:</p>

<pre>    package SomeClass {
        sub somemethod{}
    }
    open SomeClass, &quot;&lt;&quot;, &quot;somefile&quot; or die;
    # SomeClass resolved as a handle
    SomeClass-&gt;binmode;
    {
        no feature &quot;bareword_filehandles&quot;;
        SomeClass-&gt;somemethod;
    }
    # SomeClass resolved as a class
    SomeClass-&gt;binmode;
</pre>
<p>[GH #19426 &lt;https://github.com/Perl/perl5/issues/19426&gt;]</p> <h2>Deprecations</h2>
<dl> 
<dt>•</dt> 
<dd>Using &quot;goto&quot; to jump from an outer scope into an inner scope is deprecated and will be removed completely in Perl 5.42. [GH #21601 &lt;https://github.com/Perl/perl5/issues/21601&gt;]</dd>
</dl> <h2>Performance Enhancements</h2>
<dl> 
<dt>•</dt> 
<dd>The negation OPs have been modified to support the generic &quot;TARGMY&quot; optimization. [GH #21442 &lt;https://github.com/Perl/perl5/issues/21442&gt;]</dd>
</dl> <h2>Modules and Pragmata</h2> <h3>New Modules and Pragmata</h3>
<ul> <li>Term::Table 0.018 has been added to the Perl core. <p>This module is a dependency of Test2::Suite.</p> </li> <li>Test2::Suite 0.000162 has been added to the Perl core. <p>This distribution contains a comprehensive set of test tools for writing unit tests. It is the successor to Test::More and similar modules. Its inclusion in the Perl core means that CPAN module tests can be written using this suite of tools without extra dependencies.</p> </li>
</ul> <h3>Updated Modules and Pragmata</h3>
<ul> <li>Archive::Tar has been upgraded from version 2.40 to 3.02_001.</li> <li>attributes has been upgraded from version 0.35 to 0.36.</li> <li>autodie has been upgraded from version 2.36 to 2.37.</li> <li>B has been upgraded from version 1.88 to 1.89.</li> <li>B::Deparse has been upgraded from version 1.74 to 1.76.</li> <li>Benchmark has been upgraded from version 1.24 to 1.25.</li> <li>bignum has been upgraded from version 0.66 to 0.67.</li> <li>builtin has been upgraded from version 0.008 to 0.014. <p>builtin now accepts a version bundle as an input argument, requesting it to import all of the functions that are considered a stable part of the module at the given Perl version. For example:</p>  <pre>    use builtin ':5.40';
    </pre> <p>Added the load_module() builtin function as per PPC 0006 &lt;https://github.com/Perl/PPCs/blob/main/ppcs/ppc0006-load-module.md&gt;.</p> </li> <li>bytes has been upgraded from version 1.08 to 1.09.</li> <li>Compress::Raw::Bzip2 has been upgraded from version 2.204_001 to 2.212.</li> <li>Compress::Raw::Zlib has been upgraded from version 2.204_001 to 2.212.</li> <li>CPAN::Meta::Requirements has been upgraded from version 2.140 to 2.143.</li> <li>Data::Dumper has been upgraded from version 2.188 to 2.189.</li> <li>DB_File has been upgraded from version 1.858 to 1.859.</li> <li>Devel::Peek has been upgraded from version 1.33 to 1.34.</li> <li>Devel::PPPort has been upgraded from version 3.71 to 3.72.</li> <li>diagnostics has been upgraded from version 1.39 to 1.40.</li> <li>DynaLoader has been upgraded from version 1.54 to 1.56.</li> <li>Encode has been upgraded from version 3.19 to 3.21.</li> <li>Errno has been upgraded from version 1.37 to 1.38. <p>The &quot;osvers&quot; and &quot;archname&quot; baked into the module to ensure Errno is loaded by the perl that built it are now more comprehensively escaped. [GH #21135 &lt;https://github.com/Perl/perl5/issues/21135&gt;]</p> </li> <li>experimental has been upgraded from version 0.031 to 0.032.</li> <li>Exporter has been upgraded from version 5.77 to 5.78.</li> <li>ExtUtils::CBuilder has been upgraded from version 0.280238 to 0.280240.</li> <li>ExtUtils::Manifest has been upgraded from version 1.73 to 1.75.</li> <li>ExtUtils::Miniperl has been upgraded from version 1.13 to 1.14.</li> <li>Fcntl has been upgraded from version 1.15 to 1.18. <p>The old module documentation stub has been greatly expanded and revised.</p> <p>Adds support for the &quot;O_TMPFILE&quot; flag on Linux.</p> </li> <li>feature has been upgraded from version 1.82 to 1.89. <p>It now documents the &quot;:all&quot; feature bundle, and suggests a reason why you may not wish to use it.</p> </li> <li>fields has been upgraded from version 2.24 to 2.25.</li> <li>File::Compare has been upgraded from version 1.1007 to 1.1008.</li> <li>File::Find has been upgraded from version 1.43 to 1.44.</li> <li>File::Glob has been upgraded from version 1.40 to 1.42.</li> <li>File::Spec has been upgraded from version 3.89 to 3.90.</li> <li>File::stat has been upgraded from version 1.13 to 1.14.</li> <li>FindBin has been upgraded from version 1.53 to 1.54.</li> <li>Getopt::Long has been upgraded from version 2.54 to 2.57.</li> <li>Getopt::Std has been upgraded from version 1.13 to 1.14. <p>Documentation and test improvements only; no change in functionality.</p> </li> <li>Hash::Util has been upgraded from version 0.30 to 0.32.</li> <li>Hash::Util::FieldHash has been upgraded from version 1.26 to 1.27.</li> <li>HTTP::Tiny has been upgraded from version 0.086 to 0.088.</li> <li>I18N::Langinfo has been upgraded from version 0.22 to 0.24. <p>It now handles the additional locale categories that Linux defines beyond those in the POSIX Standard.</p> <p>This fixes what is returned for the &quot;ALT_DIGITS&quot; item, which has never before worked properly in Perl.</p> </li> <li>IO has been upgraded from version 1.52 to 1.55. <p>Fixed &quot;IO::Handle/blocking&quot; on Windows, which has been non-functional since IO 1.32. [GH #17455 &lt;https://github.com/Perl/perl5/issues/17455&gt;]</p> </li> <li>IO-Compress has been upgraded from version 2.204 to 2.212.</li> <li>IO::Socket::IP has been upgraded from version 0.41_01 to 0.42.</li> <li>IO::Zlib has been upgraded from version 1.14 to 1.15.</li> <li>locale has been upgraded from version 1.10 to 1.12.</li> <li>Math::BigInt has been upgraded from version 1.999837 to 2.003002.</li> <li>Math::BigInt::FastCalc has been upgraded from version 0.5013 to 0.5018.</li> <li>Module::CoreList has been upgraded from version 5.20230520 to 5.20240609.</li> <li>Module::Metadata has been upgraded from version 1.000037 to 1.000038.</li> <li>mro has been upgraded from version 1.28 to 1.29.</li> <li>NDBM_File has been upgraded from version 1.16 to 1.17.</li> <li>Opcode has been upgraded from version 1.64 to 1.65.</li> <li>perl5db.pl has been upgraded from version 1.77 to 1.78. <p>Made parsing of the &quot;l&quot; command arguments saner. [GH #21350 &lt;https://github.com/Perl/perl5/issues/21350&gt;]</p> </li> <li>perlfaq has been upgraded from version 5.20210520 to 5.20240218.</li> <li>PerlIO::encoding has been upgraded from version 0.30 to 0.31.</li> <li>PerlIO::scalar has been upgraded from version 0.31 to 0.32.</li> <li>PerlIO::via has been upgraded from version 0.18 to 0.19.</li> <li>Pod::Checker has been upgraded from version 1.75 to 1.77.</li> <li>Pod::Html has been upgraded from version 1.34 to 1.35.</li> <li>Pod::Simple has been upgraded from version 3.43 to 3.45.</li> <li>podlators has been upgraded from version 5.01 to 5.01_02.</li> <li>POSIX has been upgraded from version 2.13 to 2.20. <p>The &quot;mktime&quot; function now works correctly on 32-bit platforms even if the platform's &quot;time_t&quot; type is larger than 32 bits. [GH #21551 &lt;https://github.com/Perl/perl5/issues/21551&gt;]</p> <p>The &quot;T_SIGNO&quot; and &quot;T_FD&quot; typemap entries have been fixed so they work with any variable name, rather than just the hardcoded &quot;sig&quot; and &quot;fd&quot;.</p> <p>The mappings for &quot;Mode_t&quot;, &quot;pid_t&quot;, &quot;Uid_t&quot;, &quot;Gid_t&quot; and &quot;Time_t&quot; have been updated to be integer types; previously they were &quot;NV&quot; floating-point.</p> <p>Adjusted the <b>signbit()</b> on NaN test to handle the unusual bit pattern returned for NaN by Oracle Developer Studio's compiler. [GH #21533 &lt;https://github.com/Perl/perl5/issues/21533&gt;]</p> </li> <li>re has been upgraded from version 0.44 to 0.47.</li> <li>Safe has been upgraded from version 2.44 to 2.46.</li> <li>SelfLoader has been upgraded from version 1.26 to 1.27.</li> <li>Socket has been upgraded from version 2.036 to 2.038.</li> <li>strict has been upgraded from version 1.12 to 1.13.</li> <li>Test::Harness has been upgraded from version 3.44 to 3.48.</li> <li>Test::Simple has been upgraded from version 1.302194 to 1.302199.</li> <li>Text::Tabs has been upgraded from version 2021.0814 to 2024.001.</li> <li>Text::Wrap has been upgraded from version 2021.0814 to 2024.001.</li> <li>threads has been upgraded from version 2.36 to 2.40. <p>An internal error has been made slightly more verbose (&quot;Out of memory in perl:threads:ithread_create&quot;).</p> </li> <li>threads::shared has been upgraded from version 1.68 to 1.69.</li> <li>Tie::File has been upgraded from version 1.07 to 1.09. <p>Old compatibility code for perl 5.005 that was no longer functional has been removed.</p> </li> <li>Time::gmtime has been upgraded from version 1.04 to 1.05.</li> <li>Time::HiRes has been upgraded from version 1.9775 to 1.9777.</li> <li>Time::Local has been upgraded from version 1.30 to 1.35.</li> <li>Time::localtime has been upgraded from version 1.03 to 1.04.</li> <li>Time::tm has been upgraded from version 1.00 to 1.01.</li> <li>UNIVERSAL has been upgraded from version 1.15 to 1.17.</li> <li>User::grent has been upgraded from version 1.04 to 1.05.</li> <li>User::pwent has been upgraded from version 1.02 to 1.03.</li> <li>version has been upgraded from version 0.9929 to 0.9930.</li> <li>warnings has been upgraded from version 1.65 to 1.69.</li> <li>XS::APItest has been upgraded from version 1.32 to 1.36.</li> <li>XS::Typemap has been upgraded from version 0.19 to 0.20.</li>
</ul> <h2>Documentation</h2> <h3>Changes to Existing Documentation</h3>
<p>We have attempted to update the documentation to reflect the changes listed in this document. If you find any we have missed, open an issue at &lt;https://github.com/Perl/perl5/issues&gt;.</p>
<p>Additionally, the following selected changes have been made:</p>
<p><i>perlapi</i></p>
<ul> <li>Corrected the documentation for &quot;Perl_form&quot;, &quot;form_nocontext&quot;, and &quot;vform&quot;, which claimed that any later call to one of them will destroy the previous returns from any. This hasn't been true since 5.6.0, except it does remain true if these are called during global destruction. With that caveat, the return of each of these is a fresh string in a temporary that will automatically be freed by a call to &quot;&quot;FREETMPS&quot;&quot; in perlapi or at places such as statement boundaries.</li> <li>Several internal functions now have documentation - the various &quot;newSUB&quot; functions, newANONLIST(), newANONHASH(), newSVREF() and similar.</li>
</ul>
<p><i>perlclass</i></p>
<dl> 
<dt>•</dt> 
<dd>Added a list of known bugs in the experimental &quot;class&quot; feature.</dd>
</dl>
<p><i>perlfunc</i></p>
<dl> 
<dt>•</dt> 
<dd>The documentation for &quot;local&quot;, &quot;my&quot;, &quot;our&quot;, and &quot;state&quot;, has been updated to include examples and descriptions of their effects within a statement.</dd>
</dl>
<p><i>perlguts</i></p>
<dl> 
<dt>•</dt> 
<dd>A new section has been added which describes the experimental reference-counted argument stack build option (&quot;PERL_RC_STACK&quot;).</dd>
</dl>
<p><i>perlclib</i></p>
<dl> 
<dt>•</dt> 
<dd>Extensive guidance has been added for interfacing with the standard C library, including many more functions to avoid, and how to cope with locales and threads.</dd>
</dl>
<p><i>perlhacktips</i></p>
<ul> <li>Document we can't use compound literals or array designators due to C++ compatibility. [GH #21073 &lt;https://github.com/Perl/perl5/issues/21073&gt;]</li> <li>Document new functions sv_mark_arenas() and sv_sweep_arenas() (which only exist on &quot;DEBUGGING&quot; builds)</li> <li>Added brief documentation for some tools useful when developing perl itself on Windows or Cygwin.</li>
</ul>
<p><i>perllol</i></p>
<dl> 
<dt>•</dt> 
<dd>Removed indirect object syntax in &quot;Dumpvalue&quot; example</dd>
</dl>
<p><i>perlre</i></p>
<dl> 
<dt>•</dt> 
<dd>Removed statement suggesting &quot;/p&quot; is a no-op.</dd>
</dl>
<p><i>perlref</i></p>
<dl> 
<dt>•</dt> 
<dd>Documented ref assignment in list context (as part of the &quot;refaliasing&quot; feature)</dd>
</dl>
<p><i>perlop</i></p>
<dl> 
<dt>•</dt> 
<dd>The section on the empty pattern &quot;//&quot; has been amended to mention that the current dynamic scope is used to find the last successful match.</dd>
</dl>
<p><i>perlport</i></p>
<ul> <li>The &quot;-S&quot; file test has been meaningful on Win32 since 5.37.6</li> <li>The &quot;-l&quot; file test is now meaningful on Win32</li> <li>Some strange behaviour with &quot;.&quot; at the end of names under Windows has been documented</li>
</ul>
<p><i>perlvar</i></p>
<dl> 
<dt>•</dt> 
<dd>Added documentation for an alternative to &quot;${^CAPTURE}&quot;</dd>
</dl> <h2>Diagnostics</h2>
<p>The following additions or changes have been made to diagnostic output, including warnings and fatal error messages. For the complete list of diagnostic messages, see perldiag.</p> <h3>New Diagnostics</h3>
<p><i>New Errors</i></p>
<ul> <li>Cannot use __CLASS__ outside of a method or field initializer expression <p>(F) A &quot;__CLASS__&quot; expression yields the class name of the object instance executing the current method, and therefore it can only be placed inside an actual method (or method-like expression, such as a field initializer expression).</p> </li> <li>get_layers: unknown argument '%s' <p>(F) You called <b>PerlIO::get_layers()</b> with an unknown argument. Legal arguments are provided in key/value pairs, with the keys being one of &quot;input&quot;, &quot;output&quot; or &quot;detail&quot;, followed by a boolean.</p> </li> <li>UNIVERSAL does not export anything <p>(F) You asked UNIVERSAL to export something, but UNIVERSAL is the base class for all classes and contains no exportable symbols.</p> </li> <li>Builtin version bundle &quot;%s&quot; is not supported by Perl <p>(F) You attempted to &quot;use builtin :ver&quot; for a version number that is either older than 5.39 (when the ability was added), or newer than the current perl version.</p> </li> <li>Invalid version bundle &quot;%s&quot; <p>(F) A version number that is used to specify an import bundle during a &quot;use builtin ...&quot; statement must be formatted as &quot;:MAJOR.MINOR&quot; with an optional third component, which is ignored. Each component must be a number of 1 to 3 digits. No other characters are permitted. The value that was specified does not conform to these rules.</p> </li> <li>Missing comma after first argument to return <p>(F) While certain operators allow you to specify a filehandle or an &quot;indirect object&quot; before the argument list, &quot;return&quot; isn't one of them.</p> </li> <li>Out of memory during vec in lvalue context <p>(F) An attempt was made to extend a string beyond the largest possible memory allocation by assigning to vec() called with a large second argument.</p> <p>(This case used to throw a generic &quot;Out of memory!&quot; error.)</p> </li> <li>Cannot create an object of incomplete class &quot;%s&quot; <p>(F) An attempt was made to create an object of a class where the start of the class definition has been seen, but the class has not been completed.</p> <p>This can happen for a failed eval, or if you attempt to create an object at compile time before the class is complete:</p>  <pre>  eval &quot;class Foo {&quot;; Foo-&gt;new; # error
  class Bar { BEGIN { Bar-&gt;new } }; # error
    </pre> <p>Previously perl would assert or crash. [GH #22159 &lt;https://github.com/Perl/perl5/issues/22159&gt;]</p> </li>
</ul>
<p><i>New Warnings</i></p>
<ul> <li>Forked open '%s' not meaningful in &lt;&gt; <p>(S inplace) You had &quot;|-&quot; or &quot;-|&quot; in @ARGV and tried to use &quot;&lt;&gt;&quot; to read from it.</p> <p>Previously this would fork and produce a confusing error message. [GH #21176 &lt;https://github.com/Perl/perl5/issues/21176&gt;]</p> </li> <li>Attempt to call undefined %s method with arguments (&quot;%s&quot;%s) via package &quot;%s&quot; (Perhaps you forgot to load the package?) <p>(D deprecated::missing_import_called_with_args) You called the import() or unimport() method of a class that has no import method defined in its inheritance graph, and passed an argument to the method. This is very often the sign of a misspelled package name in a use or require statement that has silently succeeded due to a case insensitive file system.</p> <p>Another common reason this may happen is when mistakenly attempting to import or unimport a symbol from a class definition or package which does not use &quot;Exporter&quot; or otherwise define its own &quot;import&quot; or &quot;unimport&quot; method.</p> </li>
</ul> <h3>Changes to Existing Diagnostics</h3>
<ul> <li>Name &quot;%s::%s&quot; used only once: possible typo <p>This warning now honors being marked as fatal. [GH #13814 &lt;https://github.com/Perl/perl5/issues/13814&gt;]</p> </li> <li>Out of memory in perl:%s <p>There used to be several places in the perl core that would print a generic &quot;Out of memory!&quot; message and abort when memory allocation failed, giving no indication which program it was that ran out of memory. These have been modified to include the word &quot;perl&quot; and the general area of the allocation failure, e.g. &quot;Out of memory in perl:util:safesysrealloc&quot;. [GH #21672 &lt;https://github.com/Perl/perl5/issues/21672&gt;]</p> </li> <li>Possible precedence issue with control flow operator (%s) <p>This warning now mentions the name of the control flow operator that triggered the diagnostic (e.g. &quot;return&quot;, &quot;exit&quot;, &quot;die&quot;, etc).</p> <p>It also covers more cases: Previously, the warning was only triggered if a low-precedence logical operator (like &quot;and&quot;, &quot;or&quot;, &quot;xor&quot;) was involved. Now it is also shown for misleading code like this:</p>  <pre>    exit $x ? 0 : 1;  # actually parses as: exit($x) ? 0 : 1;
    exit $x == 0;     # actually parses as: exit($x) == 0;
    </pre> </li> <li>Use of uninitialized value%s <p>This warning is now slightly more accurate in cases involving &quot;length&quot;, &quot;pop&quot;, &quot;shift&quot;, or &quot;splice&quot;:</p>  <pre>    my $x;
    length($x) == 0
    # Before:
    #  Use of uninitialized value $x in numeric eq (==) at ...
    # Now:
    #  Use of uninitialized value length($x) in numeric eq (==) at ...
    </pre> <p>That is, the warning no longer implies that $x was used directly as an operand of &quot;==&quot;, which it wasn't.</p> <p>Similarly:</p>  <pre>    my @xs;
    shift @xs == 0
    # Before:
    #  Use of uninitialized value within @xs in numeric eq (==) at ...
    # Now:
    #  Use of uninitialized value shift(@xs) in numeric eq (==) at ...
    </pre> <p>This is more accurate because there never was an &quot;undef&quot; within @xs as the warning implied. (The warning for &quot;pop&quot; works analogously.)</p> <p>Finally:</p>  <pre>    my @xs = (1, 2, 3);
    splice(@xs, 0, 0) == 0
    # Before:
    #  Use of uninitialized value within @xs in numeric eq (==) at ...
    # Now:
    #  Use of uninitialized value in numeric eq (==) at ...
    </pre> <p>That is, in cases where &quot;splice&quot; returns &quot;undef&quot;, it no longer unconditionally blames its first argument. This was misleading because &quot;splice&quot; can return &quot;undef&quot; even if none of its arguments contain &quot;undef&quot;.</p> <p>[GH #21930 &lt;https://github.com/Perl/perl5/issues/21930&gt;]</p> </li> <li>Old package separator &quot;'&quot; deprecated <p>Prevent this warning appearing spuriously when checking the heuristic for the You need to quote &quot;%s&quot; warning.</p> <p>[GH #22145 &lt;https://github.com/Perl/perl5/issues/22145&gt;]</p> </li>
</ul> <h2>Configuration and Compilation</h2>
<ul> <li>&quot;microperl&quot;, long broken and of unclear present purpose, has been removed as promised in Perl 5.18.</li> <li>Fix here-doc used for code to probe &quot;LC_ALL&quot; syntax for disparate locales introduced in 5.39.2. [GH #21451 &lt;https://github.com/Perl/perl5/issues/21451&gt;]</li> <li>You can now separately enable high water mark checks for non-DEBUGGING or disable them for DEBUGGING builds with &quot;-Accflags=-DPERL_USE_HWM&quot; or &quot;-Accflags=-DPERL_NO_HWM&quot; respectively. The default remains the same. [GH #16607 &lt;https://github.com/Perl/perl5/issues/16607&gt;]</li>
</ul> <h2>Testing</h2>
<p>Tests were added and changed to reflect the other additions and changes in this release. Furthermore, these significant changes were made:</p>
<ul> <li>Update <i>nm</i> output parsing for Darwin in <i>t/porting/libperl.t</i> to handle changes in the output of nm on Darwin. [GH #21117 &lt;https://github.com/Perl/perl5/issues/21117&gt;]</li> <li><i>t/op/magic.t</i> would fail when &quot;ps&quot; was the BusyBox implementation, since that doesn't support the &quot;-p&quot; flag and otherwise ignores a process id on the command-line. This caused <i>TEST</i> failures on BusyBox systems such as Alpine Linux. [GH #17542 &lt;https://github.com/Perl/perl5/issues/17542&gt;]</li> <li><i>porting/globvar.t</i> now uses the more portable &quot;nm -P ...&quot; to fetch the names defined in an object file. The parsing of the names found in the object is now separated from processing them to handle the duplication between local and global definitions on AIX. [GH #21637 &lt;https://github.com/Perl/perl5/issues/21637&gt;]</li> <li>A test was added to <i>lib/locale_threads.t</i> that extensively stress tests locale handling. It turns out that the libc implementations on various platforms have bugs in this regard, including Linux, Windows, *BSD derivatives including Darwin, and others. Experimental versions of this test have been used in the past few years to find bugs in the Perl implementation and in those platforms, as well as to develop workarounds in the Perl implementation, where feasible, for the platform bugs. Multiple bug report tickets have been filed against platforms, and some have been fixed. The test checks that platforms that purport to support thread-safe locale handling actually do so (and that perl works properly on those that do; The read-only variable &quot;${^SAFE_LOCALES}&quot; is set to 1 if perl thinks the platform can handle this, whatever the platform's documentation says). <p>Also tested for is if the various locale categories can indeed be set independently to disparate locales. (An example of where you might want to do this is if you are a Western Canadian living and working in Holland. You likely will want to have the &quot;LC_MONETARY&quot; locale be set to where you are living, but have the other parts of your locale retain your native English values. Later, as you get a bit more comfortable with Dutch, and in order to communicate better with your colleagues, you might want to change &quot;LC_TIME&quot; and &quot;LC_NUMERIC&quot; to Dutch, while leaving &quot;LC_CTYPE&quot; and &quot;LC_COLLATE&quot; set to English indefinitely.)</p> </li> <li>The test <i>t/porting/libperl.t</i> will no longer run in maint releases. This test is sensitive to changes in the output of <i>nm</i> on various platforms, and tarballs aren't updated as we update this test in blead. [GH #21677 &lt;https://github.com/Perl/perl5/issues/21677&gt;]</li>
</ul> <h2>Platform Support</h2> <h3>New Platforms</h3>
<dl> 
<dt>Serenity OS</dt> 
<dd>Out of the box support for Serenity OS was added.</dd>
</dl> <h3>Platform-Specific Notes</h3>
<dl> 
<dt>Windows</dt> 
<dd>Eliminated several header build warnings under MSVC with &quot;/W4&quot; to reduce noise for embedders. [GH #21031 &lt;https://github.com/Perl/perl5/issues/21031&gt;] <p>Work around a bug in most 32-bit Mingw builds, where the generated code, including the code in the gcc support library, assumes 16-byte stack alignment, which 32-bit Windows does not preserve. [GH #21313 &lt;https://github.com/Perl/perl5/issues/21313&gt;]</p> <p>Enable &quot;copysign&quot;, &quot;signbit&quot;, &quot;acosh&quot;, &quot;asinh&quot;, &quot;atanh&quot;, &quot;exp2&quot;, &quot;tgamma&quot; in the bundled configuration used for MSVC. [GH #21610 &lt;https://github.com/Perl/perl5/issues/21610&gt;]</p> <p>The build process no longer supports Visual Studio 2013. This was failing to build at a very basic level and there have been no reports of such failures. [GH #21624 &lt;https://github.com/Perl/perl5/issues/21624&gt;]</p> </dd> 
<dt>Linux</dt> 
<dd>The hints file has been updated to handle the Intel oneAPI DPC++/C++ compiler.</dd> 
<dt>MacOS/Darwin</dt> 
<dd>Don't set &quot;MACOSX_DEPLOYMENT_TARGET&quot; when building on OS X 10.5. [GH #21367 &lt;https://github.com/Perl/perl5/issues/21367&gt;]</dd> 
<dt>VMS</dt> 
<dd>Fixed the configure &quot;installation prefix&quot; prompt to accept a string rather than yes/no. <p>Fixed compilation by defining proper value for &quot;perl_lc_all_category_positions_init&quot;.</p> <p>Increased buffer size when reading <i>config_H.SH</i> to fix compilation under clang.</p> </dd> 
<dt>Oracle Developer Studio (Solaris, Oracle Linux)</dt> 
<dd>Due to an apparent code generation bug, the default optimization level for the Oracle Developer Studio (formerly Sun Workshop) compiler is now &quot;-xO1&quot;. [GH #21535 &lt;https://github.com/Perl/perl5/issues/21535&gt;]</dd>
</dl> <h2>Internal Changes</h2>
<ul> <li>&quot;PERL_RC_STACK&quot; build option added. <p>This new build option is highly experimental and is not enabled by default. Perl can be built with it by using the <i>Configure</i> option &quot;-Accflags='-DPERL_RC_STACK'&quot;.</p> <p>It makes the argument stack bump the reference count of SVs pushed onto it. It is mostly functional, but currently slow and incomplete.</p> <p>It is intended in the long term that this build option will become the default option, and then finally the only option; but this will be many releases away.</p> <p>In particular, there is currently no support within XS code for using these new features. So under this build option, all XS functions are called via a backwards-compatibility wrapper which slows down such calls.</p> <p>In future releases, better support for XS code is intended to be added. It is expected that straightforward XS code will eventually be able to make use of a reference-counted stack without modification, with any heavy lifting being handled by the XS compiler (&quot;xsubpp&quot;) and the macros which it outputs. But code which implements <b>PP()</b> functions will eventually have to be modified to use a new PP API: <b>rpp_foo()</b> rather than <b>PUSHs()</b> etc. But this new API is not yet stable, nor has it yet been back-ported via &quot;Devel::PPPort&quot;.</p> <p>See perlguts for more details.</p> </li> <li>A new API function has been added that simplifies C (or XS) code that creates &quot;LISTOP&quot; optree fragments. newLISTOPn() is a variadic function that takes a &quot;NULL&quot;-terminated list of child op pointers, and constructs a new checked &quot;LISTOP&quot; to contain them all. This is simpler than creating a new plain &quot;OP_LIST&quot;, adding each child individually, and finally calling op_convert_list() in most code fragments.</li> <li>The eval_sv() API now accepts the &quot;G_USEHINTS&quot; flag, which uses the hints such as strict and features from &quot;PL_curcop&quot; instead of the default, which is to use default hints, e.g. no &quot;use vX.XX;&quot;, no strict, default features. <p>Beware if you use this flag in XS code: your evaluated code will need to support whatever strictness or features are in effect at the point your XS function is called.</p> <p>[GH #21415 &lt;https://github.com/Perl/perl5/issues/21415&gt;]</p> </li> <li>&quot;PERL_VERSION_LE&quot; has been fixed to properly check for &quot;less than or equal&quot; rather than &quot;less than&quot;.</li> <li>&quot;dAX&quot;, &quot;dITEMS&quot; and hence &quot;dXSARGS&quot; now declare &quot;AX&quot; and &quot;items&quot; as &quot;Stack_off_t&quot; rather than &quot;SSize_t&quot;. This reverts back to compatibility with pre-64-bit stack support for default builds of perl where &quot;Stack_off_t&quot; is &quot;I32&quot;. [GH #21782 &lt;https://github.com/Perl/perl5/issues/21782&gt;]</li> <li>A new function is now available to &quot;XS&quot; code, &quot;sv_langinfo&quot; in perlapi. This provides the same information as the existing &quot;Perl_langinfo8&quot; in perlapi, but returns an SV instead of a &quot;char *&quot;, so that programmers don't have to concern themselves with the UTF-8ness of the result. This new function is now the preferred interface for &quot;XS&quot; code to the <b><a href="/docs/linux/man/3-nl_langinfo/">nl_langinfo</a></b>(3) &quot;libc&quot; function. From Perl space, this information continues to be provided by the I18N::Langinfo module.</li> <li>glibc has an undocumented equivalent function to <b>querylocale()</b>, which our experience indicates is reliable. When this is function is used, it removes the need for perl to keep its own records, hence is more efficient and guaranteed to be accurate. Use of this function can be disabled by defining the &quot;NO_NL_LOCALE_NAME&quot; build option</li>
</ul> <h2>Selected Bug Fixes</h2>
<ul> <li>The delimiter &quot;SYRIAC COLON SKEWED LEFT/RIGHT&quot; pair has been removed from the ones recognized by the &quot;extra_paired_delimiters&quot; feature. (See &quot;Quote and Quote-like Operators&quot; in perlop.) This is because those characters are normally written right-to-left, and this could be visually confusing [GH #22228 &lt;https://github.com/Perl/perl5/issues/22228&gt;]. The change was actually to forbid any right-to-left delimiters, but this pair is the only current instance that meets this criterion. By policy, this change means that the &quot;extra_paired_delimiters&quot; feature cannot be considered to have been stable long enough for its experimental status to be removed.</li> <li>&quot;use 5.36;&quot; or later didn't enable the post parse reporting of Name &quot;%s::%s&quot; used only once: possible typo warnings when enabling warnings. [GH #21271 &lt;https://github.com/Perl/perl5/issues/21271&gt;]</li> <li>Fix a crash or assertion when cleaning up a closure that refers to an outside &quot;our&quot; sub. [GH #21067 &lt;https://github.com/Perl/perl5/issues/21067&gt;]</li> <li>Fixed a number of issues where &quot;I32&quot; was used as a string offset or size rather than &quot;SSize_t&quot; or &quot;STRLEN&quot;/&quot;size_t&quot; [GH #21012 &lt;https://github.com/Perl/perl5/issues/21012&gt;]</li> <li>&quot;~$str&quot; when $str was more than 2GB in size would do nothing or produce an incomplete result.</li> <li>String repeat, &quot;$str x $count&quot;, didn't handle $str over 2GB in size, throwing an error. Now such strings are repeated.</li> <li>Complex substitution after the 2GB point in a string could access incorrect or invalid offsets in the string.</li> <li><b>sv_utf8_decode()</b> would truncate the SVs <b>pos()</b> value. This wasn't visible via <b>utf8::decode()</b>.</li> <li>When compiling a constant folded hash key, the length was truncated when creating the shared SV. Since hash keys over 2GB are not supported, throw a compilation error instead.</li> <li><b>msgrcv()</b> incorrectly called get magic on the buffer SV and failed to call set magic on completion. [GH #21012 &lt;https://github.com/Perl/perl5/issues/21012&gt;]</li> <li><b>msgrcv()</b> used the size parameter to resize the buffer before validating it. [GH #21012 &lt;https://github.com/Perl/perl5/issues/21012&gt;]</li> <li>Inheriting from a class that was hierarchically an ancestor of the new class, eg. &quot; class A::B :isa(A) { ... } &quot;, would not attempt to load the parent class. [GH #21332 &lt;https://github.com/Perl/perl5/issues/21332&gt;]</li> <li>Declared references can now be used with &quot;state&quot; variables. [GH #21351 &lt;https://github.com/Perl/perl5/issues/21351&gt;]</li> <li>Trailing elements in an &quot;unshift&quot;ed and resized array will now always be initialized. [GH #21265 &lt;https://github.com/Perl/perl5/issues/21265&gt;]</li> <li>Make &quot;use 5.036&quot; respect the -X flag <p>perl's -X flag disables all warnings globally, but «use 5.036» didn't respect that until now. [GH #21431 &lt;https://github.com/Perl/perl5/issues/21431&gt;]</p> </li> <li>Fixed an OP leak when an error was produced for initializer for a class field. [GH #20812 &lt;https://github.com/Perl/perl5/issues/20812&gt;]</li> <li>Fixed a leak of the return value when smartmatching against a code reference.</li> <li>Fixed a slowdown in repeated substitution replacements using special variables, such as &quot;s/....x$1/g&quot;. It actually makes all string concatenations involving such &quot;magic&quot; variables less slow, but the slowdown was more noticeable on repeated substitutions due to extra memory usage that was only freed after the last iteration. The slowdown started in perl 5.28.0 - which generally sped up string concatenation but slowed down when using special variables. [GH #21360 &lt;https://github.com/Perl/perl5/issues/21360&gt;]</li> <li>Lexical names from the enclosing scope in a lexical sub or closure weren't visible to code executed by calling &quot;eval EXPR;&quot; from the &quot;DB&quot; package. This was introduced in 5.18 in an attempt to prevent subs from retaining a reference to their outer scope, but this broke the special behaviour of &quot;eval EXPR;&quot; in package DB. <p>This incidentally fixed a TODO test for &quot;B::Deparse&quot;. [GH #19370 &lt;https://github.com/Perl/perl5/pull/19370&gt;]</p> </li> <li>Optionally support an argument stack over 2**32 entries on 64-bit platforms. This requires 32GB of memory just for the argument stack pointers itself, so you will require a significantly more memory to take advantage of this. <p>To enable this add &quot;-Accflags=-DPERL_STACK_OFFSET_SSIZET&quot; or equivalent to the &quot;Configure&quot; command-line.</p> <p>[GH #20917 &lt;https://github.com/Perl/perl5/issues/20917&gt;] [GH #21523 &lt;https://github.com/Perl/perl5/issues/21523&gt;]</p> </li> <li>Fixed various problems with <b>join()</b> where modifications to the separator could be handled inconsistently, or could access released memory. Changes to the separator from magic or overloading for values in the &quot;LIST&quot; no longer have an effect on the resulting joined string. [GH #21458 &lt;https://github.com/Perl/perl5/issues/21458&gt;]</li> <li>Don't clear the integer flag &quot;IOK&quot; from lines in the &quot;@{&quot;_&lt;$sourcefile&quot;}&quot; array when a &quot;dbstate&quot; op is removed for that line. This was broken when fixing [GH #19198 &lt;https://github.com/Perl/perl5/issues/19198&gt;]. [GH #21564 &lt;https://github.com/Perl/perl5/issues/21564&gt;]</li> <li>Many bug fixes have been made for using locales under threads and in embedded perls. And workarounds for libc bugs have been added. As a result thread-safe locale handling is now the default under OpenBSD, and MingW when compiled with UCRT. <p>However, testing has shown that Darwin's implementation of thread-safe locale handling has bugs. So now Perl doesn't attempt to use the thread-safe operations when compiled on Darwin.</p> <p>As before, you can check to see if your program is running with thread-safe locales by checking if the value of &quot;${^SAFE_LOCALES}&quot; is 1.</p> </li> <li>Various bugs have been fixed when perl is configured with &quot;-Accflags=-DNO_LOCALE_NUMERIC&quot; or any other locale category (or categories).</li> <li>Not all locale categories need be set to the same locale. Perl now works around bugs in the libc implementations of locale handling on some platforms that previously could result in mojibake.</li> <li>&quot;LC_ALL&quot; is represented in one of two ways when not all locale categories are set to the same locale. On some platforms, such as Linux and Windows, the representation is of the form of a series of 'category=locale-name' pairs. On other platforms, such as *BSD, the representation is positional like &quot;<i>name1</i> / <i>name2</i> / ... &quot;. <i>name1</i> is always for a particular category as defined by the platform, as are the other names. The sequence that separates the names (the &quot; / &quot; above) also varies by platform. Previously, perl had problems with platforms that used the positional notation. This is now fixed.</li> <li>A bug has been fixed in the regexp engine with an optimisation that applies to the &quot;+&quot; quantifier where it was followed by a &quot;(*SKIP)&quot; pattern. <p>[GH #21534 &lt;https://github.com/Perl/perl5/issues/21534&gt;]</p> </li> <li>The tmps (mortal) stack now grows exponentially. Previously it grew linearly, so if it was growing incrementally, such as through many calls to <b>sv_2mortal()</b>, on a system where <b>realloc()</b> is O(size), the performance would be O(n*n). With exponential grows this changes to amortized O(n). [GH #21654 &lt;https://github.com/Perl/perl5/issues/21654&gt;]</li> <li>Lexical subs now have a new stub in the pad for each recursive call into the containing function. This fixes two problems:</li>
</ul> <ul> <li>If the lexical sub called the containing function, a &quot;Can't undef active subroutine&quot; error would be thrown. For example:  <pre>    use v5.36.0;
    sub outer($oc) {
        my sub inner ($c) {
             outer($c-1) if $c; # Can't undef active subroutine
        }
        inner($oc);
    }
    outer(2);
    </pre> <p>[GH #18606 &lt;https://github.com/Perl/perl5/issues/18606&gt;]</p> </li> <li>If the lexical sub was called from a recursive call into the containing function, this would overwrite the bindings to the closed over variables in the lexical sub, so calls into the lexical sub from the outer recursive call would have access to the variables from the inner recursive call:  <pre>    use v5.36.0;
    sub outer ($x) {
        my sub inner ($label) {
            say &quot;$label $x&quot;;
        }
        inner(&quot;first&quot;);
        outer(&quot;inner&quot;) if $x eq &quot;outer&quot;;
        # this call to inner() sees the wrong $x
        inner(&quot;second&quot;);
    }
    outer(&quot;outer&quot;);
    </pre> <p>[GH #21987 &lt;https://github.com/Perl/perl5/issues/21987&gt;]</p> </li>
</ul> 
<ul> <li><b>prepare_export_lexical()</b> was separately saving &quot;PL_comppad&quot; and &quot;PL_curpad&quot;, this could result in &quot;PL_curpad&quot; being restored to a no longer valid value, resulting in a panic when importing lexicals in some cases. [GH #21981 &lt;https://github.com/Perl/perl5/issues/21981&gt;]</li> <li>A string <b>eval()</b> operation in the scope of a &quot;use VERSION&quot; declaration would sometimes emit spurious &quot;Downgrading a use VERSION declaration&quot; warnings due to an inconsistency in the way the version number was stored. This is now fixed. [GH #22121 &lt;https://github.com/Perl/perl5/issues/22121&gt;]</li>
</ul> <h2>Known Problems</h2>
<dl> 
<dt>•</dt> 
<dd>perlivp is missing streamzip on Windows <p>The &quot;streamzip&quot; utility does not get installed on Windows but should get installed.</p> </dd>
</dl> <h2>Errata From Previous Releases</h2>
<dl> 
<dt>•</dt> 
<dd>perl5300delta has been updated to include the removal of the &quot;arybase&quot; module that happened at the same time as the removal of $[.</dd>
</dl> <h2>Acknowledgements</h2>
<p>Perl 5.40.0 represents approximately 11 months of development since Perl 5.38.0 and contains approximately 160,000 lines of changes across 1,500 files from 75 authors.</p>
<p>Excluding auto-generated files, documentation and release tools, there were approximately 110,000 lines of changes to 1,200 .pm, .t, .c and .h files.</p>
<p>Perl continues to flourish into its fourth decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.40.0:</p>
<p>Abe Timmerman, Alexander Kanavin, Amory Meltzer, Aristotle Pagaltzis, Arne Johannessen, Beckett Normington, Bernard Quatermass, Bernd, Bruno Meneguele, Chad Granum, Chris 'BinGOs' Williams, Christoph Lamprecht, Craig A. Berry, Dagfinn Ilmari Mannsåker, Dan Book, Dan Church, Daniel Böhmer, Dan Jacobson, Dan Kogai, David Golden, David Mitchell, E. Choroba, Elvin Aslanov, Erik Huelsmann, Eugen Konkov, Gianni Ceccarelli, Graham Knop, Greg Kennedy, guoguangwu, Hauke D, H.Merijn Brand, Hugo van der Sanden, iabyn, Jake Hamby, Jakub Wilk, James E Keenan, James Raspass, Joe McMahon, Johan Vromans, John Karr, Karen Etheridge, Karl Williamson, Leon Timmermans, Lukas Mai, Marco Fontani, Marek Rouchal, Martijn Lievaart, Mathias Kende, Matthew Horsfall, Max Maischein, Nicolas Mendoza, Nicolas R, OpossumPetya, Paul Evans, Paul Marquess, Peter John Acklam, Philippe Bruhat (BooK), Raul E Rangel, Renee Baecker, Ricardo Signes, Richard Leach, Scott Baker, Sevan Janiyan, Sisyphus, Steve Hay, TAKAI Kousuke, Todd Rinaldo, Tomasz Konojacki, Tom Hughes, Tony Cook, William Lyu, x-yuri, Yves Orton, Zakariyya Mughal, Дилян Палаузов.</p>
<p>The list above is almost certainly incomplete as it is automatically generated from version control history. In particular, it does not include the names of the (very much appreciated) contributors who reported issues to the Perl bug tracker.</p>
<p>Many of the changes included in this version originated in the CPAN modules included in Perl's core. We're grateful to the entire CPAN community for helping Perl to flourish.</p>
<p>For a more complete list of all of Perl's historical contributors, please see the <i>AUTHORS</i> file in the Perl source distribution.</p> <h2>Reporting Bugs</h2>
<p>If you find what you think is a bug, you might check the perl bug database at &lt;https://github.com/Perl/perl5/issues&gt;. There may also be information at &lt;https://www.perl.org/&gt;, the Perl Home Page.</p>
<p>If you believe you have an unreported bug, please open an issue at &lt;https://github.com/Perl/perl5/issues&gt;. Be sure to trim your bug down to a tiny but sufficient test case.</p>
<p>If the bug you are reporting has security implications which make it inappropriate to send to a public issue tracker, then see &quot;SECURITY VULNERABILITY CONTACT INFORMATION&quot; in perlsec for details of how to report the issue.</p> <h2>Give Thanks</h2>
<p>If you wish to thank the Perl 5 Porters for the work we had done in Perl 5, you can do so by running the &quot;perlthanks&quot; program:</p>

<pre>    perlthanks
</pre>
<p>This will send an email to the Perl 5 Porters list with your show of thanks.</p> <h2>SEE ALSO</h2>
<p>The <i>Changes</i> file for an explanation of how to view exhaustive details on what changed.</p>
<p>The <i>INSTALL</i> file for how to build Perl.</p>
<p>The <i>README</i> file for general stuff.</p>
<p>The <i>Artistic</i> and <i>Copying</i> files for copyright information.</p>
