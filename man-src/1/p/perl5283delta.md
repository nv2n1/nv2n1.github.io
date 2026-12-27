---
title: "perl5283delta(1)"
name: "perl5283delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5283delta/"
description: "perl5283delta – what is new for perl v5.28.3"
---

<p>perl5283delta – what is new for perl v5.28.3</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.28.2 release and the 5.28.3 release.</p>
<p>If you are upgrading from an earlier release such as 5.28.1, first read perl5282delta, which describes differences between 5.28.1 and 5.28.2.</p> <h2>Security</h2> <h3>[CVE-2020-10543] Buffer overflow caused by a crafted regular expression</h3>
<p>A signed &quot;size_t&quot; integer overflow in the storage space calculations for nested regular expression quantifiers could cause a heap buffer overflow in Perl's regular expression compiler that overwrites memory allocated after the regular expression storage space with attacker supplied data.</p>
<p>The target system needs a sufficient amount of memory to allocate partial expansions of the nested quantifiers prior to the overflow occurring. This requirement is unlikely to be met on 64-bit systems.</p>
<p>Discovered by: ManhND of The Tarantula Team, VinCSS (a member of Vingroup).</p> <h3>[CVE-2020-10878] Integer overflow via malformed bytecode produced by a crafted regular expression</h3>
<p>Integer overflows in the calculation of offsets between instructions for the regular expression engine could cause corruption of the intermediate language state of a compiled regular expression. An attacker could abuse this behaviour to insert instructions into the compiled form of a Perl regular expression.</p>
<p>Discovered by: Hugo van der Sanden and Slaven Rezic.</p> <h3>[CVE-2020-12723] Buffer overflow caused by a crafted regular expression</h3>
<p>Recursive calls to S_study_chunk() by Perl's regular expression compiler to optimize the intermediate language representation of a regular expression could cause corruption of the intermediate language state of a compiled regular expression.</p>
<p>Discovered by: Sergey Aleynikov.</p> <h3>Additional Note</h3>
<p>An application written in Perl would only be vulnerable to any of the above flaws if it evaluates regular expressions supplied by the attacker. Evaluating regular expressions in this fashion is known to be dangerous since the regular expression engine does not protect against denial of service attacks in this usage scenario.</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with Perl 5.28.2. If any exist, they are bugs, and we request that you submit a report. See &quot;Reporting Bugs&quot; below.</p> <h2>Modules and Pragmata</h2> <h3>Updated Modules and Pragmata</h3>
<dl> 
<dt>•</dt> 
<dd>Module::CoreList has been upgraded from version 5.20190419 to 5.20200601_28.</dd>
</dl> <h2>Testing</h2>
<p>Tests were added and changed to reflect the other additions and changes in this release.</p> <h2>Acknowledgements</h2>
<p>Perl 5.28.3 represents approximately 13 months of development since Perl 5.28.2 and contains approximately 3,100 lines of changes across 48 files from 16 authors.</p>
<p>Excluding auto-generated files, documentation and release tools, there were approximately 1,700 lines of changes to 9 .pm, .t, .c and .h files.</p>
<p>Perl continues to flourish into its fourth decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.28.3:</p>
<p>Chris 'BinGOs' Williams, Dan Book, Hugo van der Sanden, James E Keenan, John Lightsey, Karen Etheridge, Karl Williamson, Matthew Horsfall, Max Maischein, Nicolas R., Renee Baecker, Sawyer X, Steve Hay, Tom Hukins, Tony Cook, Zak B. Elep.</p>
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
