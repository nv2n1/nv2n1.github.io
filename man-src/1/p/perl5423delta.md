---
title: "perl5423delta(1)"
name: "perl5423delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5423delta/"
description: "perldelta – what is new for perl v5.42.3"
---

<p>perldelta – what is new for perl v5.42.3</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.42.2 release and the 5.42.3 release.</p>
<p>If you are upgrading from an earlier release such as 5.42.1, first read perl5422delta, which describes differences between 5.42.1 and 5.42.2.</p> <h2>Security</h2> <h3>CVE-2026-8376 - Buffer overflow in Perl_study_chunk</h3>
<p>Perl_study_chunk in regcomp_study.c checked the size of the joined substring buffer in characters rather than bytes. On 32-bit builds, this can lead to an integer overflow of the size of the buffer leading to out-of-bounds writes.</p> <h3>CVE-2026-57432 - Buffer overflow in S_measure_struct</h3>
<p>If you call &quot;pack&quot; or &quot;unpack&quot; to operate on a structure whose computed size is too large to fit in memory, an integer overflow could happen that would result in a buffer overflow. This usually happens as a result of embedding a large number as the repeat count for an item.</p> <h3>CVE-2026-13221 - Regex trie 16-bit field overflow</h3>
<p>The trie optimization in the regex engine could overflow in an alternation with more than ~65k branches. This could cause both false positives and false negatives on such regular expressions.</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with 5.42.2. If any exist, they are bugs, and we request that you submit a report. See &quot;Reporting Bugs&quot; below.</p> <h2>Modules and Pragmata</h2> <h3>Updated Modules and Pragmata</h3>
<ul> <li>Archive::Tar has been upgraded from version 3.04 to 3.12. <p>This fixes CVE-2026-9538, CVE-2026-42496, and CVE-2026-42497.</p> </li> <li>Compress::Raw::Bzip2 has been upgraded from version 2.213 to 2.218.</li> <li>HTTP::Tiny has been upgraded from version 0.090 to 0.096. <p>This fixes CVE-2026-7010 and CVE-2026-7017.</p> </li> <li>IO::Compress has been upgraded from version 2.213 to 2.223. <p>This fixes CVE-2025-15649, CVE-2026-48961, CVE-2026-48962, and CVE-2026-48959.</p> </li> <li>Module::CoreList has been upgraded from version 5.20260329_42 to 5.20260802_42.</li> <li>Socket has been upgraded from version 2.038 to 2.041. <p>This fixes CVE-2026-12087.</p> </li> <li>Storable has been upgraded from version 3.37 to 3.37_01. <p>This fixes CVE-2026-57433.</p> </li>
</ul> <h2>Documentation</h2> <h3>Changes to Existing Documentation</h3>
<p>We have attempted to update the documentation to reflect the changes listed in this document. If you find any we have missed, open an issue at &lt;https://github.com/Perl/perl5/issues&gt;.</p> <h2>Diagnostics</h2>
<p>The following additions or changes have been made to diagnostic output, including warnings and fatal error messages. For the complete list of diagnostic messages, see perldiag.</p> <h3>New Diagnostics</h3>
<p><i>New Errors</i></p>
<dl> 
<dt>•</dt> 
<dd>Pack template structure size is too large <p>(F) You called &quot;pack&quot; or &quot;unpack&quot; to operate on a structure, whose computed size is too large to fit in memory. This usually happens as a result of embedding a large number as the repeat count for an item.</p> </dd>
</dl> <h2>Testing</h2>
<p>Tests were added and changed to reflect the other additions and changes in this release.</p> <h2>Acknowledgements</h2>
<p>Perl 5.42.3 represents approximately 4 months of development since Perl 5.42.2 and contains approximately 4,000 lines of changes across 120 files from 14 authors.</p>
<p>Excluding auto-generated files, documentation and release tools, there were approximately 1,700 lines of changes to 59 .pm, .t, .c and .h files.</p>
<p>Perl continues to flourish into its fourth decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.42.3:</p>
<p>Aristotle Pagaltzis, Chris 'BinGOs' Williams, E. Choroba, Eric Herman, Karen Etheridge, Karl Williamson, Leon Timmermans, Paul Evans, Paul Marquess, Philippe Bruhat (BooK), Richard Leach, Steve Hay, Thibault Duponchelle, Tony Cook.</p>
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
