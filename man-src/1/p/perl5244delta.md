---

title: "perl5244delta(1)"
name: "perl5244delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5244delta/"
description: "perl5244delta – what is new for perl v5.24.4"
---

<p>perl5244delta – what is new for perl v5.24.4</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.24.3 release and the 5.24.4 release.</p>
<p>If you are upgrading from an earlier release such as 5.24.2, first read perl5243delta, which describes differences between 5.24.2 and 5.24.3.</p> <h2>Security</h2> <h3>[CVE-2018-6797] heap-buffer-overflow (WRITE of size 1) in S_regatom (regcomp.c)</h3>
<p>A crafted regular expression could cause a heap buffer write overflow, with control over the bytes written. [GH #16185] &lt;https://github.com/Perl/perl5/issues/16185&gt;</p> <h3>[CVE-2018-6798] Heap-buffer-overflow in Perl__byte_dump_string (utf8.c)</h3>
<p>Matching a crafted locale dependent regular expression could cause a heap buffer read overflow and potentially information disclosure. [GH #16143] &lt;https://github.com/Perl/perl5/issues/16143&gt;</p> <h3>[CVE-2018-6913] heap-buffer-overflow in S_pack_rec</h3>
<p>pack() could cause a heap buffer write overflow with a large item count. [GH #16098] &lt;https://github.com/Perl/perl5/issues/16098&gt;</p> <h3>Assertion failure in Perl__core_swash_init (utf8.c)</h3>
<p>Control characters in a supposed Unicode property name could cause perl to crash. This has been fixed. [perl #132055] &lt;https://rt.perl.org/Public/Bug/Display.html?id=132055&gt; [perl #132553] &lt;https://rt.perl.org/Public/Bug/Display.html?id=132553&gt; [perl #132658] &lt;https://rt.perl.org/Public/Bug/Display.html?id=132658&gt;</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with 5.24.3. If any exist, they are bugs, and we request that you submit a report. See &quot;Reporting Bugs&quot; below.</p> <h2>Modules and Pragmata</h2> <h3>Updated Modules and Pragmata</h3>
<dl> 
<dt>•</dt> 
<dd>Module::CoreList has been upgraded from version 5.20170922_24 to 5.20180414_24.</dd>
</dl> <h2>Selected Bug Fixes</h2>
<dl> 
<dt>•</dt> 
<dd>The readpipe() built-in function now checks at compile time that it has only one parameter expression, and puts it in scalar context, thus ensuring that it doesn't corrupt the stack at runtime. [GH #2793] &lt;https://github.com/Perl/perl5/issues/2793&gt;</dd>
</dl> <h2>Acknowledgements</h2>
<p>Perl 5.24.4 represents approximately 7 months of development since Perl 5.24.3 and contains approximately 2,400 lines of changes across 49 files from 12 authors.</p>
<p>Excluding auto-generated files, documentation and release tools, there were approximately 1,300 lines of changes to 12 .pm, .t, .c and .h files.</p>
<p>Perl continues to flourish into its third decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.24.4:</p>
<p>Abigail, Chris 'BinGOs' Williams, John SJ Anderson, Karen Etheridge, Karl Williamson, Renee Baecker, Sawyer X, Steve Hay, Todd Rinaldo, Tony Cook, Yves Orton, Zefram.</p>
<p>The list above is almost certainly incomplete as it is automatically generated from version control history. In particular, it does not include the names of the (very much appreciated) contributors who reported issues to the Perl bug tracker.</p>
<p>Many of the changes included in this version originated in the CPAN modules included in Perl's core. We're grateful to the entire CPAN community for helping Perl to flourish.</p>
<p>For a more complete list of all of Perl's historical contributors, please see the <i>AUTHORS</i> file in the Perl source distribution.</p> <h2>Reporting Bugs</h2>
<p>If you find what you think is a bug, you might check the articles recently posted to the comp.lang.perl.misc newsgroup and the perl bug database at &lt;https://rt.perl.org/&gt; . There may also be information at &lt;http://www.perl.org/&gt; , the Perl Home Page.</p>
<p>If you believe you have an unreported bug, please run the perlbug program included with your release. Be sure to trim your bug down to a tiny but sufficient test case. Your bug report, along with the output of &quot;perl -V&quot;, will be sent off to perlbug@perl.org to be analysed by the Perl porting team.</p>
<p>If the bug you are reporting has security implications which make it inappropriate to send to a publicly archived mailing list, then see &quot;SECURITY VULNERABILITY CONTACT INFORMATION&quot; in perlsec for details of how to report the issue.</p> <h2>SEE ALSO</h2>
<p>The <i>Changes</i> file for an explanation of how to view exhaustive details on what changed.</p>
<p>The <i>INSTALL</i> file for how to build Perl.</p>
<p>The <i>README</i> file for general stuff.</p>
<p>The <i>Artistic</i> and <i>Copying</i> files for copyright information.</p>
