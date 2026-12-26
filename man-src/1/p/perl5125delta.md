---

title: "perl5125delta(1)"
name: "perl5125delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5125delta/"
description: "perl5125delta – what is new for perl v5.12.5"
---

<p>perl5125delta – what is new for perl v5.12.5</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.12.4 release and the 5.12.5 release.</p>
<p>If you are upgrading from an earlier release such as 5.12.3, first read perl5124delta, which describes differences between 5.12.3 and 5.12.4.</p> <h2>Security</h2> <h3>&quot;Encode&quot; decode_xs n-byte heap-overflow (CVE-2011-2939)</h3>
<p>A bug in &quot;Encode&quot; could, on certain inputs, cause the heap to overflow. This problem has been corrected. Bug reported by Robert Zacek.</p> <h3>File::Glob::bsd_glob() memory error with GLOB_ALTDIRFUNC (CVE-2011-2728)</h3>
<p>Calling &quot;File::Glob::bsd_glob&quot; with the unsupported flag GLOB_ALTDIRFUNC would cause an access violation / segfault. A Perl program that accepts a flags value from an external source could expose itself to denial of service or arbitrary code execution attacks. There are no known exploits in the wild. The problem has been corrected by explicitly disabling all unsupported flags and setting unused function pointers to null. Bug reported by Clément Lecigne.</p> <h3>Heap buffer overrun in 'x' string repeat operator (CVE-2012-5195)</h3>
<p>Poorly written perl code that allows an attacker to specify the count to perl's 'x' string repeat operator can already cause a memory exhaustion denial-of-service attack. A flaw in versions of perl before 5.15.5 can escalate that into a heap buffer overrun; coupled with versions of glibc before 2.16, it possibly allows the execution of arbitrary code.</p>
<p>This problem has been fixed.</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with 5.12.4. If any exist, they are bugs and reports are welcome.</p> <h2>Modules and Pragmata</h2> <h3>Updated Modules</h3>
<p><i>B::Concise</i></p>
<p>B::Concise no longer produces mangled output with the <b>-tree</b> option [perl #80632].</p>
<p><i>charnames</i></p>
<p>A regression introduced in Perl 5.8.8 has been fixed, that caused charnames::viacode(0) to return &quot;undef&quot; instead of the string &quot;NULL&quot; [perl #72624].</p>
<p><i>Encode has been upgraded from version 2.39 to version 2.39_01</i></p>
<p>See &quot;Security&quot;.</p>
<p><i>File::Glob has been upgraded from version 1.07 to version 1.07_01</i></p>
<p>See &quot;Security&quot;.</p>
<p><i>Unicode::UCD</i></p>
<p>The documentation for the &quot;upper&quot; function now actually says &quot;upper&quot;, not &quot;lower&quot;.</p>
<p><i>Module::CoreList</i></p>
<p>Module::CoreList has been updated to version 2.50_02 to add data for this release.</p> <h2>Changes to Existing Documentation</h2> <h3>perlebcdic</h3>
<p>The perlebcdic document contains a helpful table to use in &quot;tr///&quot; to convert between EBCDIC and Latin1/ASCII. Unfortunately, the table was the inverse of the one it describes. This has been corrected.</p> <h3>perlunicode</h3>
<p>The section on User-Defined Case Mappings had some bad markup and unclear sentences, making parts of it unreadable. This has been rectified.</p> <h3>perluniprops</h3>
<p>This document has been corrected to take non-ASCII platforms into account.</p> <h2>Installation and Configuration Improvements</h2> <h3>Platform Specific Changes</h3>
<dl> 
<dt>Mac OS X</dt> 
<dd>There have been configuration and test fixes to make Perl build cleanly on Lion and Mountain Lion.</dd> 
<dt>NetBSD</dt> 
<dd>The NetBSD hints file was corrected to be compatible with NetBSD 6.*</dd>
</dl> <h2>Selected Bug Fixes</h2>
<ul> <li>&quot;chop&quot; now correctly handles characters above &quot;\x{7fffffff}&quot; [perl #73246].</li> <li>&quot;($&lt;,$&gt;) = (...)&quot; stopped working properly in 5.12.0. It is supposed to make a single setreuid() call, rather than calling setruid() and seteuid() separately. Consequently it did not work properly. This has been fixed [perl #75212].</li> <li>Fixed a regression of <b>kill()</b> when a match variable is used for the process ID to kill [perl #75812].</li> <li>&quot;UNIVERSAL::VERSION&quot; no longer leaks memory. It started leaking in Perl 5.10.0.</li> <li>The C-level &quot;my_strftime&quot; functions no longer leaks memory. This fixes a memory leak in &quot;POSIX::strftime&quot; [perl #73520].</li> <li>&quot;caller&quot; no longer leaks memory when called from the DB package if @DB::args was assigned to after the first call to &quot;caller&quot;. Carp was triggering this bug [perl #97010].</li> <li>Passing to &quot;index&quot; an offset beyond the end of the string when the string is encoded internally in UTF8 no longer causes panics [perl #75898].</li> <li>Syntax errors in &quot;(?{...})&quot; blocks in regular expressions no longer cause panic messages [perl #2353].</li> <li>Perl 5.10.0 introduced some faulty logic that made &quot;U*&quot; in the middle of a pack template equivalent to &quot;U0&quot; if the input string was empty. This has been fixed [perl #90160].</li>
</ul> <h2>Errata</h2> <h3><b>split()</b> and @_</h3>
<p><b>split()</b> no longer modifies @_ when called in scalar or void context. In void context it now produces a &quot;Useless use of split&quot; warning. This is actually a change introduced in perl 5.12.0, but it was missed from that release's perl5120delta.</p> <h2>Acknowledgements</h2>
<p>Perl 5.12.5 represents approximately 17 months of development since Perl 5.12.4 and contains approximately 1,900 lines of changes across 64 files from 18 authors.</p>
<p>Perl continues to flourish into its third decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.12.5:</p>
<p>Andy Dougherty, Chris 'BinGOs' Williams, Craig A. Berry, David Mitchell, Dominic Hargreaves, Father Chrysostomos, Florian Ragwitz, George Greer, Goro Fuji, Jesse Vincent, Karl Williamson, Leon Brocard, Nicholas Clark, Rafael Garcia-Suarez, Reini Urban, Ricardo Signes, Steve Hay, Tony Cook.</p>
<p>The list above is almost certainly incomplete as it is automatically generated from version control history. In particular, it does not include the names of the (very much appreciated) contributors who reported issues to the Perl bug tracker.</p>
<p>Many of the changes included in this version originated in the CPAN modules included in Perl's core. We're grateful to the entire CPAN community for helping Perl to flourish.</p>
<p>For a more complete list of all of Perl's historical contributors, please see the <i>AUTHORS</i> file in the Perl source distribution.</p> <h2>Reporting Bugs</h2>
<p>If you find what you think is a bug, you might check the articles recently posted to the comp.lang.perl.misc newsgroup and the perl bug database at http://rt.perl.org/perlbug/ . There may also be information at http://www.perl.org/ , the Perl Home Page.</p>
<p>If you believe you have an unreported bug, please run the <b>perlbug</b> program included with your release. Be sure to trim your bug down to a tiny but sufficient test case. Your bug report, along with the output of &quot;perl -V&quot;, will be sent off to perlbug@perl.org to be analysed by the Perl porting team.</p>
<p>If the bug you are reporting has security implications, which make it inappropriate to send to a publicly archived mailing list, then please send it to perl5-security-report@perl.org. This points to a closed subscription unarchived mailing list, which includes all the core committers, who be able to help assess the impact of issues, figure out a resolution, and help co-ordinate the release of patches to mitigate or fix the problem across all platforms on which Perl is supported. Please only use this address for security issues in the Perl core, not for modules independently distributed on CPAN.</p> <h2>SEE ALSO</h2>
<p>The <i>Changes</i> file for an explanation of how to view exhaustive details on what changed.</p>
<p>The <i>INSTALL</i> file for how to build Perl.</p>
<p>The <i>README</i> file for general stuff.</p>
<p>The <i>Artistic</i> and <i>Copying</i> files for copyright information.</p>
