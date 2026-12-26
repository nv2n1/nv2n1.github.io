---

title: "perl588delta(1)"
name: "perl588delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl588delta/"
description: "perl588delta – what is new for perl v5.8.8"
---

<p>perl588delta – what is new for perl v5.8.8</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.8.7 release and the 5.8.8 release.</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with 5.8.7. If any exist, they are bugs and reports are welcome.</p> <h2>Core Enhancements</h2>
<dl> 
<dt>•</dt> 
<dd>&quot;chdir&quot;, &quot;chmod&quot; and &quot;chown&quot; can now work on filehandles as well as filenames, if the system supports respectively &quot;fchdir&quot;, &quot;fchmod&quot; and &quot;fchown&quot;, thanks to a patch provided by Gisle Aas.</dd>
</dl> <h2>Modules and Pragmata</h2>
<dl> 
<dt>•</dt> 
<dd>&quot;Attribute::Handlers&quot; upgraded to version 0.78_02</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Documentation typo fix</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;attrs&quot; upgraded to version 1.02</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Internal cleanup only</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;autouse&quot; upgraded to version 1.05</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Simplified implementation</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;B&quot; upgraded to version 1.09_01</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The inheritance hierarchy of the &quot;B::&quot; modules has been corrected; &quot;B::NV&quot; now inherits from &quot;B::SV&quot; (instead of &quot;B::IV&quot;).</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;blib&quot; upgraded to version 1.03</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Documentation typo fix</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;ByteLoader&quot; upgraded to version 0.06</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Internal cleanup</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;CGI&quot; upgraded to version 3.15</dd>
</dl> <ul> <li>Extraneous &quot;?&quot; from self_url() removed</li> <li>scrolling_list() select attribute fixed</li> <li>&quot;virtual_port&quot; now works properly with the https protocol</li> <li>upload_hook() and append() now works in function-oriented mode</li> <li>&quot;POST_MAX&quot; doesn't cause the client to hang any more</li> <li>Automatic tab indexes are now disabled and new &quot;-tabindex&quot; pragma has been added to turn automatic indexes back on</li> <li>end_form() doesn't emit empty (and non-validating) &quot;&lt;div&gt;&quot;</li> <li>&quot;CGI::Carp&quot; works better in certain mod_perl configurations</li> <li>Setting $CGI::TMPDIRECTORY is now effective</li> <li>Enhanced documentation</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;charnames&quot; upgraded to version 1.05</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>viacode() now accept hex strings and has been optimized.</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;CPAN&quot; upgraded to version 1.76_02</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>1 minor bug fix for Win32</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;Cwd&quot; upgraded to version 3.12</dd>
</dl> <ul> <li>canonpath() on Win32 now collapses <i>foo\..</i> sections correctly.</li> <li>Improved behaviour on Symbian OS.</li> <li>Enhanced documentation and typo fixes</li> <li>Internal cleanup</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;Data::Dumper&quot; upgraded to version 2.121_08</dd>
</dl> <ul> <li>A problem where &quot;Data::Dumper&quot; would sometimes update the iterator state of hashes has been fixed</li> <li>Numeric labels now work</li> <li>Internal cleanup</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;DB&quot; upgraded to version 1.01</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>A problem where the state of the regexp engine would sometimes get clobbered when running under the debugger has been fixed.</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;DB_File&quot; upgraded to version 1.814</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Adds support for Berkeley DB 4.4.</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;Devel::DProf&quot; upgraded to version 20050603.00</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Internal cleanup</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;Devel::Peek&quot; upgraded to version 1.03</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Internal cleanup</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;Devel::PPPort&quot; upgraded to version 3.06_01</dd>
</dl> <ul> <li>&quot;--compat-version&quot; argument checking has been improved</li> <li>Files passed on the command line are filtered by default</li> <li>&quot;--nofilter&quot; option to override the filtering has been added</li> <li>Enhanced documentation</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;diagnostics&quot; upgraded to version 1.15</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Documentation typo fix</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;Digest&quot; upgraded to version 1.14</dd>
</dl> <ul> <li>The constructor now knows which module implements SHA-224</li> <li>Documentation tweaks and typo fixes</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;Digest::MD5&quot; upgraded to version 2.36</dd>
</dl> <ul> <li>&quot;XSLoader&quot; is now used for faster loading</li> <li>Enhanced documentation including MD5 weaknesses discovered lately</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;Dumpvalue&quot; upgraded to version 1.12</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Documentation fix</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;DynaLoader&quot; upgraded but unfortunately we're not able to increment its version number :-(</dd>
</dl> <ul> <li>Implements &quot;dl_unload_file&quot; on Win32</li> <li>Internal cleanup</li> <li>&quot;XSLoader&quot; 0.06 incorporated; small optimisation for calling bootstrap_inherit() and documentation enhancements.</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;Encode&quot; upgraded to version 2.12</dd>
</dl> <ul> <li>A coderef is now acceptable for &quot;CHECK&quot;!</li> <li>3 new characters added to the ISO-8859-7 encoding</li> <li>New encoding &quot;MIME-Header-ISO_2022_JP&quot; added</li> <li>Problem with partial characters and encoding(utf-8-strict) fixed.</li> <li>Documentation enhancements and typo fixes</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;English&quot; upgraded to version 1.02</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>the $COMPILING variable has been added</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;ExtUtils::Constant&quot; upgraded to version 0.17</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Improved compatibility with older versions of perl</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;ExtUtils::MakeMaker&quot; upgraded to version 6.30 (was 6.17)</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Too much to list here; see &lt;http://search.cpan.org/dist/ExtUtils-MakeMaker/Changes&gt;</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;File::Basename&quot; upgraded to version 2.74, with changes contributed by Michael Schwern.</dd>
</dl> <ul> <li>Documentation clarified and errors corrected.</li> <li>&quot;basename&quot; now strips trailing path separators before processing the name.</li> <li>&quot;basename&quot; now returns &quot;/&quot; for parameter &quot;/&quot;, to make &quot;basename&quot; consistent with the shell utility of the same name.</li> <li>The suffix is no longer stripped if it is identical to the remaining characters in the name, again for consistency with the shell utility.</li> <li>Some internal code cleanup.</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;File::Copy&quot; upgraded to version 2.09</dd>
</dl> <ul> <li>Copying a file onto itself used to fail.</li> <li>Moving a file between file systems now preserves the access and modification time stamps</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;File::Find&quot; upgraded to version 1.10</dd>
</dl> <ul> <li>Win32 portability fixes</li> <li>Enhanced documentation</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;File::Glob&quot; upgraded to version 1.05</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Internal cleanup</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;File::Path&quot; upgraded to version 1.08</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>&quot;mkpath&quot; now preserves &quot;errno&quot; when &quot;mkdir&quot; fails</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;File::Spec&quot; upgraded to version 3.12</dd>
</dl> <ul> <li>&quot;File::Spec-&gt;rootdir()&quot; now returns &quot;\&quot; on Win32, instead of &quot;/&quot;</li> <li>$^O could sometimes become tainted. This has been fixed.</li> <li>&quot;canonpath&quot; on Win32 now collapses &quot;foo/..&quot; (or &quot;foo\..&quot;) sections correctly, rather than doing the &quot;misguided&quot; work it was previously doing. Note that &quot;canonpath&quot; on Unix still does <b>not</b> collapse these sections, as doing so would be incorrect.</li> <li>Some documentation improvements</li> <li>Some internal code cleanup</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;FileCache&quot; upgraded to version 1.06</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>POD formatting errors in the documentation fixed</dd>
</dl> 
<ul> <li>&quot;Filter::Simple&quot; upgraded to version 0.82</li> <li>&quot;FindBin&quot; upgraded to version 1.47</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Now works better with directories where access rights are more restrictive than usual.</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;GDBM_File&quot; upgraded to version 1.08</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Internal cleanup</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;Getopt::Long&quot; upgraded to version 2.35</dd>
</dl> <ul> <li>&quot;prefix_pattern&quot; has now been complemented by a new configuration option &quot;long_prefix_pattern&quot; that allows the user to specify what prefix patterns should have long option style semantics applied.</li> <li>Options can now take multiple values at once (experimental)</li> <li>Various bug fixes</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;if&quot; upgraded to version 0.05</dd>
</dl> <ul> <li>Give more meaningful error messages from &quot;if&quot; when invoked with a condition in list context.</li> <li>Restore backwards compatibility with earlier versions of perl</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;IO&quot; upgraded to version 1.22</dd>
</dl> <ul> <li>Enhanced documentation</li> <li>Internal cleanup</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;IPC::Open2&quot; upgraded to version 1.02</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Enhanced documentation</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;IPC::Open3&quot; upgraded to version 1.02</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Enhanced documentation</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;List::Util&quot; upgraded to version 1.18 (was 1.14)</dd>
</dl> <ul> <li>Fix pure-perl version of &quot;refaddr&quot; to avoid blessing an un-blessed reference</li> <li>Use &quot;XSLoader&quot; for faster loading</li> <li>Fixed various memory leaks</li> <li>Internal cleanup and portability fixes</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;Math::Complex&quot; upgraded to version 1.35</dd>
</dl> <ul> <li>&quot;atan2(0, i)&quot; now works, as do all the (computable) complex argument cases</li> <li>Fixes for certain bugs in &quot;make&quot; and &quot;emake&quot;</li> <li>Support returning the <i>k</i>th root directly</li> <li>Support &quot;[2,-3pi/8]&quot; in &quot;emake&quot;</li> <li>Support &quot;inf&quot; for &quot;make&quot;/&quot;emake&quot;</li> <li>Document &quot;make&quot;/&quot;emake&quot; more visibly</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;Math::Trig&quot; upgraded to version 1.03</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Add more great circle routines: &quot;great_circle_waypoint&quot; and &quot;great_circle_destination&quot;</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;MIME::Base64&quot; upgraded to version 3.07</dd>
</dl> <ul> <li>Use &quot;XSLoader&quot; for faster loading</li> <li>Enhanced documentation</li> <li>Internal cleanup</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;NDBM_File&quot; upgraded to version 1.06</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Enhanced documentation</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;ODBM_File&quot; upgraded to version 1.06</dd>
</dl> <ul> <li>Documentation typo fixed</li> <li>Internal cleanup</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;Opcode&quot; upgraded to version 1.06</dd>
</dl> <ul> <li>Enhanced documentation</li> <li>Internal cleanup</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;open&quot; upgraded to version 1.05</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Enhanced documentation</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;overload&quot; upgraded to version 1.04</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Enhanced documentation</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;PerlIO&quot; upgraded to version 1.04</dd>
</dl> <ul> <li>&quot;PerlIO::via&quot; iterate over layers properly now</li> <li>&quot;PerlIO::scalar&quot; understands &quot;$/ = &quot;&quot;&quot; now</li> <li>encoding(utf-8-strict) with partial characters now works</li> <li>Enhanced documentation</li> <li>Internal cleanup</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;Pod::Functions&quot; upgraded to version 1.03</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Documentation typos fixed</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;Pod::Html&quot; upgraded to version 1.0504</dd>
</dl> <ul> <li>HTML output will now correctly link to &quot;=item&quot;s on the same page, and should be valid XHTML.</li> <li>Variable names are recognized as intended</li> <li>Documentation typos fixed</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;Pod::Parser&quot; upgraded to version 1.32</dd>
</dl> <ul> <li>Allow files that start with &quot;=head&quot; on the first line</li> <li>Win32 portability fix</li> <li>Exit status of &quot;pod2usage&quot; fixed</li> <li>New &quot;-noperldoc&quot; switch for &quot;pod2usage&quot;</li> <li>Arbitrary URL schemes now allowed</li> <li>Documentation typos fixed</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;POSIX&quot; upgraded to version 1.09</dd>
</dl> <ul> <li>Documentation typos fixed</li> <li>Internal cleanup</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;re&quot; upgraded to version 0.05</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Documentation typo fixed</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;Safe&quot; upgraded to version 2.12</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Minor documentation enhancement</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;SDBM_File&quot; upgraded to version 1.05</dd>
</dl> <ul> <li>Documentation typo fixed</li> <li>Internal cleanup</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;Socket&quot; upgraded to version 1.78</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Internal cleanup</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;Storable&quot; upgraded to version 2.15</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>This includes the &quot;STORABLE_attach&quot; hook functionality added by Adam Kennedy, and more frugal memory requirements when storing under &quot;ithreads&quot;, by using the &quot;ithreads&quot; cloning tracking code.</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;Switch&quot; upgraded to version 2.10_01</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Documentation typos fixed</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;Sys::Syslog&quot; upgraded to version 0.13</dd>
</dl> <ul> <li>Now provides numeric macros and meaningful &quot;Exporter&quot; tags.</li> <li>No longer uses &quot;Sys::Hostname&quot; as it may provide useless values in unconfigured network environments, so instead uses &quot;INADDR_LOOPBACK&quot; directly.</li> <li>syslog() now uses local timestamp.</li> <li>setlogmask() now behaves like its C counterpart.</li> <li>setlogsock() will now croak() as documented.</li> <li>Improved error and warnings messages.</li> <li>Improved documentation.</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;Term::ANSIColor&quot; upgraded to version 1.10</dd>
</dl> <ul> <li>Fixes a bug in &quot;colored&quot; when $EACHLINE is set that caused it to not color lines consisting solely of 0 (literal zero).</li> <li>Improved tests.</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;Term::ReadLine&quot; upgraded to version 1.02</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Documentation tweaks</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;Test::Harness&quot; upgraded to version 2.56 (was 2.48)</dd>
</dl> <ul> <li>The &quot;Test::Harness&quot; timer is now off by default.</li> <li>Now shows elapsed time in milliseconds.</li> <li>Various bug fixes</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;Test::Simple&quot; upgraded to version 0.62 (was 0.54)</dd>
</dl> <ul> <li>is_deeply() no longer fails to work for many cases</li> <li>Various minor bug fixes</li> <li>Documentation enhancements</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;Text::Tabs&quot; upgraded to version 2005.0824</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Provides a faster implementation of &quot;expand&quot;</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;Text::Wrap&quot; upgraded to version 2005.082401</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Adds $Text::Wrap::separator2, which allows you to preserve existing newlines but add line-breaks with some other string.</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;threads&quot; upgraded to version 1.07</dd>
</dl> <ul> <li>&quot;threads&quot; will now honour &quot;no warnings 'threads'&quot;</li> <li>A thread's interpreter is now freed after &quot;$t-&gt;join()&quot; rather than after &quot;undef $t&quot;, which should fix some &quot;ithreads&quot; memory leaks. (Fixed by Dave Mitchell)</li> <li>Some documentation typo fixes.</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;threads::shared&quot; upgraded to version 0.94</dd>
</dl> <ul> <li>Documentation changes only</li> <li>Note: An improved implementation of &quot;threads::shared&quot; is available on CPAN - this will be merged into 5.8.9 if it proves stable.</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;Tie::Hash&quot; upgraded to version 1.02</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Documentation typo fixed</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;Time::HiRes&quot; upgraded to version 1.86 (was 1.66)</dd>
</dl> <ul> <li>clock_nanosleep() and clock() functions added</li> <li>Support for the POSIX clock_gettime() and clock_getres() has been added</li> <li>Return &quot;undef&quot; or an empty list if the C gettimeofday() function fails</li> <li>Improved &quot;nanosleep&quot; detection</li> <li>Internal cleanup</li> <li>Enhanced documentation</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;Unicode::Collate&quot; upgraded to version 0.52</dd>
</dl> <ul> <li>Now implements UCA Revision 14 (based on Unicode 4.1.0).</li> <li>&quot;Unicode::Collate-&gt;new&quot; method no longer overwrites user's $_</li> <li>Enhanced documentation</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;Unicode::UCD&quot; upgraded to version 0.24</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Documentation typos fixed</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;User::grent&quot; upgraded to version 1.01</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Documentation typo fixed</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;utf8&quot; upgraded to version 1.06</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Documentation typos fixed</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;vmsish&quot; upgraded to version 1.02</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Documentation typos fixed</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;warnings&quot; upgraded to version 1.05</dd>
</dl> <ul> <li>Gentler messing with &quot;Carp::&quot; internals</li> <li>Internal cleanup</li> <li>Documentation update</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;Win32&quot; upgraded to version 0.2601</dd>
</dl> <ul> <li>Provides Windows Vista support to &quot;Win32::GetOSName&quot;</li> <li>Documentation enhancements</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;XS::Typemap&quot; upgraded to version 0.02</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Internal cleanup</dd>
</dl>  <h2>Utility Changes</h2> <h3>&quot;h2xs&quot; enhancements</h3>
<p>&quot;h2xs&quot; implements new option &quot;--use-xsloader&quot; to force use of &quot;XSLoader&quot; even in backwards compatible modules.</p>
<p>The handling of authors' names that had apostrophes has been fixed.</p>
<p>Any enums with negative values are now skipped.</p> <h3>&quot;perlivp&quot; enhancements</h3>
<p>&quot;perlivp&quot; implements new option &quot;-a&quot; and will not check for <i>*.ph</i> files by default any more. Use the &quot;-a&quot; option to run <i>all</i> tests.</p> <h2>New Documentation</h2>
<p>The perlglossary manpage is a glossary of terms used in the Perl documentation, technical and otherwise, kindly provided by O'Reilly Media, inc.</p> <h2>Performance Enhancements</h2>
<ul> <li>Weak reference creation is now <i>O(1)</i> rather than <i>O(n)</i>, courtesy of Nicholas Clark. Weak reference deletion remains <i>O(n)</i>, but if deletion only happens at program exit, it may be skipped completely.</li> <li>Salvador Fandiño provided improvements to reduce the memory usage of &quot;sort&quot; and to speed up some cases.</li> <li>Jarkko Hietaniemi and Andy Lester worked to mark as much data as possible in the C source files as &quot;static&quot;, to increase the proportion of the executable file that the operating system can share between process, and thus reduce real memory usage on multi-user systems.</li>
</ul> <h2>Installation and Configuration Improvements</h2>
<p>Parallel makes should work properly now, although there may still be problems if &quot;make test&quot; is instructed to run in parallel.</p>
<p>Building with Borland's compilers on Win32 should work more smoothly. In particular Steve Hay has worked to side step many warnings emitted by their compilers and at least one C compiler internal error.</p>
<p>&quot;Configure&quot; will now detect &quot;clearenv&quot; and &quot;unsetenv&quot;, thanks to a patch from Alan Burlison. It will also probe for &quot;futimes&quot; and whether &quot;sprintf&quot; correctly returns the length of the formatted string, which will both be used in perl 5.8.9.</p>
<p>There are improved hints for next-3.0, vmesa, IX, Darwin, Solaris, Linux, DEC/OSF, HP-UX and MPE/iX</p>
<p>Perl extensions on Windows now can be statically built into the Perl DLL, thanks to a work by Vadim Konovalov. (This improvement was actually in 5.8.7, but was accidentally omitted from perl587delta).</p> <h2>Selected Bug Fixes</h2> <h3>no warnings 'category' works correctly with -w</h3>
<p>Previously when running with warnings enabled globally via &quot;-w&quot;, selective disabling of specific warning categories would actually turn off all warnings. This is now fixed; now &quot;no warnings 'io';&quot; will only turn off warnings in the &quot;io&quot; class. Previously it would erroneously turn off all warnings.</p>
<p>This bug fix may cause some programs to start correctly issuing warnings.</p> <h3>Remove over-optimisation</h3>
<p>Perl 5.8.4 introduced a change so that assignments of &quot;undef&quot; to a scalar, or of an empty list to an array or a hash, were optimised away. As this could cause problems when &quot;goto&quot; jumps were involved, this change has been backed out.</p> <h3><b>sprintf()</b> fixes</h3>
<p>Using the <b>sprintf()</b> function with some formats could lead to a buffer overflow in some specific cases. This has been fixed, along with several other bugs, notably in bounds checking.</p>
<p>In related fixes, it was possible for badly written code that did not follow the documentation of &quot;Sys::Syslog&quot; to have formatting vulnerabilities. &quot;Sys::Syslog&quot; has been changed to protect people from poor quality third party code.</p> <h3>Debugger and Unicode slowdown</h3>
<p>It had been reported that running under perl's debugger when processing Unicode data could cause unexpectedly large slowdowns. The most likely cause of this was identified and fixed by Nicholas Clark.</p> <h3>Smaller fixes</h3>
<ul> <li>&quot;FindBin&quot; now works better with directories where access rights are more restrictive than usual.</li> <li>Several memory leaks in ithreads were closed. An improved implementation of &quot;threads::shared&quot; is available on CPAN - this will be merged into 5.8.9 if it proves stable.</li> <li>Trailing spaces are now trimmed from $! and $^E.</li> <li>Operations that require perl to read a process's list of groups, such as reads of $( and $), now dynamically allocate memory rather than using a fixed sized array. The fixed size array could cause C stack exhaustion on systems configured to use large numbers of groups.</li> <li>&quot;PerlIO::scalar&quot; now works better with non-default $/ settings.</li> <li>You can now use the &quot;x&quot; operator to repeat a &quot;qw//&quot; list. This used to raise a syntax error.</li> <li>The debugger now traces correctly execution in eval(&quot;&quot;)uated code that contains #line directives.</li> <li>The value of the &quot;open&quot; pragma is no longer ignored for three-argument opens.</li> <li>The optimisation of &quot;for (reverse @a)&quot; introduced in perl 5.8.6 could misbehave when the array had undefined elements and was used in LVALUE context. Dave Mitchell provided a fix.</li> <li>Some case insensitive matches between UTF-8 encoded data and 8 bit regexps, and vice versa, could give malformed character warnings. These have been fixed by Dave Mitchell and Yves Orton.</li> <li>&quot;lcfirst&quot; and &quot;ucfirst&quot; could corrupt the string for certain cases where the length UTF-8 encoding of the string in lower case, upper case or title case differed. This was fixed by Nicholas Clark.</li> <li>Perl will now use the C library calls &quot;unsetenv&quot; and &quot;clearenv&quot; if present to delete keys from %ENV and delete %ENV entirely, thanks to a patch from Alan Burlison.</li>
</ul> <h2>New or Changed Diagnostics</h2> <h3>Attempt to set length of freed array</h3>
<p>This is a new warning, produced in situations such as this:</p>

