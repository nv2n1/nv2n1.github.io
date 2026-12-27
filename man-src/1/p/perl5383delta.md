---
title: "perl5383delta(1)"
name: "perl5383delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5383delta/"
description: "perl5383delta – what is new for perl v5.38.3"
---

<p>perl5383delta – what is new for perl v5.38.3</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.38.2 release and the 5.38.3 release.</p>
<p>If you are upgrading from an earlier release such as 5.38.1, first read perl5382delta, which describes differences between 5.38.1 and 5.38.2.</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with 5.38.2. If any exist, they are bugs, and we request that you submit a report. See &quot;Reporting Bugs&quot; below.</p> <h2>Modules and Pragmata</h2> <h3>Updated Modules and Pragmata</h3>
<ul> <li>DynaLoader has been upgraded from version 1.54 to 1.54_01. <p>This fixes an error when building Perl on OS X 10.3. [GH #21751 &lt;https://github.com/Perl/perl5/issues/21751&gt;]</p> </li> <li>Module::CoreList has been upgraded from version 5.20231129 to 5.20250118_38.</li>
</ul> <h2>Documentation</h2> <h3>Changes to Existing Documentation</h3>
<p>We have attempted to update the documentation to reflect the changes listed in this document. If you find any we have missed, open an issue at &lt;https://github.com/Perl/perl5/issues&gt;.</p> <h2>Testing</h2>
<p>Tests were added and changed to reflect the other additions and changes in this release.</p> <h2>Selected Bug Fixes</h2>
<ul> <li>&quot;use 5.36;&quot; or later didn't enable the post parse reporting of Name &quot;%s::%s&quot; used only once: possible typo warnings when enabling warnings. [GH #21271 &lt;https://github.com/Perl/perl5/issues/21271&gt;]</li> <li>Fixed a crash or assertion when cleaning up a closure that refers to an outside &quot;our&quot; sub. [GH #21067 &lt;https://github.com/Perl/perl5/issues/21067&gt;]</li> <li>Don't clear the integer flag &quot;IOK&quot; from lines in the &quot;@{&quot;_&lt;$sourcefile&quot;}&quot; array when a &quot;dbstate&quot; op is removed for that line. This was broken when fixing [GH #19198 &lt;https://github.com/Perl/perl5/issues/19198&gt;]. [GH #21564 &lt;https://github.com/Perl/perl5/issues/21564&gt;]</li> <li>Fixed an issue where utf8n_to_uvchr() failed to correctly identify certain invalid UTF-8 sequences as invalid. Specifically, sequences that start with continuation bytes or unassigned bytes could cause unexpected behaviour or a panic. This fix ensures that such invalid sequences are now properly detected and handled. This correction also resolves related issues in modules that handle UTF-8 processing, such as Encode.</li> <li>Builds with &quot;-msse&quot; and quadmath on 32-bit x86 systems would crash with a misaligned access early in the build. [GH #22577 &lt;https://github.com/Perl/perl5/issues/22577&gt;]</li> <li>Fixed a bug introduced in Perl 5.34 whereby uninitialized data in the underlying array of an AV after it has been unshifted and resized could lead to segmentation faults or other errors depending on the data. [GH #21235 &lt;https://github.com/Perl/perl5/issues/21235&gt;]</li> <li>Fixed an issue where Perl sometimes failed to correctly toggle into a dot radix locale. [GH #21746 &lt;https://github.com/Perl/perl5/issues/21746&gt;] [GH #22176 &lt;https://github.com/Perl/perl5/issues/22176&gt;]</li> <li>Stopped certain syntax errors from provoking core dumps due to a double free of an OP. [GH #21724 &lt;https://github.com/Perl/perl5/issues/21724&gt;]</li> <li>Fixed a double free error or possible memory leak when failing to compile certain regexps. [GH #21661 &lt;https://github.com/Perl/perl5/issues/21661&gt;]</li> <li>Fixed the initialization of Perl's <b>querylocale()</b> emulation so that the locale is set correctly if the environment specifies a non-C locale. [GH #21366 &lt;https://github.com/Perl/perl5/issues/21366&gt;]</li>
</ul> <h2>Acknowledgements</h2>
<p>Perl 5.38.3 represents approximately 14 months of development since Perl 5.38.2 and contains approximately 5,600 lines of changes across 62 files from 22 authors.</p>
<p>Excluding auto-generated files, documentation and release tools, there were approximately 2,600 lines of changes to 20 .pm, .t, .c and .h files.</p>
<p>Perl continues to flourish into its fourth decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.38.3:</p>
<p>Anton Voloshin, Chris 'BinGOs' Williams, Dagfinn Ilmari Mannsåker, E. Choroba, Elvin Aslanov, Graham Knop, James E Keenan, Karen Etheridge, Karl Williamson, Lukas Mai, Masahiro Honma, Matthew Horsfall, Max Maischein, Paul Evans, Philippe Bruhat (BooK), Renee Baecker, Ricardo Signes, Richard Leach, Steve Hay, Thibault Duponchelle, Tony Cook, Yves Orton.</p>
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
