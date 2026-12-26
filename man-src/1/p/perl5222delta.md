---

title: "perl5222delta(1)"
name: "perl5222delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5222delta/"
description: "perl5222delta – what is new for perl v5.22.2"
---

<p>perl5222delta – what is new for perl v5.22.2</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.22.1 release and the 5.22.2 release.</p>
<p>If you are upgrading from an earlier release such as 5.22.0, first read perl5221delta, which describes differences between 5.22.0 and 5.22.1.</p> <h2>Security</h2> <h3>Fix out of boundary access in Win32 path handling</h3>
<p>This is CVE-2015-8608. For more information see [GH #15067] &lt;https://github.com/Perl/perl5/issues/15067&gt;.</p> <h3>Fix loss of taint in canonpath()</h3>
<p>This is CVE-2015-8607. For more information see [GH #15084] &lt;https://github.com/Perl/perl5/issues/15084&gt;.</p> <h3>Set proper umask before calling <a href="/docs/linux/man/3-mkstemp/">mkstemp</a>(3)</h3>
<p>In 5.22.0 perl started setting umask to 0600 before calling <a href="/docs/linux/man/3-mkstemp/">mkstemp</a>(3) and restoring it afterwards. This wrongfully tells <a href="/docs/linux/man/2-open/">open</a>(2) to strip the owner read and write bits from the given mode before applying it, rather than the intended negation of leaving only those bits in place.</p>
<p>Systems that use mode 0666 in <a href="/docs/linux/man/3-mkstemp/">mkstemp</a>(3) (like old versions of glibc) create a file with permissions 0066, leaving world read and write permissions regardless of current umask.</p>
<p>This has been fixed by using umask 0177 instead.</p>
<p>[GH #15135] &lt;https://github.com/Perl/perl5/issues/15135&gt;</p> <h3>Avoid accessing uninitialized memory in Win32 crypt()</h3>
<p>Validation that will detect both a short salt and invalid characters in the salt has been added.</p>
<p>[GH #15091] &lt;https://github.com/Perl/perl5/issues/15091&gt;</p> <h3>Remove duplicate environment variables from &quot;environ&quot;</h3>
<p>Previously, if an environment variable appeared more than once in &quot;environ[]&quot;, %ENV would contain the last entry for that name, while a typical getenv() would return the first entry. We now make sure %ENV contains the same as what getenv() returns.</p>
<p>Secondly, we now remove duplicates from &quot;environ[]&quot;, so if a setting with that name is set in %ENV we won't pass an unsafe value to a child process.</p>
<p>This is CVE-2016-2381.</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with Perl 5.22.1. If any exist, they are bugs, and we request that you submit a report. See &quot;Reporting Bugs&quot; below.</p> <h2>Modules and Pragmata</h2> <h3>Updated Modules and Pragmata</h3>
<ul> <li>File::Spec has been upgraded from version 3.56 to 3.56_01. <p>canonpath() now preserves taint. See &quot;Fix loss of taint in canonpath()&quot;.</p> </li> <li>Module::CoreList has been upgraded from version 5.20151213 to 5.20160429. <p>The version number of Digest::SHA listed for Perl 5.18.4 was wrong and has been corrected. Likewise for the version number of Config in 5.18.3 and 5.18.4. [GH #15202] &lt;https://github.com/Perl/perl5/issues/15202&gt;</p> </li>
</ul> <h2>Documentation</h2> <h3>Changes to Existing Documentation</h3>
<p><i>perldiag</i></p>
<dl> 
<dt>•</dt> 
<dd>The explanation of the warning &quot;unable to close filehandle %s properly: %s&quot; which can occur when doing an implicit close of a filehandle has been expanded and improved.</dd>
</dl>
<p><i>perlfunc</i></p>
<dl> 
<dt>•</dt> 
<dd>The documentation of hex() has been revised to clarify valid inputs.</dd>
</dl> <h2>Configuration and Compilation</h2>
<ul> <li>Dtrace builds now build successfully on systems with a newer dtrace that require an input object file that uses the probes in the <i>.d</i> file. <p>Previously the probe would fail and cause a build failure.</p> <p>[GH #13985] &lt;https://github.com/Perl/perl5/issues/13985&gt;</p> </li> <li><i>Configure</i> no longer probes for <i>libnm</i> by default. Originally this was the &quot;New Math&quot; library, but the name has been re-used by the GNOME NetworkManager. <p>[GH #15115] &lt;https://github.com/Perl/perl5/issues/15115&gt;</p> </li> <li><i>Configure</i> now knows about gcc 5.</li> <li>Compiling perl with <b>-DPERL_MEM_LOG</b> now works again.</li>
</ul> <h2>Platform Support</h2> <h3>Platform-Specific Notes</h3>
<dl> 
<dt>Darwin</dt> 
<dd>Compiling perl with <b>-Dusecbacktrace</b> on Darwin now works again. <p>[GH #15245] &lt;https://github.com/Perl/perl5/issues/15245&gt;</p> </dd> 
<dt>OS X/Darwin</dt> 
<dd>Builds with both <b>-DDEBUGGING</b> and threading enabled would fail with a &quot;panic: free from wrong pool&quot; error when built or tested from Terminal on OS X. This was caused by perl's internal management of the environment conflicting with an atfork handler using the libc setenv() function to update the environment. <p>Perl now uses setenv()/unsetenv() to update the environment on OS X.</p> <p>[GH #14955] &lt;https://github.com/Perl/perl5/issues/14955&gt;</p> </dd> 
<dt>ppc64el</dt> 
<dd>The floating point format of ppc64el (Debian naming for little-endian PowerPC) is now detected correctly.</dd> 
<dt>Tru64</dt> 
<dd>A test failure in <i>t/porting/extrefs.t</i> has been fixed.</dd>
</dl> <h2>Internal Changes</h2>
<dl> 
<dt>•</dt> 
<dd>An unwarranted assertion in Perl_newATTRSUB_x() has been removed. If a stub subroutine definition with a prototype has been seen, then any subsequent stub (or definition) of the same subroutine with an attribute was causing an assertion failure because of a null pointer. <p>[GH #15081] &lt;https://github.com/Perl/perl5/issues/15081&gt;</p> </dd>
</dl> <h2>Selected Bug Fixes</h2>
<ul> <li>Calls to the placeholder &amp;PL_sv_yes used internally when an import() or unimport() method isn't found now correctly handle scalar context. [GH #14902] &lt;https://github.com/Perl/perl5/issues/14902&gt;</li> <li>The pipe() operator would assert for &quot;DEBUGGING&quot; builds instead of producing the correct error message. The condition asserted on is detected and reported on correctly without the assertions, so the assertions were removed. [GH #15015] &lt;https://github.com/Perl/perl5/issues/15015&gt;</li> <li>In some cases, failing to parse a here-doc would attempt to use freed memory. This was caused by a pointer not being restored correctly. [GH #15009] &lt;https://github.com/Perl/perl5/issues/15009&gt;</li> <li>Perl now reports more context when it sees an array where it expects to see an operator, and avoids an assertion failure. [GH #14472] &lt;https://github.com/Perl/perl5/issues/14472&gt;</li> <li>If a here-doc was found while parsing another operator, the parser had already read end of file, and the here-doc was not terminated, perl could produce an assertion or a segmentation fault. This now reliably complains about the unterminated here-doc. [GH #14789] &lt;https://github.com/Perl/perl5/issues/14789&gt;</li> <li>Parsing beyond the end of the buffer when processing a &quot;#line&quot; directive with no filename is now avoided. [GH #15139] &lt;https://github.com/Perl/perl5/issues/15139&gt;</li> <li>Perl 5.22.0 added support for the C99 hexadecimal floating point notation, but sometimes misparsed hex floats. This has been fixed. [GH #15120] &lt;https://github.com/Perl/perl5/issues/15120&gt;</li> <li>Certain regex patterns involving a complemented posix class in an inverted bracketed character class, and matching something else optionally would improperly fail to match. An example of one that could fail is &quot;qr/_?[^\Wbar]\x{100}/&quot;. This has been fixed. [GH #15181] &lt;https://github.com/Perl/perl5/issues/15181&gt;</li> <li>Fixed an issue with pack() where &quot;pack &quot;H&quot;&quot; (and &quot;pack &quot;h&quot;&quot;) could read past the source when given a non-utf8 source and a utf8 target. [GH #14977] &lt;https://github.com/Perl/perl5/issues/14977&gt;</li> <li>Fixed some cases where perl would abort due to a segmentation fault, or a C-level assert. [GH #14941] &lt;https://github.com/Perl/perl5/issues/14941&gt; [GH #14962] &lt;https://github.com/Perl/perl5/issues/14962&gt; [GH #14963] &lt;https://github.com/Perl/perl5/issues/14963&gt; [GH #14997] &lt;https://github.com/Perl/perl5/issues/14997&gt; [GH #15039] &lt;https://github.com/Perl/perl5/issues/15039&gt; [GH #15247] &lt;https://github.com/Perl/perl5/issues/15247&gt; [GH #15251] &lt;https://github.com/Perl/perl5/issues/15251&gt;</li> <li>A memory leak when setting $ENV{foo} on Darwin has been fixed. [GH #14955] &lt;https://github.com/Perl/perl5/issues/14955&gt;</li> <li>Perl now correctly raises an error when trying to compile patterns with unterminated character classes while there are trailing backslashes. [GH #14919] &lt;https://github.com/Perl/perl5/issues/14919&gt;</li> <li>&quot;NOTHING&quot; regops and &quot;EXACTFU_SS&quot; regops in make_trie() are now handled properly. [GH #14945] &lt;https://github.com/Perl/perl5/issues/14945&gt;</li> <li>Perl now only tests semctl() if we have everything needed to use it. In FreeBSD the semctl() entry point may exist, but it can be disabled by policy. [GH #15180] &lt;https://github.com/Perl/perl5/issues/15180&gt;</li> <li>A regression that allowed undeclared barewords as hash keys to work despite strictures has been fixed. [GH #15099] &lt;https://github.com/Perl/perl5/issues/15099&gt;</li> <li>As an optimization (introduced in Perl 5.20.0), uc(), lc(), ucfirst() and lcfirst() sometimes modify their argument in-place rather than returning a modified copy. The criteria for this optimization has been made stricter to avoid these functions accidentally modifying in-place when they should not, which has been happening in some cases, e.g. in List::Util.</li> <li>Excessive memory usage in the compilation of some regular expressions involving non-ASCII characters has been reduced. A more complete fix is forthcoming in Perl 5.24.0.</li>
</ul> <h2>Acknowledgements</h2>
<p>Perl 5.22.2 represents approximately 5 months of development since Perl 5.22.1 and contains approximately 3,000 lines of changes across 110 files from 24 authors.</p>
<p>Excluding auto-generated files, documentation and release tools, there were approximately 1,500 lines of changes to 52 .pm, .t, .c and .h files.</p>
<p>Perl continues to flourish into its third decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.22.2:</p>
<p>Aaron Crane, Abigail, Andreas König, Aristotle Pagaltzis, Chris 'BinGOs' Williams, Craig A. Berry, Dagfinn Ilmari Mannsåker, David Golden, David Mitchell, H.Merijn Brand, James E Keenan, Jarkko Hietaniemi, Karen Etheridge, Karl Williamson, Matthew Horsfall, Niko Tyni, Ricardo Signes, Sawyer X, Stevan Little, Steve Hay, Todd Rinaldo, Tony Cook, Vladimir Timofeev, Yves Orton.</p>
<p>The list above is almost certainly incomplete as it is automatically generated from version control history. In particular, it does not include the names of the (very much appreciated) contributors who reported issues to the Perl bug tracker.</p>
<p>Many of the changes included in this version originated in the CPAN modules included in Perl's core. We're grateful to the entire CPAN community for helping Perl to flourish.</p>
<p>For a more complete list of all of Perl's historical contributors, please see the <i>AUTHORS</i> file in the Perl source distribution.</p> <h2>Reporting Bugs</h2>
<p>If you find what you think is a bug, you might check the articles recently posted to the comp.lang.perl.misc newsgroup and the perl bug database at https://rt.perl.org/ . There may also be information at http://www.perl.org/ , the Perl Home Page.</p>
<p>If you believe you have an unreported bug, please run the perlbug program included with your release. Be sure to trim your bug down to a tiny but sufficient test case. Your bug report, along with the output of &quot;perl -V&quot;, will be sent off to perlbug@perl.org to be analysed by the Perl porting team.</p>
<p>If the bug you are reporting has security implications, which make it inappropriate to send to a publicly archived mailing list, then please send it to perl5-security-report@perl.org. This points to a closed subscription unarchived mailing list, which includes all the core committers, who will be able to help assess the impact of issues, figure out a resolution, and help co-ordinate the release of patches to mitigate or fix the problem across all platforms on which Perl is supported. Please only use this address for security issues in the Perl core, not for modules independently distributed on CPAN.</p> <h2>SEE ALSO</h2>
<p>The <i>Changes</i> file for an explanation of how to view exhaustive details on what changed.</p>
<p>The <i>INSTALL</i> file for how to build Perl.</p>
<p>The <i>README</i> file for general stuff.</p>
<p>The <i>Artistic</i> and <i>Copying</i> files for copyright information.</p>
