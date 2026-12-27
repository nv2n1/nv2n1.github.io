---
title: "perl5421delta(1)"
name: "perl5421delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5421delta/"
description: "perl5421delta – what is new for perl v5.42.1"
---

<p>perl5421delta – what is new for perl v5.42.1</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.42.0 release and the 5.42.1 release.</p>
<p>If you are upgrading from an earlier release such as 5.40.0, first read perl5420delta, which describes differences between 5.40.0 and 5.42.0.</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with Perl 5.42.0. If any exist, they are bugs, and we request that you submit a report. See &quot;Reporting Bugs&quot; below.</p> <h2>Modules and Pragmata</h2> <h3>Updated Modules and Pragmata</h3>
<ul> <li>Module::CoreList has been upgraded from version 5.20250702 to 5.20260308.</li> <li>POSIX has been upgraded from version 2.23 to 2.23_01.</li>
</ul> <h2>Documentation</h2> <h3>Changes to Existing Documentation</h3>
<p>We have attempted to update the documentation to reflect the changes listed in this document. If you find any we have missed, open an issue at &lt;https://github.com/Perl/perl5/issues&gt;.</p> <h2>Configuration and Compilation</h2>
<dl> 
<dt>•</dt> 
<dd>It is now possible to pass to <i>Configure</i> the values dealing with POSIX locale categories, overriding its automatic calculation of these. This enables cross-compilation to work. The easiest way to do this is to extract the C program that does the calculation from <i>Configure</i> and then run it on the target machine, and then pass the values it outputs to <i>Configure</i> on the other machine. <i>Porting/Glossary</i> has examples. [GH #22992 &lt;https://github.com/Perl/perl5/issues/22992&gt;]</dd>
</dl> <h2>Testing</h2>
<p>Tests were added and changed to reflect the other additions and changes in this release.</p> <h2>Platform Support</h2> <h3>Platform-Specific Notes</h3>
<dl> 
<dt>AIX</dt> 
<dd>Thread-safe locale handling has been turned off on all releases due to apparent bugs in the underlying operating system support. [GH #23825 &lt;https://github.com/Perl/perl5/issues/23825&gt;]</dd> 
<dt>Win32</dt> 
<dd>Fix builds with &quot;USE_IMP_SYS&quot; defined but &quot;USE_ITHREADS&quot; not defined.</dd>
</dl> <h2>Selected Bug Fixes</h2>
<ul> <li>&quot;use 5.42&quot; now turns on &quot;use source::encoding &quot;ascii&quot;&quot; for the remainder of the line (besides subsequent lines). [GH #23881 &lt;https://github.com/Perl/perl5/issues/23881&gt;]</li> <li>Perl 5.42.0 does not handle the transition to/from daylight savings time properly. The time and/or timezone can be off by an hour in the intervals surrounding such transitions. This is a regression from earlier releases, and is now fixed. This bug was evident from perl space in the &quot;strftime&quot; in POSIX function, and in XS code with any of &quot;my_strftime&quot; in perlapi, &quot;sv_strftime_ints&quot; in perlapi, or &quot;sv_strftime_tm&quot; in perlapi. [GH #23878 &lt;https://github.com/Perl/perl5/issues/23878&gt;]</li> <li>Certain constructs involving a two-variable &quot;for&quot; loop would crash the perl compiler in Perl 5.42.0:  <pre>    # Two-variable for loop over a list returned from a method call:
    for my ($x, $y) (Some::Class-&gt;foo()) { ... }
    for my ($x, $y) ($object-&gt;foo()) { ... }
    </pre> <p>and</p>  <pre>    # Two-variable for loop over a list returned from a call to a
    # lexical(ly imported) subroutine, all inside a lexically scoped
    # or anonymous subroutine:
    my sub foo { ... }
    my $fn = sub {
        for my ($x, $y) (foo()) { ... }
    };
    use builtin qw(indexed);  # lexical import!
    my sub bar {
        for my ($x, $y) (indexed(...)) { ... }
    }
    </pre> <p>These have been fixed. [GH #23405 &lt;https://github.com/Perl/perl5/issues/23405&gt;]</p> </li> <li>Since Perl 5.32.0, the second branch of a ternary condition operator wasn't getting the correct autovivification context applied. For example in something like  <pre>    @{ $cond ? $h{foo} : $h{bar} } = ...;
    </pre> <p>the first branch would correctly autovivify $h{foo} to an array ref, but the second branch might incorrectly autovivify $h{bar} to a hash ref. [GH #18669 &lt;https://github.com/Perl/perl5/issues/18669&gt;].</p> </li>
</ul> <h2>Acknowledgements</h2>
<p>Perl 5.42.1 represents approximately 8 months of development since Perl 5.42.0 and contains approximately 7,200 lines of changes across 55 files from 12 authors.</p>
<p>Excluding auto-generated files, documentation and release tools, there were approximately 1,700 lines of changes to 16 .pm, .t, .c and .h files.</p>
<p>Perl continues to flourish into its fourth decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.42.1:</p>
<p>David Mitchell, Eric Herman, Karen Etheridge, Karl Williamson, Lukas Mai, Max Maischein, Philippe Bruhat (BooK), Richard Leach, Steve Hay, Thibault Duponchelle, Tony Cook, Yitzchak Scott-Thoennes.</p>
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
