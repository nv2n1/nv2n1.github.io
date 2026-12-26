---

title: "perl5263delta(1)"
name: "perl5263delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5263delta/"
description: "perl5263delta – what is new for perl v5.26.3"
---

<p>perl5263delta – what is new for perl v5.26.3</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.26.2 release and the 5.26.3 release.</p>
<p>If you are upgrading from an earlier release such as 5.26.1, first read perl5262delta, which describes differences between 5.26.1 and 5.26.2.</p> <h2>Security</h2> <h3>[CVE-2018-12015] Directory traversal in module Archive::Tar</h3>
<p>By default, Archive::Tar doesn't allow extracting files outside the current working directory. However, this secure extraction mode could be bypassed by putting a symlink and a regular file with the same name into the tar file.</p>
<p>[GH #16580] &lt;https://github.com/Perl/perl5/issues/16580&gt; [cpan #125523] &lt;https://rt.cpan.org/Ticket/Display.html?id=125523&gt;</p> <h3>[CVE-2018-18311] Integer overflow leading to buffer overflow and segmentation fault</h3>
<p>Integer arithmetic in Perl_my_setenv() could wrap when the combined length of the environment variable name and value exceeded around 0x7fffffff. This could lead to writing beyond the end of an allocated buffer with attacker supplied data.</p>
<p>[GH #16560] &lt;https://github.com/Perl/perl5/issues/16560&gt;</p> <h3>[CVE-2018-18312] Heap-buffer-overflow write in S_regatom (regcomp.c)</h3>
<p>A crafted regular expression could cause heap-buffer-overflow write during compilation, potentially allowing arbitrary code execution.</p>
<p>[GH #16649] &lt;https://github.com/Perl/perl5/issues/16649&gt;</p> <h3>[CVE-2018-18313] Heap-buffer-overflow read in S_grok_bslash_N (regcomp.c)</h3>
<p>A crafted regular expression could cause heap-buffer-overflow read during compilation, potentially leading to sensitive information being leaked.</p>
<p>[GH #16554] &lt;https://github.com/Perl/perl5/issues/16554&gt;</p> <h3>[CVE-2018-18314] Heap-buffer-overflow write in S_regatom (regcomp.c)</h3>
<p>A crafted regular expression could cause heap-buffer-overflow write during compilation, potentially allowing arbitrary code execution.</p>
<p>[GH #16041] &lt;https://github.com/Perl/perl5/issues/16041&gt;</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with 5.26.2. If any exist, they are bugs, and we request that you submit a report. See &quot;Reporting Bugs&quot; below.</p> <h2>Modules and Pragmata</h2> <h3>Updated Modules and Pragmata</h3>
<ul> <li>Archive::Tar has been upgraded from version 2.24 to 2.24_01.</li> <li>Module::CoreList has been upgraded from version 5.20180414_26 to 5.20181129_26.</li>
</ul> <h2>Diagnostics</h2>
<p>The following additions or changes have been made to diagnostic output, including warnings and fatal error messages. For the complete list of diagnostic messages, see perldiag.</p> <h3>New Diagnostics</h3>
<p><i>New Errors</i></p>
<ul> <li>Unexpected ']' with no following ')' in (?[... in regex; marked by &lt;-- HERE in m/%s/ <p>(F) While parsing an extended character class a ']' character was encountered at a point in the definition where the only legal use of ']' is to close the character class definition as part of a '])', you may have forgotten the close paren, or otherwise confused the parser.</p> </li> <li>Expecting close paren for nested extended charclass in regex; marked by &lt;-- HERE in m/%s/ <p>(F) While parsing a nested extended character class like:</p>  <pre>    (?[ ... (?flags:(?[ ... ])) ... ])
                             ^
    </pre> <p>we expected to see a close paren ')' (marked by ^) but did not.</p> </li> <li>Expecting close paren for wrapper for nested extended charclass in regex; marked by &lt;-- HERE in m/%s/ <p>(F) While parsing a nested extended character class like:</p>  <pre>    (?[ ... (?flags:(?[ ... ])) ... ])
                              ^
    </pre> <p>we expected to see a close paren ')' (marked by ^) but did not.</p> </li>
</ul> <h3>Changes to Existing Diagnostics</h3>
<dl> 
<dt>•</dt> 
<dd>Syntax error in (?[...]) in regex; marked by &lt;-- HERE in m/%s/ <p>This fatal error message has been slightly expanded (from &quot;Syntax error in (?[...]) in regex m/%s/&quot;) for greater clarity.</p> </dd>
</dl> <h2>Acknowledgements</h2>
<p>Perl 5.26.3 represents approximately 8 months of development since Perl 5.26.2 and contains approximately 4,500 lines of changes across 51 files from 15 authors.</p>
<p>Excluding auto-generated files, documentation and release tools, there were approximately 770 lines of changes to 10 .pm, .t, .c and .h files.</p>
<p>Perl continues to flourish into its third decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.26.3:</p>
<p>Aaron Crane, Abigail, Chris 'BinGOs' Williams, Dagfinn Ilmari Mannsåker, David Mitchell, H.Merijn Brand, James E Keenan, John SJ Anderson, Karen Etheridge, Karl Williamson, Sawyer X, Steve Hay, Todd Rinaldo, Tony Cook, Yves Orton.</p>
<p>The list above is almost certainly incomplete as it is automatically generated from version control history. In particular, it does not include the names of the (very much appreciated) contributors who reported issues to the Perl bug tracker.</p>
<p>Many of the changes included in this version originated in the CPAN modules included in Perl's core. We're grateful to the entire CPAN community for helping Perl to flourish.</p>
<p>For a more complete list of all of Perl's historical contributors, please see the <i>AUTHORS</i> file in the Perl source distribution.</p> <h2>Reporting Bugs</h2>
<p>If you find what you think is a bug, you might check the perl bug database at &lt;https://rt.perl.org/&gt; . There may also be information at &lt;http://www.perl.org/&gt; , the Perl Home Page.</p>
<p>If you believe you have an unreported bug, please run the perlbug program included with your release. Be sure to trim your bug down to a tiny but sufficient test case. Your bug report, along with the output of &quot;perl -V&quot;, will be sent off to perlbug@perl.org to be analysed by the Perl porting team.</p>
<p>If the bug you are reporting has security implications which make it inappropriate to send to a publicly archived mailing list, then see &quot;SECURITY VULNERABILITY CONTACT INFORMATION&quot; in perlsec for details of how to report the issue.</p> <h2>Give Thanks</h2>
<p>If you wish to thank the Perl 5 Porters for the work we had done in Perl 5, you can do so by running the &quot;perlthanks&quot; program:</p>

<pre>    perlthanks
</pre>
<p>This will send an email to the Perl 5 Porters list with your show of thanks.</p> <h2>SEE ALSO</h2>
<p>The <i>Changes</i> file for an explanation of how to view exhaustive details on what changed.</p>
<p>The <i>INSTALL</i> file for how to build Perl.</p>
<p>The <i>README</i> file for general stuff.</p>
<p>The <i>Artistic</i> and <i>Copying</i> files for copyright information.</p>
