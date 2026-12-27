---
title: "perl5302delta(1)"
name: "perl5302delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5302delta/"
description: "perl5302delta – what is new for perl v5.30.2"
---

<p>perl5302delta – what is new for perl v5.30.2</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.30.1 release and the 5.30.2 release.</p>
<p>If you are upgrading from an earlier release such as 5.30.0, first read perl5301delta, which describes differences between 5.30.0 and 5.30.1.</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with 5.30.0. If any exist, they are bugs, and we request that you submit a report. See &quot;Reporting Bugs&quot; below.</p> <h2>Modules and Pragmata</h2> <h3>Updated Modules and Pragmata</h3>
<ul> <li>Compress::Raw::Bzip2 has been upgraded from version 2.084 to 2.089.</li> <li>Module::CoreList has been upgraded from version 5.20191110 to 5.20200314.</li>
</ul> <h2>Documentation</h2> <h3>Changes to Existing Documentation</h3>
<p>We have attempted to update the documentation to reflect the changes listed in this document. If you find any we have missed, send email to &lt;https://github.com/Perl/perl5/issues&gt;.</p> <h2>Configuration and Compilation</h2>
<dl> 
<dt>•</dt> 
<dd>GCC 10 is now supported by <i>Configure</i>.</dd>
</dl> <h2>Testing</h2>
<p>Tests were added and changed to reflect the other additions and changes in this release.</p> <h2>Platform Support</h2> <h3>Platform-Specific Notes</h3>
<dl> 
<dt>Windows</dt> 
<dd>The MYMALLOC (PERL_MALLOC) build on Windows has been fixed.</dd>
</dl> <h2>Selected Bug Fixes</h2>
<ul> <li><b>printf()</b> or <b>sprintf()</b> with the %n format no longer cause a panic on debugging builds, or report an incorrectly cached length value when producing &quot;SVfUTF8&quot; flagged strings. <p>[GH #17221 &lt;https://github.com/Perl/perl5/issues/17221&gt;]</p> </li> <li>A memory leak in regular expression patterns has been fixed. <p>[GH #17218 &lt;https://github.com/Perl/perl5/issues/17218&gt;]</p> </li> <li>A read beyond buffer in grok_infnan has been fixed. <p>[GH #17370 &lt;https://github.com/Perl/perl5/issues/17370&gt;]</p> </li> <li>An assertion failure in the regular expression engine has been fixed. <p>[GH #17372 &lt;https://github.com/Perl/perl5/issues/17372&gt;]</p> </li> <li>&quot;(?{...})&quot; eval groups in regular expressions no longer unintentionally trigger &quot;EVAL without pos change exceeded limit in regex&quot;. <p>[GH #17490 &lt;https://github.com/Perl/perl5/issues/17490&gt;]</p> </li>
</ul> <h2>Acknowledgements</h2>
<p>Perl 5.30.2 represents approximately 4 months of development since Perl 5.30.1 and contains approximately 2,100 lines of changes across 110 files from 15 authors.</p>
<p>Excluding auto-generated files, documentation and release tools, there were approximately 920 lines of changes to 30 .pm, .t, .c and .h files.</p>
<p>Perl continues to flourish into its fourth decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.30.2:</p>
<p>Chris 'BinGOs' Williams, Dan Book, David Mitchell, Hugo van der Sanden, Karen Etheridge, Karl Williamson, Matthew Horsfall, Nicolas R., Petr Písař, Renee Baecker, Sawyer X, Steve Hay, Tomasz Konojacki, Tony Cook, Yves Orton.</p>
<p>The list above is almost certainly incomplete as it is automatically generated from version control history. In particular, it does not include the names of the (very much appreciated) contributors who reported issues to the Perl bug tracker.</p>
<p>Many of the changes included in this version originated in the CPAN modules included in Perl's core. We're grateful to the entire CPAN community for helping Perl to flourish.</p>
<p>For a more complete list of all of Perl's historical contributors, please see the <i>AUTHORS</i> file in the Perl source distribution.</p> <h2>Reporting Bugs</h2>
<p>If you find what you think is a bug, you might check the perl bug database at &lt;https://rt.perl.org/&gt;. There may also be information at &lt;http://www.perl.org/&gt;, the Perl Home Page.</p>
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
