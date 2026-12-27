---
title: "perl5361delta(1)"
name: "perl5361delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5361delta/"
description: "perl5361delta – what is new for perl v5.36.1"
---

<p>perl5361delta – what is new for perl v5.36.1</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.36.0 release and the 5.36.1 release.</p>
<p>If you are upgrading from an earlier release such as 5.34.0, first read perl5360delta, which describes differences between 5.34.0 and 5.36.0.</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with 5.36.0. If any exist, they are bugs, and we request that you submit a report. See &quot;Reporting Bugs&quot; below.</p> <h2>Modules and Pragmata</h2> <h3>Updated Modules and Pragmata</h3>
<dl> 
<dt>•</dt> 
<dd>Module::CoreList has been upgraded from version 5.20220520 to 5.20230423.</dd>
</dl> <h2>Configuration and Compilation</h2>
<dl> 
<dt>•</dt> 
<dd>&quot;Configure&quot; probed for the return type of <b>malloc()</b> and <b>free()</b> by testing whether declarations for those functions produced a function type mismatch with the implementation. On Solaris, with a C++ compiler, this check always failed, since Solaris instead imports <b>malloc()</b> and <b>free()</b> from &quot;std::&quot; with &quot;using&quot; for C++ builds. Since the return types of <b>malloc()</b> and <b>free()</b> are well defined by the C standard, skip probing for them. &quot;Configure&quot; command-line arguments and hints can still override these type in the unlikely case that is needed. [GH #20806 &lt;https://github.com/Perl/perl5/issues/20806&gt;]</dd>
</dl> <h2>Testing</h2>
<p>Tests were added and changed to reflect the other additions and changes in this release.</p> <h2>Selected Bug Fixes</h2>
<ul> <li>An <b>eval()</b> as the last statement in a regex code block could trigger an interpreter panic; e.g.  <pre>    /(?{ ...; eval {....}; })/
    </pre> <p>[GH #19680 &lt;https://github.com/Perl/perl5/issues/19680&gt;]</p> </li> <li>An &quot;eval EXPR&quot; referring to a lexical sub defined in grandparent scope no longer produces an assertion failure. [GH #19857 &lt;https://github.com/Perl/perl5/issues/19857&gt;]</li> <li>Writing to a magic variables associated with the selected output handle, $^, $~, $=, &quot;$-&quot; and $%, no longer crashes perl if the IO object has been cleared from the selected output handle. [GH #20733 &lt;https://github.com/Perl/perl5/issues/20733&gt;]</li>
</ul> <h2>Acknowledgements</h2>
<p>Perl 5.36.1 represents approximately 11 months of development since Perl 5.36.0 and contains approximately 5,500 lines of changes across 62 files from 24 authors.</p>
<p>Excluding auto-generated files, documentation and release tools, there were approximately 1,600 lines of changes to 23 .pm, .t, .c and .h files.</p>
<p>Perl continues to flourish into its fourth decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.36.1:</p>
<p>Andreas König, Bram, Chris 'BinGOs' Williams, Craig A. Berry, Dagfinn Ilmari Mannsåker, David Mitchell, Elvin Aslanov, Florian Weimer, Graham Knop, Hugo van der Sanden, Karen Etheridge, Karl Williamson, Leon Timmermans, Matthew Horsfall, Max Maischein, Neil Bowers, Nicolas R, Renee Baecker, Ricardo Signes, Richard Leach, Steve Hay, Todd Rinaldo, Tony Cook, Yves Orton.</p>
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
