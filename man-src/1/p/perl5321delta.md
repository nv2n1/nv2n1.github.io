---
title: "perl5321delta(1)"
name: "perl5321delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5321delta/"
description: "perl5321delta – what is new for perl v5.32.1"
---

<p>perl5321delta – what is new for perl v5.32.1</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.32.0 release and the 5.32.1 release.</p>
<p>If you are upgrading from an earlier release such as 5.30.0, first read perl5320delta, which describes differences between 5.30.0 and 5.32.0.</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with Perl 5.32.0. If any exist, they are bugs, and we request that you submit a report. See &quot;Reporting Bugs&quot; below.</p> <h2>Modules and Pragmata</h2> <h3>Updated Modules and Pragmata</h3>
<ul> <li>Data::Dumper has been upgraded from version 2.174 to 2.174_01. <p>A number of memory leaks have been fixed.</p> </li> <li>DynaLoader has been upgraded from version 1.47 to 1.47_01.</li> <li>Module::CoreList has been upgraded from version 5.20200620 to 5.20210123.</li> <li>Opcode has been upgraded from version 1.47 to 1.48. <p>A warning has been added about evaluating untrusted code with the perl interpreter.</p> </li> <li>Safe has been upgraded from version 2.41 to 2.41_01. <p>A warning has been added about evaluating untrusted code with the perl interpreter.</p> </li>
</ul> <h2>Documentation</h2> <h3>New Documentation</h3>
<p><i>perlgov</i></p>
<p>Documentation of the newly formed rules of governance for Perl.</p>
<p><i>perlsecpolicy</i></p>
<p>Documentation of how the Perl security team operates and how the team evaluates new security reports.</p> <h3>Changes to Existing Documentation</h3>
<p>We have attempted to update the documentation to reflect the changes listed in this document. If you find any we have missed, open an issue at &lt;https://github.com/Perl/perl5/issues&gt;.</p>
<p>Additionally, the following selected changes have been made:</p>
<p><i>perlop</i></p>
<dl> 
<dt>•</dt> 
<dd>Document range op behaviour change.</dd>
</dl> <h2>Diagnostics</h2>
<p>The following additions or changes have been made to diagnostic output, including warnings and fatal error messages. For the complete list of diagnostic messages, see perldiag.</p> <h3>Changes to Existing Diagnostics</h3>
<dl> 
<dt>•</dt> 
<dd>\K not permitted in lookahead/lookbehind in regex; marked by &lt;-- HERE in m/%s/ <p>This error was incorrectly produced in some cases involving nested lookarounds. This has been fixed.</p> <p>[GH #18123 &lt;https://github.com/Perl/perl5/issues/18123&gt;]</p> </dd>
</dl> <h2>Configuration and Compilation</h2>
<ul> <li>Newer 64-bit versions of the Intel C/C++ compiler are now recognized and have the correct flags set.</li> <li>We now trap SIGBUS when <i>Configure</i> checks for &quot;va_copy&quot;. <p>On several systems the attempt to determine if we need &quot;va_copy&quot; or similar results in a SIGBUS instead of the expected SIGSEGV, which previously caused a core dump.</p> <p>[GH #18148 &lt;https://github.com/Perl/perl5/issues/18148&gt;]</p> </li>
</ul> <h2>Testing</h2>
<p>Tests were added and changed to reflect the other additions and changes in this release.</p> <h2>Platform Support</h2> <h3>Platform-Specific Notes</h3>
<dl> 
<dt>MacOS (Darwin)</dt> 
<dd>The hints file for darwin has been updated to handle future macOS versions beyond 10. Perl can now be built on macOS Big Sur. <p>[GH #17946 &lt;https://github.com/Perl/perl5/issues/17946&gt;, GH #18406 &lt;https://github.com/Perl/perl5/issues/18406&gt;]</p> </dd> 
<dt>Minix</dt> 
<dd>Build errors on Minix have been fixed. <p>[GH #17908 &lt;https://github.com/Perl/perl5/issues/17908&gt;]</p> </dd>
</dl> <h2>Selected Bug Fixes</h2>
<ul> <li>Some list assignments involving &quot;undef&quot; on the left-hand side were over-optimized and produced incorrect results. <p>[GH #16685 &lt;https://github.com/Perl/perl5/issues/16685&gt;, GH #17816 &lt;https://github.com/Perl/perl5/issues/17816&gt;]</p> </li> <li>Fixed a bug in which some regexps with recursive subpatterns matched incorrectly. <p>[GH #18096 &lt;https://github.com/Perl/perl5/issues/18096&gt;]</p> </li> <li>Fixed a deadlock that hung the build when Perl is compiled for debugging memory problems and has PERL_MEM_LOG enabled. <p>[GH #18341 &lt;https://github.com/Perl/perl5/issues/18341&gt;]</p> </li> <li>Fixed a crash in the use of chained comparison operators when run under &quot;no warnings 'uninitialized'&quot;. <p>[GH #17917 &lt;https://github.com/Perl/perl5/issues/17917&gt;, GH #18380 &lt;https://github.com/Perl/perl5/issues/18380&gt;]</p> </li> <li>Exceptions thrown from destructors during global destruction are no longer swallowed. <p>[GH #18063 &lt;https://github.com/Perl/perl5/issues/18063&gt;]</p> </li>
</ul> <h2>Acknowledgements</h2>
<p>Perl 5.32.1 represents approximately 7 months of development since Perl 5.32.0 and contains approximately 7,000 lines of changes across 80 files from 23 authors.</p>
<p>Excluding auto-generated files, documentation and release tools, there were approximately 1,300 lines of changes to 23 .pm, .t, .c and .h files.</p>
<p>Perl continues to flourish into its fourth decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.32.1:</p>
<p>Adam Hartley, Andy Dougherty, Dagfinn Ilmari Mannsåker, Dan Book, David Mitchell, Graham Knop, Graham Ollis, Hauke D, H.Merijn Brand, Hugo van der Sanden, John Lightsey, Karen Etheridge, Karl Williamson, Leon Timmermans, Max Maischein, Nicolas R., Ricardo Signes, Richard Leach, Sawyer X, Sevan Janiyan, Steve Hay, Tom Hukins, Tony Cook.</p>
<p>The list above is almost certainly incomplete as it is automatically generated from version control history. In particular, it does not include the names of the (very much appreciated) contributors who reported issues to the Perl bug tracker.</p>
<p>Many of the changes included in this version originated in the CPAN modules included in Perl's core. We're grateful to the entire CPAN community for helping Perl to flourish.</p>
<p>For a more complete list of all of Perl's historical contributors, please see the <i>AUTHORS</i> file in the Perl source distribution.</p> <h2>Reporting Bugs</h2>
<p>If you find what you think is a bug, you might check the perl bug database at &lt;https://github.com/Perl/perl5/issues&gt;. There may also be information at &lt;http://www.perl.org/&gt;, the Perl Home Page.</p>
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
