---
title: "perl5384delta(1)"
name: "perl5384delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5384delta/"
description: "perl5384delta – what is new for perl v5.38.4"
---

<p>perl5384delta – what is new for perl v5.38.4</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.38.3 release and the 5.38.4 release.</p>
<p>If you are upgrading from an earlier release such as 5.38.2, first read perl5383delta, which describes differences between 5.38.2 and 5.38.3.</p> <h2>Security</h2> <h3>[CVE-2024-56406] Heap buffer overflow vulnerability with tr//</h3>
<p>A heap buffer overflow vulnerability was discovered in Perl.</p>
<p>When there are non-ASCII bytes in the left-hand-side of the &quot;tr&quot; operator, S_do_trans_invmap() can overflow the destination pointer &quot;d&quot;.</p>

<pre>  $ perl -e '$_ = &quot;\x{FF}&quot; x 1000000; tr/\xFF/\x{100}/;'
  Segmentation fault (core dumped)
</pre>
<p>It is believed that this vulnerability can enable Denial of Service or Arbitrary Code Execution attacks on platforms that lack sufficient defenses.</p>
<p>Discovered by: Nathan Mills.</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with 5.38.3. If any exist, they are bugs, and we request that you submit a report. See &quot;Reporting Bugs&quot; below.</p> <h2>Modules and Pragmata</h2> <h3>Updated Modules and Pragmata</h3>
<dl> 
<dt>•</dt> 
<dd>Module::CoreList has been upgraded from version 5.20250118_38 to 5.20250413_38.</dd>
</dl> <h2>Acknowledgements</h2>
<p>Perl 5.38.4 represents approximately 3 months of development since Perl 5.38.3 and contains approximately 1,500 lines of changes across 36 files from 7 authors.</p>
<p>Excluding auto-generated files, documentation and release tools, there were approximately 640 lines of changes to 5 .pm, .t, .c and .h files.</p>
<p>Perl continues to flourish into its fourth decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.38.4:</p>
<p>Karl Williamson, Lukas Mai, Max Maischein, Paul Evans, Richard Leach, Steve Hay, Thibault Duponchelle.</p>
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
