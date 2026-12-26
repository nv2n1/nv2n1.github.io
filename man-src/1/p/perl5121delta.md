---

title: "perl5121delta(1)"
name: "perl5121delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5121delta/"
description: "perl5121delta – what is new for perl v5.12.1"
---

<p>perl5121delta – what is new for perl v5.12.1</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.12.0 release and the 5.12.1 release.</p>
<p>If you are upgrading from an earlier release such as 5.10.1, first read perl5120delta, which describes differences between 5.10.0 and 5.12.0.</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with 5.12.0. If any incompatibilities with 5.12.0 exist, they are bugs. Please report them.</p> <h2>Core Enhancements</h2>
<p>Other than the bug fixes listed below, there should be no user-visible changes to the core language in this release.</p> <h2>Modules and Pragmata</h2> <h3>Pragmata Changes</h3>
<dl> 
<dt>•</dt> 
<dd>We fixed exporting of &quot;is_strict&quot; and &quot;is_lax&quot; from version. <p>These were being exported with a wrapper that treated them as method calls, which caused them to fail. They are just functions, are documented as such, and should never be subclassed, so this patch just exports them directly as functions without the wrapper.</p> </dd>
</dl> <h3>Updated Modules</h3>
<ul> <li>We upgraded CGI to version 3.49 to incorporate fixes for regressions introduced in the release we shipped with Perl 5.12.0.</li> <li>We upgraded Pod::Simple to version 3.14 to get an improvement to \C\&lt;\&lt; \&gt;\&gt; parsing.</li> <li>We made a small fix to the CPANPLUS test suite to fix an occasional spurious test failure.</li> <li>We upgraded Safe to version 2.27 to wrap coderefs returned by reval() and rdo().</li>
</ul> <h2>Changes to Existing Documentation</h2>
<ul> <li>We added the new maintenance release policy to perlpolicy</li> <li>We've clarified the multiple-angle-bracket construct in the spec for POD in perlpodspec</li> <li>We added a missing explanation for a warning about &quot;:=&quot; to perldiag</li> <li>We removed a false claim in perlunitut that all text strings are Unicode strings in Perl.</li> <li>We updated the GitHub mirror link in perlrepository to mirrors/perl, not github/perl</li> <li>We fixed a minor error in perl5114delta.</li> <li>We replaced a mention of the now-obsolete Switch with <i>given</i>/<i>when</i>.</li> <li>We improved documentation about <i>$sitelibexp</i><i>/sitecustomize.pl</i> in perlrun.</li> <li>We corrected perlmodlib which had unintentionally omitted a number of modules.</li> <li>We updated the documentation for 'require' in perlfunc relating to putting Perl code in @INC.</li> <li>We reinstated some erroneously-removed documentation about quotemeta in perlfunc.</li> <li>We fixed an <i>a2p</i> example in perlutil.</li> <li>We filled in a blank in perlport with the release date of Perl 5.12.</li> <li>We fixed broken links in a number of perldelta files.</li> <li>The documentation for Carp incorrectly stated that the $Carp::Verbose variable makes cluck generate stack backtraces.</li> <li>We fixed a number of typos in Pod::Functions</li> <li>We improved documentation of case-changing functions in perlfunc</li> <li>We corrected perlgpl to contain the correct version of the GNU General Public License.</li>
</ul> <h2>Testing</h2> <h3>Testing Improvements</h3>
<ul> <li><i>t/op/sselect.t</i> is now less prone to clock jitter during timing checks on Windows. <p><b>sleep()</b> time on Win32 may be rounded down to multiple of the clock tick interval.</p> </li> <li><i>lib/blib.t</i> and <i>lib/locale.t</i>: Fixes for test failures on Darwin/PPC</li> <li><i>perl5db.t</i>: Fix for test failures when &quot;Term::ReadLine::Gnu&quot; is installed.</li>
</ul> <h2>Installation and Configuration Improvements</h2> <h3>Configuration improvements</h3>
<dl> 
<dt>•</dt> 
<dd>We updated <i>INSTALL</i> with notes about how to deal with broken <i>dbm.h</i> on OpenSUSE (and possibly other platforms)</dd>
</dl> <h2>Bug Fixes</h2>
<ul> <li>A bug in how we process filetest operations could cause a segfault. Filetests don't always expect an op on the stack, so we now use TOPs only if we're sure that we're not stat'ing the _ filehandle. This is indicated by OPf_KIDS (as checked in ck_ftst). <p>See also: &lt;https://github.com/Perl/perl5/issues/10335&gt;</p> </li> <li>When deparsing a nextstate op that has both a change of package (relative to the previous nextstate) and a label, the package declaration is now emitted first, because it is syntactically impermissible for a label to prefix a package declaration.</li> <li>XSUB.h now correctly redefines fgets under PERL_IMPLICIT_SYS <p>See also: &lt;http://rt.cpan.org/Public/Bug/Display.html?id=55049&gt;</p> </li> <li>utf8::is_utf8 now respects GMAGIC (e.g. $1)</li> <li>XS code using fputc() or fputs(): on Windows could cause an error due to their arguments being swapped. <p>See also: &lt;https://github.com/Perl/perl5/issues/10156&gt;</p> </li> <li>We fixed a small bug in <b>lex_stuff_pvn()</b> that caused spurious syntax errors in an obscure situation. It happened when stuffing was performed on the last line of a file and the line ended with a statement that lacked a terminating semicolon. <p>See also: &lt;https://github.com/Perl/perl5/issues/10273&gt;</p> </li> <li>We fixed a bug that could cause \N{} constructs followed by a single . to be parsed incorrectly. <p>See also: &lt;https://github.com/Perl/perl5/issues/10367&gt;</p> </li> <li>We fixed a bug that caused when(scalar) without an argument not to be treated as a syntax error. <p>See also: &lt;https://github.com/Perl/perl5/issues/10287&gt;</p> </li> <li>We fixed a regression in the handling of labels immediately before string evals that was introduced in Perl 5.12.0. <p>See also: &lt;https://github.com/Perl/perl5/issues/10301&gt;</p> </li> <li>We fixed a regression in case-insensitive matching of folded characters in regular expressions introduced in Perl 5.10.1. <p>See also: &lt;https://github.com/Perl/perl5/issues/10193&gt;</p> </li>
</ul> <h2>Platform Specific Notes</h2> <h3>HP-UX</h3>
<dl> 
<dt>•</dt> 
<dd>Perl now allows -Duse64bitint without promoting to use64bitall on HP-UX</dd>
</dl> <h3>AIX</h3>
<dl> 
<dt>•</dt> 
<dd>Perl now builds on AIX 4.2 <p>The changes required work around AIX 4.2s' lack of support for IPv6, and limited support for POSIX sigaction().</p> </dd>
</dl> <h3>FreeBSD 7</h3>
<dl> 
<dt>•</dt> 
<dd>FreeBSD 7 no longer contains <i>/usr/bin/objformat</i>. At build time, Perl now skips the <i>objformat</i> check for versions 7 and higher and assumes ELF.</dd>
</dl> <h3>VMS</h3>
<ul> <li>It's now possible to build extensions on older (pre 7.3-2) VMS systems. <p>DCL symbol length was limited to 1K up until about seven years or so ago, but there was no particularly deep reason to prevent those older systems from configuring and building Perl.</p> </li> <li>We fixed the previously-broken &quot;-Uuseperlio&quot; build on VMS. <p>We were checking a variable that doesn't exist in the non-default case of disabling perlio. Now we only look at it when it exists.</p> </li> <li>We fixed the -Uuseperlio command-line option in configure.com. <p>Formerly it only worked if you went through all the questions interactively and explicitly answered no.</p> </li>
</ul> <h2>Known Problems</h2>
<ul> <li>&quot;List::Util::first&quot; misbehaves in the presence of a lexical $_ (typically introduced by &quot;my $_&quot; or implicitly by &quot;given&quot;). The variable which gets set for each iteration is the package variable $_, not the lexical $_. <p>A similar issue may occur in other modules that provide functions which take a block as their first argument, like</p>  <pre>    foo { ... $_ ...} list
    </pre> <p>See also: &lt;https://github.com/Perl/perl5/issues/9798&gt;</p> </li> <li>&quot;Module::Load::Conditional&quot; and &quot;version&quot; have an unfortunate interaction which can cause &quot;CPANPLUS&quot; to crash when it encounters an unparseable version string. Upgrading to &quot;CPANPLUS&quot; 0.9004 or &quot;Module::Load::Conditional&quot; 0.38 from CPAN will resolve this issue.</li>