<pre>    $r = do {my @a; \$#a};
    $$r = 503;
</pre> <h3>Non-string passed as bitmask</h3>
<p>This is a new warning, produced when number has been passed as an argument to <b>select()</b>, instead of a bitmask.</p>

<pre>    # Wrong, will now warn
    $rin = fileno(STDIN);
    ($nfound,$timeleft) = select($rout=$rin, undef, undef, $timeout);
    
    # Should be
    $rin = '';
    vec($rin,fileno(STDIN),1) = 1;
    ($nfound,$timeleft) = select($rout=$rin, undef, undef, $timeout);
</pre> <h3>Search pattern not terminated or ternary operator parsed as search pattern</h3>
<p>This syntax error indicates that the lexer couldn't find the final delimiter of a &quot;?PATTERN?&quot; construct. Mentioning the ternary operator in this error message makes it easier to diagnose syntax errors.</p> <h2>Changed Internals</h2>
<p>There has been a fair amount of refactoring of the &quot;C&quot; source code, partly to make it tidier and more maintainable. The resulting object code and the &quot;perl&quot; binary may well be smaller than 5.8.7, in particular due to a change contributed by Dave Mitchell which reworked the warnings code to be significantly smaller. Apart from being smaller and possibly faster, there should be no user-detectable changes.</p>
<p>Andy Lester supplied many improvements to determine which function parameters and local variables could actually be declared &quot;const&quot; to the C compiler. Steve Peters provided new *_set macros and reworked the core to use these rather than assigning to macros in LVALUE context.</p>
<p>Dave Mitchell improved the lexer debugging output under &quot;-DT&quot;</p>
<p>Nicholas Clark changed the string buffer allocation so that it is now rounded up to the next multiple of 4 (or 8 on platforms with 64 bit pointers). This should reduce the number of calls to &quot;realloc&quot; without actually using any extra memory.</p>
<p>The &quot;HV&quot;'s array of &quot;HE*&quot;s is now allocated at the correct (minimal) size, thanks to another change by Nicholas Clark. Compile with &quot;-DPERL_USE_LARGE_HV_ALLOC&quot; to use the old, sloppier, default.</p>
<p>For XS or embedding debugging purposes, if perl is compiled with &quot;-DDEBUG_LEAKING_SCALARS_FORK_DUMP&quot; in addition to &quot;-DDEBUG_LEAKING_SCALARS&quot; then a child process is &quot;fork&quot;ed just before global destruction, which is used to display the values of any scalars found to have leaked at the end of global destruction. Without this, the scalars have already been freed sufficiently at the point of detection that it is impossible to produce any meaningful dump of their contents. This feature was implemented by the indefatigable Nicholas Clark, based on an idea by Mike Giroux.</p> <h2>Platform Specific Problems</h2>
<p>The optimiser on HP-UX 11.23 (Itanium 2) is currently partly disabled (scaled down to +O1) when using HP C-ANSI-C; the cause of problems at higher optimisation levels is still unclear.</p>
<p>There are a handful of remaining test failures on VMS, mostly due to test fixes and minor module tweaks with too many dependencies to integrate into this release from the development stream, where they have all been corrected. The following is a list of expected failures with the patch number of the fix where that is known:</p>

<pre>    ext/Devel/PPPort/t/ppphtest.t  #26913
    ext/List/Util/t/p_tainted.t    #26912
    lib/ExtUtils/t/PL_FILES.t      #26813
    lib/ExtUtils/t/basic.t         #26813
    t/io/fs.t
    t/op/cmp.t
</pre> <h2>Reporting Bugs</h2>
<p>If you find what you think is a bug, you might check the articles recently posted to the comp.lang.perl.misc newsgroup and the perl bug database at http://bugs.perl.org. There may also be information at http://www.perl.org, the Perl Home Page.</p>
<p>If you believe you have an unreported bug, please run the <b>perlbug</b> program included with your release. Be sure to trim your bug down to a tiny but sufficient test case. Your bug report, along with the output of &quot;perl -V&quot;, will be sent off to perlbug@perl.org to be analysed by the Perl porting team. You can browse and search the Perl 5 bugs at http://bugs.perl.org/</p> <h2>SEE ALSO</h2>
<p>The <i>Changes</i> file for exhaustive details on what changed.</p>
<p>The <i>INSTALL</i> file for how to build Perl.</p>
<p>The <i>README</i> file for general stuff.</p>
<p>The <i>Artistic</i> and <i>Copying</i> files for copyright information.</p>
