---
title: "perl5422delta(1)"
name: "perl5422delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5422delta/"
description: "perl5422delta – what is new for perl v5.42.2"
---

<p>perl5422delta – what is new for perl v5.42.2</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.42.1 release and the 5.42.2 release.</p>
<p>If you are upgrading from an earlier release such as 5.42.0, first read perl5421delta, which describes differences between 5.42.0 and 5.42.1.</p> <h2>Security</h2> <h3>[CVE-2026-4176] Vulnerability in Compress::Raw::Zlib</h3>
<p>Compress::Raw::Zlib is included in Perl as a dual-life core module, and was vulnerable to [CVE-2026-3381 &lt;https://www.cve.org/CVERecord?id=CVE-2026-3381&gt;] due to a vendored version of zlib which had several vulnerabilities, including [CVE-2026-27171 &lt;https://www.cve.org/CVERecord?id=CVE-2026-27171&gt;].</p>
<p>This problem was assigned [CVE-2026-4176 &lt;https://www.cve.org/CVERecord?id=CVE-2026-4176&gt;] by the CPAN Security Group &lt;https://security.metacpan.org/&gt;.</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with 5.42.1. If any exist, they are bugs, and we request that you submit a report. See &quot;Reporting Bugs&quot; below.</p> <h2>Modules and Pragmata</h2> <h3>Updated Modules and Pragmata</h3>
<ul> <li>Compress::Raw::Zlib has been upgraded from version 2.213 to 2.222.</li> <li>Module::CoreList has been upgraded from version 5.20260308 to 5.20260329_42.</li>
</ul> <h2>Documentation</h2> <h3>Changes to Existing Documentation</h3>
<p>We have attempted to update the documentation to reflect the changes listed in this document. If you find any we have missed, open an issue at &lt;https://github.com/Perl/perl5/issues&gt;.</p> <h2>Testing</h2>
<p>Tests were added and changed to reflect the other additions and changes in this release.</p> <h2>Acknowledgements</h2>
<p>Perl 5.42.2 represents approximately 3 weeks of development since Perl 5.42.1 and contains approximately 2,900 lines of changes across 57 files from 6 authors.</p>
<p>Excluding auto-generated files, documentation and release tools, there were approximately 1,900 lines of changes to 23 .pm, .t, .c and .h files.</p>
<p>Perl continues to flourish into its fourth decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.42.2:</p>
<p>Eric Herman, James E Keenan, Olaf Alders, Paul Marquess, Richard Leach, Steve Hay.</p>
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
