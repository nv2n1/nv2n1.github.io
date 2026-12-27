---
title: "perl5385delta(1)"
name: "perl5385delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5385delta/"
description: "perl5385delta – what is new for perl v5.38.5"
---

<p>perl5385delta – what is new for perl v5.38.5</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.38.4 release and the 5.38.5 release.</p>
<p>If you are upgrading from an earlier release such as 5.38.3, first read perl5384delta, which describes differences between 5.38.3 and 5.38.4.</p> <h2>Security</h2> <h3>[CVE-2025-40909] Perl threads have a working directory race condition where file operations may target unintended paths</h3>
<p>Perl thread cloning had a working directory race condition where file operations may target unintended paths. Perl 5.38 will no longer chdir to each handle.</p>
<p>This problem was discovered by Vincent Lefèvre via [GH #23010 &lt;https://github.com/Perl/perl5/issues/23010&gt;] and assigned [CVE-2025-40909 &lt;https://lists.security.metacpan.org/cve-announce/msg/30017499/&gt;] by the CPAN Security Group &lt;https://security.metacpan.org/&gt;.</p>
<p>Fixes were provided via [GH #23019 &lt;https://github.com/Perl/perl5/pull/23019&gt;] and [GH #23361 &lt;https://github.com/Perl/perl5/pull/23361&gt;].</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with 5.38.4. If any exist, they are bugs, and we request that you submit a report. See &quot;Reporting Bugs&quot; below.</p> <h2>Modules and Pragmata</h2> <h3>Updated Modules and Pragmata</h3>
<dl> 
<dt>•</dt> 
<dd>Module::CoreList has been upgraded from version 5.20250413_38 to 5.20250803_38.</dd>
</dl> <h2>Documentation</h2> <h3>Changes to Existing Documentation</h3>
<p>We have attempted to update the documentation to reflect the changes listed in this document. If you find any we have missed, open an issue at &lt;https://github.com/Perl/perl5/issues&gt;.</p> <h2>Testing</h2>
<p>Tests were added and changed to reflect the other additions and changes in this release.</p> <h2>Acknowledgements</h2>
<p>Perl 5.38.5 represents approximately 4 months of development since Perl 5.38.4 and contains approximately 3,300 lines of changes across 46 files from 8 authors.</p>
<p>Excluding auto-generated files, documentation and release tools, there were approximately 1,100 lines of changes to 7 .pm, .t, .c and .h files.</p>
<p>Perl continues to flourish into its fourth decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.38.5:</p>
<p>James E Keenan, Karen Etheridge, Leon Timmermans, Lukas Mai, Philippe Bruhat (BooK), Richard Leach, Steve Hay, Thibault Duponchelle.</p>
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
