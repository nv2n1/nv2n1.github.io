---
title: "perl5401delta(1)"
name: "perl5401delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5401delta/"
description: "perl5401delta – what is new for perl v5.40.1"
---

<p>perl5401delta – what is new for perl v5.40.1</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.40.0 release and the 5.40.1 release.</p>
<p>If you are upgrading from an earlier release such as 5.38.0, first read perl5400delta, which describes differences between 5.38.0 and 5.40.0.</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with 5.40.0. If any exist, they are bugs, and we request that you submit a report. See &quot;Reporting Bugs&quot; below.</p> <h2>Modules and Pragmata</h2> <h3>Updated Modules and Pragmata</h3>
<ul> <li>File::Spec has been upgraded from version 3.90 to 3.91.</li> <li>Module::CoreList has been upgraded from version 5.20240609 to 5.20250118_40.</li> <li>warnings has been upgraded from version 1.69 to 1.70.</li>
</ul> <h2>Documentation</h2> <h3>Changes to Existing Documentation</h3>
<p>We have attempted to update the documentation to reflect the changes listed in this document. If you find any we have missed, open an issue at &lt;https://github.com/Perl/perl5/issues&gt;.</p> <h2>Configuration and Compilation</h2>
<ul> <li>Fixed compilation on platforms (e.g. &quot;Gentoo Prefix&quot;) with only a C locale. [GH #22569 &lt;https://github.com/Perl/perl5/issues/22569&gt;] Bug first reported downstream at bugs.gentoo.org/939014 &lt;https://bugs.gentoo.org/939014&gt;.</li> <li>Fixed compilation error on some systems due to a typo in a <b>printf()</b> format. [GH #22793 &lt;https://github.com/Perl/perl5/issues/22793&gt;]</li>
</ul> <h2>Testing</h2>
<p>Tests were added and changed to reflect the other additions and changes in this release.</p> <h2>Selected Bug Fixes</h2>
<ul> <li>Starting in Perl 5.39.8, &quot;&quot;strftime&quot;&quot; in POSIX would crash or produce odd errors (such as &quot;Out of memory in perl:util:safesysmalloc&quot;) when given a format string that wasn't actually a string, but a number, &quot;undef&quot;, or an object (even one with overloaded string conversion). <p>Now &quot;strftime&quot; stringifies its first argument, as before. [GH #22498 &lt;https://github.com/Perl/perl5/issues/22498&gt;]</p> </li> <li>Builds with &quot;-msse&quot; and quadmath on 32-bit x86 systems would crash with a misaligned access early in the build. [GH #22577 &lt;https://github.com/Perl/perl5/issues/22577&gt;]</li> <li>Using &quot;goto&quot; to tail call, or using the <b>call_sv()</b> and related APIs to call, any of <b>trim()</b>, <b>refaddr()</b>, <b>reftype()</b>, <b>ceil()</b>, <b>floor()</b> or <b>stringify()</b> in the &quot;builtin::&quot; package would crash or assert due to a &quot;TARG&quot; handling bug. [GH #22542 &lt;https://github.com/Perl/perl5/issues/22542&gt;]</li> <li>Fixed an issue where utf8n_to_uvchr() failed to correctly identify certain invalid UTF-8 sequences as invalid. Specifically, sequences that start with continuation bytes or unassigned bytes could cause unexpected behaviour or a panic. This fix ensures that such invalid sequences are now properly detected and handled. This correction also resolves related issues in modules that handle UTF-8 processing, such as Encode.</li> <li>Fixed a double free error or possible memory leak when failing to compile certain regexps. [GH #21661 &lt;https://github.com/Perl/perl5/issues/21661&gt;]</li>
</ul> <h2>Acknowledgements</h2>
<p>Perl 5.40.1 represents approximately 7 months of development since Perl 5.40.0 and contains approximately 5,600 lines of changes across 54 files from 15 authors.</p>
<p>Excluding auto-generated files, documentation and release tools, there were approximately 1,800 lines of changes to 19 .pm, .t, .c and .h files.</p>
<p>Perl continues to flourish into its fourth decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.40.1:</p>
<p>Andrei Horodniceanu, Chris 'BinGOs' Williams, E. Choroba, Graham Knop, James E Keenan, Karen Etheridge, Karl Williamson, Lukas Mai, Masahiro Honma, Max Maischein, Philippe Bruhat (BooK), Richard Leach, Steve Hay, Thibault Duponchelle, Tony Cook.</p>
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
