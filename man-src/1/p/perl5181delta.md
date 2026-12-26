---

title: "perl5181delta(1)"
name: "perl5181delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5181delta/"
description: "perl5181delta – what is new for perl v5.18.1"
---

<p>perl5181delta – what is new for perl v5.18.1</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.18.0 release and the 5.18.1 release.</p>
<p>If you are upgrading from an earlier release such as 5.16.0, first read perl5180delta, which describes differences between 5.16.0 and 5.18.0.</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with 5.18.0 If any exist, they are bugs, and we request that you submit a report. See &quot;Reporting Bugs&quot; below.</p> <h2>Modules and Pragmata</h2> <h3>Updated Modules and Pragmata</h3>
<ul> <li>B has been upgraded from 1.42 to 1.42_01, fixing bugs related to lexical subroutines.</li> <li>Digest::SHA has been upgraded from 5.84 to 5.84_01, fixing a crashing bug. [RT #118649]</li> <li>Module::CoreList has been upgraded from 2.89 to 2.96.</li>
</ul> <h2>Platform Support</h2> <h3>Platform-Specific Notes</h3>
<dl> 
<dt>AIX</dt> 
<dd>A rarely-encountered configuration bug in the AIX hints file has been corrected.</dd> 
<dt>MidnightBSD</dt> 
<dd>After a patch to the relevant hints file, perl should now build correctly on MidnightBSD 0.4-RELEASE.</dd>
</dl> <h2>Selected Bug Fixes</h2>
<ul> <li>Starting in v5.18.0, a construct like &quot;/[#](?{})/x&quot; would have its &quot;#&quot; incorrectly interpreted as a comment. The code block would be skipped, unparsed. This has been corrected.</li> <li>A number of memory leaks related to the new, experimental regexp bracketed character class feature have been plugged.</li> <li>The OP allocation code now returns correctly aligned memory in all cases for &quot;struct pmop&quot;. Previously it could return memory only aligned to a 4-byte boundary, which is not correct for an ithreads build with 64 bit IVs on some 32 bit platforms. Notably, this caused the build to fail completely on sparc GNU/Linux. [RT #118055]</li> <li>The debugger's &quot;man&quot; command been fixed. It was broken in the v5.18.0 release. The &quot;man&quot; command is aliased to the names &quot;doc&quot; and &quot;perldoc&quot; - all now work again.</li> <li>@_ is now correctly visible in the debugger, fixing a regression introduced in v5.18.0's debugger. [RT #118169]</li> <li>Fixed a small number of regexp constructions that could either fail to match or crash perl when the string being matched against was allocated above the 2GB line on 32-bit systems. [RT #118175]</li> <li>Perl v5.16 inadvertently introduced a bug whereby calls to XSUBs that were not visible at compile time were treated as lvalues and could be assigned to, even when the subroutine was not an lvalue sub. This has been fixed. [perl #117947]</li> <li>Perl v5.18 inadvertently introduced a bug whereby dual-vars (i.e. variables with both string and numeric values, such as $! ) where the truthness of the variable was determined by the numeric value rather than the string value. [RT #118159]</li> <li>Perl v5.18 inadvertently introduced a bug whereby interpolating mixed up- and down-graded UTF-8 strings in a regex could result in malformed UTF-8 in the pattern: specifically if a downgraded character in the range &quot;\x80..\xff&quot; followed a UTF-8 string, e.g.  <pre>    utf8::upgrade(  my $u = &quot;\x{e5}&quot;);
    utf8::downgrade(my $d = &quot;\x{e5}&quot;);
    /$u$d/
    </pre> <p>[perl #118297].</p> </li> <li>Lexical constants (&quot;my sub a() { 42 }&quot;) no longer crash when inlined.</li> <li>Parameter prototypes attached to lexical subroutines are now respected when compiling sub calls without parentheses. Previously, the prototypes were honoured only for calls <i>with</i> parentheses. [RT #116735]</li> <li>Syntax errors in lexical subroutines in combination with calls to the same subroutines no longer cause crashes at compile time.</li> <li>The dtrace sub-entry probe now works with lexical subs, instead of crashing [perl #118305].</li> <li>Undefining an inlinable lexical subroutine (my sub foo() { 42 } undef &amp;foo) would result in a crash if warnings were turned on.</li> <li>Deep recursion warnings no longer crash lexical subroutines. [RT #118521]</li>
</ul> <h2>Acknowledgements</h2>
<p>Perl 5.18.1 represents approximately 2 months of development since Perl 5.18.0 and contains approximately 8,400 lines of changes across 60 files from 12 authors.</p>
<p>Perl continues to flourish into its third decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.18.1:</p>
<p>Chris 'BinGOs' Williams, Craig A. Berry, Dagfinn Ilmari Mannsåker, David Mitchell, Father Chrysostomos, Karl Williamson, Lukas Mai, Nicholas Clark, Peter Martini, Ricardo Signes, Shlomi Fish, Tony Cook.</p>
<p>The list above is almost certainly incomplete as it is automatically generated from version control history. In particular, it does not include the names of the (very much appreciated) contributors who reported issues to the Perl bug tracker.</p>
<p>Many of the changes included in this version originated in the CPAN modules included in Perl's core. We're grateful to the entire CPAN community for helping Perl to flourish.</p>
<p>For a more complete list of all of Perl's historical contributors, please see the <i>AUTHORS</i> file in the Perl source distribution.</p> <h2>Reporting Bugs</h2>
<p>If you find what you think is a bug, you might check the articles recently posted to the comp.lang.perl.misc newsgroup and the perl bug database at http://rt.perl.org/perlbug/ . There may also be information at http://www.perl.org/ , the Perl Home Page.</p>
<p>If you believe you have an unreported bug, please run the perlbug program included with your release. Be sure to trim your bug down to a tiny but sufficient test case. Your bug report, along with the output of &quot;perl -V&quot;, will be sent off to perlbug@perl.org to be analysed by the Perl porting team.</p>
<p>If the bug you are reporting has security implications, which make it inappropriate to send to a publicly archived mailing list, then please send it to perl5-security-report@perl.org. This points to a closed subscription unarchived mailing list, which includes all the core committers, who will be able to help assess the impact of issues, figure out a resolution, and help co-ordinate the release of patches to mitigate or fix the problem across all platforms on which Perl is supported. Please only use this address for security issues in the Perl core, not for modules independently distributed on CPAN.</p> <h2>SEE ALSO</h2>
<p>The <i>Changes</i> file for an explanation of how to view exhaustive details on what changed.</p>
<p>The <i>INSTALL</i> file for how to build Perl.</p>
<p>The <i>README</i> file for general stuff.</p>
<p>The <i>Artistic</i> and <i>Copying</i> files for copyright information.</p>
