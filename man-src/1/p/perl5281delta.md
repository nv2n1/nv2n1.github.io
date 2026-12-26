---

title: "perl5281delta(1)"
name: "perl5281delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5281delta/"
description: "perl5281delta – what is new for perl v5.28.1"
---

<p>perl5281delta – what is new for perl v5.28.1</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.28.0 release and the 5.28.1 release.</p>
<p>If you are upgrading from an earlier release such as 5.26.0, first read perl5280delta, which describes differences between 5.26.0 and 5.28.0.</p> <h2>Security</h2> <h3>[CVE-2018-18311] Integer overflow leading to buffer overflow and segmentation fault</h3>
<p>Integer arithmetic in Perl_my_setenv() could wrap when the combined length of the environment variable name and value exceeded around 0x7fffffff. This could lead to writing beyond the end of an allocated buffer with attacker supplied data.</p>
<p>[GH #16560] &lt;https://github.com/Perl/perl5/issues/16560&gt;</p> <h3>[CVE-2018-18312] Heap-buffer-overflow write in S_regatom (regcomp.c)</h3>
<p>A crafted regular expression could cause heap-buffer-overflow write during compilation, potentially allowing arbitrary code execution.</p>
<p>[GH #16649] &lt;https://github.com/Perl/perl5/issues/16649&gt;</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with 5.28.0. If any exist, they are bugs, and we request that you submit a report. See &quot;Reporting Bugs&quot; below.</p> <h2>Modules and Pragmata</h2> <h3>Updated Modules and Pragmata</h3>
<dl> 
<dt>•</dt> 
<dd>Module::CoreList has been upgraded from version 5.20180622 to 5.20181129_28.</dd>
</dl> <h2>Selected Bug Fixes</h2>
<ul> <li>Perl 5.28 introduced an index() optimization when comparing to -1 (or indirectly, e.g. &gt;= 0). When this optimization was triggered inside a &quot;when&quot; clause it caused a warning (&quot;Argument %s isn't numeric in smart match&quot;). This has now been fixed. [GH #16626] &lt;https://github.com/Perl/perl5/issues/16626&gt;</li> <li>Matching of decimal digits in script runs, introduced in Perl 5.28, had a bug that led to &quot;1\N{THAI DIGIT FIVE}&quot; matching &quot;/^(*sr:\d+)$/&quot; when it should not. This has now been fixed.</li> <li>The new in-place editing code no longer leaks directory handles. [GH #16602] &lt;https://github.com/Perl/perl5/issues/16602&gt;</li>
</ul> <h2>Acknowledgements</h2>
<p>Perl 5.28.1 represents approximately 5 months of development since Perl 5.28.0 and contains approximately 6,100 lines of changes across 44 files from 12 authors.</p>
<p>Excluding auto-generated files, documentation and release tools, there were approximately 700 lines of changes to 12 .pm, .t, .c and .h files.</p>
<p>Perl continues to flourish into its fourth decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.28.1:</p>
<p>Aaron Crane, Abigail, Chris 'BinGOs' Williams, Dagfinn Ilmari Mannsåker, David Mitchell, James E Keenan, John SJ Anderson, Karen Etheridge, Karl Williamson, Sawyer X, Steve Hay, Tony Cook.</p>
<p>The list above is almost certainly incomplete as it is automatically generated from version control history. In particular, it does not include the names of the (very much appreciated) contributors who reported issues to the Perl bug tracker.</p>
<p>Many of the changes included in this version originated in the CPAN modules included in Perl's core. We're grateful to the entire CPAN community for helping Perl to flourish.</p>
<p>For a more complete list of all of Perl's historical contributors, please see the <i>AUTHORS</i> file in the Perl source distribution.</p> <h2>Reporting Bugs</h2>
<p>If you find what you think is a bug, you might check the perl bug database at &lt;https://rt.perl.org/&gt; . There may also be information at &lt;http://www.perl.org/&gt; , the Perl Home Page.</p>
<p>If you believe you have an unreported bug, please run the perlbug program included with your release. Be sure to trim your bug down to a tiny but sufficient test case. Your bug report, along with the output of &quot;perl -V&quot;, will be sent off to perlbug@perl.org to be analysed by the Perl porting team.</p>
<p>If the bug you are reporting has security implications which make it inappropriate to send to a publicly archived mailing list, then see &quot;SECURITY VULNERABILITY CONTACT INFORMATION&quot; in perlsec for details of how to report the issue.</p> <h2>Give Thanks</h2>
<p>If you wish to thank the Perl 5 Porters for the work we had done in Perl 5, you can do so by running the &quot;perlthanks&quot; program:</p>

<pre>    perlthanks
</pre>
<p>This will send an email to the Perl 5 Porters list with your show of thanks.</p> <h2>SEE ALSO</h2>
<p>The <i>Changes</i> file for an explanation of how to view exhaustive details on what changed.</p>
<p>The <i>INSTALL</i> file for how to build Perl.</p>
<p>The <i>README</i> file for general stuff.</p>
<p>The <i>Artistic</i> and <i>Copying</i> files for copyright information.</p>