</ul> <h2>Acknowledgements</h2>
<p>Perl 5.12.1 represents approximately four weeks of development since Perl 5.12.0 and contains approximately 4,000 lines of changes across 142 files from 28 authors.</p>
<p>Perl continues to flourish into its third decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.12.1:</p>
<p>Ævar Arnfjörð Bjarmason, Chris Williams, chromatic, Craig A. Berry, David Golden, Father Chrysostomos, Florian Ragwitz, Frank Wiegand, Gene Sullivan, Goro Fuji, H.Merijn Brand, James E Keenan, Jan Dubois, Jesse Vincent, Josh ben Jore, Karl Williamson, Leon Brocard, Michael Schwern, Nga Tang Chan, Nicholas Clark, Niko Tyni, Philippe Bruhat, Rafael Garcia-Suarez, Ricardo Signes, Steffen Mueller, Todd Rinaldo, Vincent Pit and Zefram.</p> <h2>Reporting Bugs</h2>
<p>If you find what you think is a bug, you might check the articles recently posted to the comp.lang.perl.misc newsgroup and the perl bug database at http://rt.perl.org/perlbug/ . There may also be information at http://www.perl.org/ , the Perl Home Page.</p>
<p>If you believe you have an unreported bug, please run the <b>perlbug</b> program included with your release. Be sure to trim your bug down to a tiny but sufficient test case. Your bug report, along with the output of &quot;perl -V&quot;, will be sent off to perlbug@perl.org to be analysed by the Perl porting team.</p>
<p>If the bug you are reporting has security implications, which make it inappropriate to send to a publicly archived mailing list, then please send it to perl5-security-report@perl.org. This points to a closed subscription unarchived mailing list, which includes all the core committers, who will be able to help assess the impact of issues, figure out a resolution, and help co-ordinate the release of patches to mitigate or fix the problem across all platforms on which Perl is supported. Please only use this address for security issues in the Perl core, not for modules independently distributed on CPAN.</p> <h2>SEE ALSO</h2>
<p>The <i>Changes</i> file for an explanation of how to view exhaustive details on what changed.</p>
<p>The <i>INSTALL</i> file for how to build Perl.</p>
<p>The <i>README</i> file for general stuff.</p>
<p>The <i>Artistic</i> and <i>Copying</i> files for copyright information.</p>
