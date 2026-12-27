---
title: "perl5341delta(1)"
name: "perl5341delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5341delta/"
description: "perl5341delta – what is new for perl v5.34.1"
---

<p>perl5341delta – what is new for perl v5.34.1</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.34.0 release and the 5.34.1 release.</p>
<p>If you are upgrading from an earlier release such as 5.32.0, first read perl5340delta, which describes differences between 5.32.0 and 5.34.0.</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with 5.34.0. If any exist, they are bugs, and we request that you submit a report. See &quot;Reporting Bugs&quot; below.</p> <h2>Modules and Pragmata</h2> <h3>Updated Modules and Pragmata</h3>
<ul> <li>B::Deparse has been upgraded from version 1.56 to 1.57.</li> <li>Encode has been upgraded from version 3.08 to 3.08_01.</li> <li>GDBM_File has been upgraded from version 1.19 to 1.19_01.</li> <li>Module::CoreList has been upgraded from version 5.20210520 to 5.20220313.</li> <li>perl5db.pl has been upgraded from version 1.60 to 1.60_01.</li>
</ul> <h2>Testing</h2>
<p>Tests were added and changed to reflect the other additions and changes in this release.</p> <h3>Platform-Specific Notes</h3>
<dl> 
<dt>Windows</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Support for compiling perl on Windows using Microsoft Visual Studio 2022 (containing Visual C++ 14.3) has been added.</dd>
</dl>  <h2>Selected Bug Fixes</h2>
<ul> <li>B::Deparse now correctly handles try/catch blocks with more complex scopes. [GH #18874 &lt;https://github.com/Perl/perl5/issues/18874&gt;]</li> <li>try/catch now correctly returns the last evaluated expression when the catch block has more than one statement. [GH #18855 &lt;https://github.com/Perl/perl5/issues/18855&gt;]</li>
</ul> <h2>Acknowledgements</h2>
<p>Perl 5.34.1 represents approximately 10 months of development since Perl 5.34.0 and contains approximately 4,600 lines of changes across 60 files from 23 authors.</p>
<p>Excluding auto-generated files, documentation and release tools, there were approximately 1,100 lines of changes to 18 .pm, .t, .c and .h files.</p>
<p>Perl continues to flourish into its fourth decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.34.1:</p>
<p>Andrew Fresh, Atsushi Sugawara, Chris 'BinGOs' Williams, Dan Book, Hugo van der Sanden, James E Keenan, Karen Etheridge, Leon Timmermans, Matthew Horsfall, Max Maischein, Michiel Beijen, Neil Bowers, Nicolas R., Paul Evans, Renee Baecker, Ricardo Signes, Richard Leach, Sawyer X, Sergey Poznyakoff, Steve Hay, Tomasz Konojacki, Tony Cook, Yves Orton.</p>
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
