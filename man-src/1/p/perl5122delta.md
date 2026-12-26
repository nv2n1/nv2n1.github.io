---

title: "perl5122delta(1)"
name: "perl5122delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5122delta/"
description: "perl5122delta – what is new for perl v5.12.2"
---

<p>perl5122delta – what is new for perl v5.12.2</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.12.1 release and the 5.12.2 release.</p>
<p>If you are upgrading from an earlier major version, such as 5.10.1, first read perl5120delta, which describes differences between 5.10.0 and 5.12.0, as well as perl5121delta, which describes earlier changes in the 5.12 stable release series.</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with 5.12.1. If any exist, they are bugs and reports are welcome.</p> <h2>Core Enhancements</h2>
<p>Other than the bug fixes listed below, there should be no user-visible changes to the core language in this release.</p> <h2>Modules and Pragmata</h2> <h3>New Modules and Pragmata</h3>
<p>This release does not introduce any new modules or pragmata.</p> <h3>Pragmata Changes</h3>
<p>In the previous release, &quot;no <i>VERSION</i>;&quot; statements triggered a bug which could cause feature bundles to be loaded and strict mode to be enabled unintentionally.</p> <h3>Updated Modules</h3>
<dl> 
<dt>&quot;Carp&quot;</dt> 
<dd>Upgraded from version 1.16 to 1.17. <p>Carp now detects incomplete <b>caller()</b> overrides and avoids using bogus @DB::args. To provide backtraces, Carp relies on particular behaviour of the caller built-in. Carp now detects if other code has overridden this with an incomplete implementation, and modifies its backtrace accordingly. Previously incomplete overrides would cause incorrect values in backtraces (best case), or obscure fatal errors (worst case)</p> <p>This fixes certain cases of &quot;Bizarre copy of ARRAY&quot; caused by modules overriding caller() incorrectly.</p> </dd> 
<dt>&quot;CPANPLUS&quot;</dt> 
<dd>A patch to <i>cpanp-run-perl</i> has been backported from CPANPLUS 0.9004. This resolves RT #55964 &lt;http://rt.cpan.org/Public/Bug/Display.html?id=55964&gt; and RT #57106 &lt;http://rt.cpan.org/Public/Bug/Display.html?id=57106&gt;, both of which related to failures to install distributions that use &quot;Module::Install::DSL&quot;.</dd> 
<dt>&quot;File::Glob&quot;</dt> 
<dd>A regression which caused a failure to find &quot;CORE::GLOBAL::glob&quot; after loading &quot;File::Glob&quot; to crash has been fixed. Now, it correctly falls back to external globbing via &quot;pp_glob&quot;.</dd> 
<dt>&quot;File::Copy&quot;</dt> 
<dd>&quot;File::Copy::copy(FILE, DIR)&quot; is now documented.</dd> 
<dt>&quot;File::Spec&quot;</dt> 
<dd>Upgraded from version 3.31 to 3.31_01. <p>Several portability fixes were made in &quot;File::Spec::VMS&quot;: a colon is now recognized as a delimiter in native filespecs; caret-escaped delimiters are recognized for better handling of extended filespecs; catpath() returns an empty directory rather than the current directory if the input directory name is empty; abs2rel() properly handles Unix-style input.</p> </dd>
</dl> <h2>Utility Changes</h2>
<ul> <li><i>perlbug</i> now always gives the reporter a chance to change the email address it guesses for them.</li> <li><i>perlbug</i> should no longer warn about uninitialized values when using the &quot;-d&quot; and &quot;-v&quot; options.</li>
</ul> <h2>Changes to Existing Documentation</h2>
<ul> <li>The existing policy on backward-compatibility and deprecation has been added to perlpolicy, along with definitions of terms like <i>deprecation</i>.</li> <li>&quot;srand&quot; in perlfunc's usage has been clarified.</li> <li>The entry for &quot;die&quot; in perlfunc was reorganized to emphasize its role in the exception mechanism.</li> <li>Perl's <i>INSTALL</i> file has been clarified to explicitly state that Perl requires a C89 compliant ANSI C Compiler.</li> <li>IO::Socket's getsockopt() and setsockopt() have been documented.</li> <li><b><i>alarm()</i></b><i></i>'s inability to interrupt blocking IO on Windows has been documented.</li> <li>Math::TrulyRandom hasn't been updated since 1996 and has been removed as a recommended solution for random number generation.</li> <li>perlrun has been updated to clarify the behaviour of octal flags to <i>perl</i>.</li> <li>To ease user confusion, $# and $*, two special variables that were removed in earlier versions of Perl have been documented.</li> <li>The version of perlfaq shipped with the Perl core has been updated from the official FAQ version, which is now maintained in the &quot;briandfoy/perlfaq&quot; branch of the Perl repository at &lt;git://perl5.git.perl.org/perl.git&gt;.</li>
</ul> <h2>Installation and Configuration Improvements</h2> <h3>Configuration improvements</h3>
<dl> 
<dt>•</dt> 
<dd>The &quot;d_u32align&quot; configuration probe on ARM has been fixed.</dd>
</dl> <h3>Compilation improvements</h3>
<ul> <li>An &quot;&quot;incompatible operand types&quot;&quot; error in ternary expressions when building with &quot;clang&quot; has been fixed.</li> <li>Perl now skips setuid &quot;File::Copy&quot; tests on partitions it detects to be mounted as &quot;nosuid&quot;.</li>
</ul> <h2>Selected Bug Fixes</h2>
<ul> <li>A possible segfault in the &quot;T_PRTOBJ&quot; default typemap has been fixed.</li> <li>A possible memory leak when using <b>caller()</b> to set @DB::args has been fixed.</li> <li>Several memory leaks when loading XS modules were fixed.</li> <li>unpack() now handles scalar context correctly for %32H and %32u, fixing a potential crash. split() would crash because the third item on the stack wasn't the regular expression it expected. &quot;unpack(&quot;%2H&quot;, ...)&quot; would return both the unpacked result and the checksum on the stack, as would &quot;unpack(&quot;%2u&quot;, ...)&quot;. [GH #10257] &lt;https://github.com/Perl/perl5/issues/10257&gt;</li> <li>Perl now avoids using memory after calling free() in <i>pp_require</i> when there are CODEREFs in @INC.</li> <li>A bug that could cause &quot;&quot;Unknown error&quot;&quot; messages when &quot;&quot;call_sv(code, G_EVAL)&quot;&quot; is called from an XS destructor has been fixed.</li> <li>The implementation of the &quot;open $fh, '&gt;' \$buffer&quot; feature now supports get/set magic and thus tied buffers correctly.</li> <li>The &quot;pp_getc&quot;, &quot;pp_tell&quot;, and &quot;pp_eof&quot; opcodes now make room on the stack for their return values in cases where no argument was passed in.</li> <li>When matching Unicode strings under some conditions inappropriate backtracking would result in a &quot;Malformed UTF-8 character (fatal)&quot; error. This should no longer occur. See [GH #10434] &lt;https://github.com/Perl/perl5/issues/10434&gt;</li>
</ul> <h2>Platform Specific Notes</h2> <h3>AIX</h3>
<dl> 
<dt>•</dt> 
<dd><i>README.aix</i> has been updated with information about the XL C/C++ V11 compiler suite.</dd>
</dl> <h3>Windows</h3>
<dl> 
<dt>•</dt> 
<dd>When building Perl with the mingw64 x64 cross-compiler &quot;incpath&quot;, &quot;libpth&quot;, &quot;ldflags&quot;, &quot;lddlflags&quot; and &quot;ldflags_nolargefiles&quot; values in <i>Config.pm</i> and <i>Config_heavy.pl</i> were not previously being set correctly because, with that compiler, the include and lib directories are not immediately below &quot;$(CCHOME)&quot;.</dd>
</dl> <h3>VMS</h3>
<ul> <li><i>git_version.h</i> is now installed on VMS. This was an oversight in v5.12.0 which caused some extensions to fail to build.</li> <li>Several memory leaks in <b>stat()</b> have been fixed.</li> <li>A memory leak in Perl_rename() due to a double allocation has been fixed.</li> <li>A memory leak in vms_fid_to_name() (used by realpath() and realname()) has been fixed.</li>
</ul> <h2>Acknowledgements</h2>
<p>Perl 5.12.2 represents approximately three months of development since Perl 5.12.1 and contains approximately 2,000 lines of changes across 100 files from 36 authors.</p>
<p>Perl continues to flourish into its third decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.12.2:</p>
<p>Abigail, Ævar Arnfjörð Bjarmason, Ben Morrow, brian d foy, Brian Phillips, Chas. Owens, Chris 'BinGOs' Williams, Chris Williams, Craig A. Berry, Curtis Jewell, Dan Dascalescu, David Golden, David Mitchell, Father Chrysostomos, Florian Ragwitz, George Greer, H.Merijn Brand, Jan Dubois, Jesse Vincent, Jim Cromie, Karl Williamson, Lars Dɪᴇᴄᴋᴏᴡ 迪拉斯, Leon Brocard, Maik Hentsche, Matt S Trout, Nicholas Clark, Rafael Garcia-Suarez, Rainer Tammer, Ricardo Signes, Salvador Ortiz Garcia, Sisyphus, Slaven Rezic, Steffen Mueller, Tony Cook, Vincent Pit and Yves Orton.</p> <h2>Reporting Bugs</h2>
<p>If you find what you think is a bug, you might check the articles recently posted to the comp.lang.perl.misc newsgroup and the perl bug database at http://rt.perl.org/perlbug/ . There may also be information at http://www.perl.org/ , the Perl Home Page.</p>
<p>If you believe you have an unreported bug, please run the <b>perlbug</b> program included with your release. Be sure to trim your bug down to a tiny but sufficient test case. Your bug report, along with the output of &quot;perl -V&quot;, will be sent off to perlbug@perl.org to be analysed by the Perl porting team.</p>
<p>If the bug you are reporting has security implications, which make it inappropriate to send to a publicly archived mailing list, then please send it to perl5-security-report@perl.org. This points to a closed subscription unarchived mailing list, which includes all the core committers, who will be able to help assess the impact of issues, figure out a resolution, and help co-ordinate the release of patches to mitigate or fix the problem across all platforms on which Perl is supported. Please only use this address for security issues in the Perl core, not for modules independently distributed on CPAN.</p> <h2>SEE ALSO</h2>
<p>The <i>Changes</i> file for an explanation of how to view exhaustive details on what changed.</p>
<p>The <i>INSTALL</i> file for how to build Perl.</p>
<p>The <i>README</i> file for general stuff.</p>
<p>The <i>Artistic</i> and <i>Copying</i> files for copyright information.</p>
