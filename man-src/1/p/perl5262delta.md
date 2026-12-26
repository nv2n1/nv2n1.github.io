---

title: "perl5262delta(1)"
name: "perl5262delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5262delta/"
description: "perl5262delta – what is new for perl v5.26.2"
---

<p>perl5262delta – what is new for perl v5.26.2</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.26.1 release and the 5.26.2 release.</p>
<p>If you are upgrading from an earlier release such as 5.26.0, first read perl5261delta, which describes differences between 5.26.0 and 5.26.1.</p> <h2>Security</h2> <h3>[CVE-2018-6797] heap-buffer-overflow (WRITE of size 1) in S_regatom (regcomp.c)</h3>
<p>A crafted regular expression could cause a heap buffer write overflow, with control over the bytes written. [GH #16185] &lt;https://github.com/Perl/perl5/issues/16185&gt;</p> <h3>[CVE-2018-6798] Heap-buffer-overflow in Perl__byte_dump_string (utf8.c)</h3>
<p>Matching a crafted locale dependent regular expression could cause a heap buffer read overflow and potentially information disclosure. [GH #16143] &lt;https://github.com/Perl/perl5/issues/16143&gt;</p> <h3>[CVE-2018-6913] heap-buffer-overflow in S_pack_rec</h3>
<p>pack() could cause a heap buffer write overflow with a large item count. [GH #16098] &lt;https://github.com/Perl/perl5/issues/16098&gt;</p> <h3>Assertion failure in Perl__core_swash_init (utf8.c)</h3>
<p>Control characters in a supposed Unicode property name could cause perl to crash. This has been fixed. [perl #132055] &lt;https://rt.perl.org/Public/Bug/Display.html?id=132055&gt; [perl #132553] &lt;https://rt.perl.org/Public/Bug/Display.html?id=132553&gt; [perl #132658] &lt;https://rt.perl.org/Public/Bug/Display.html?id=132658&gt;</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with 5.26.1. If any exist, they are bugs, and we request that you submit a report. See &quot;Reporting Bugs&quot; below.</p> <h2>Modules and Pragmata</h2> <h3>Updated Modules and Pragmata</h3>
<ul> <li>Module::CoreList has been upgraded from version 5.20170922_26 to 5.20180414_26.</li> <li>PerlIO::via has been upgraded from version 0.16 to 0.17.</li> <li>Term::ReadLine has been upgraded from version 1.16 to 1.17.</li> <li>Unicode::UCD has been upgraded from version 0.68 to 0.69.</li>
</ul> <h2>Documentation</h2> <h3>Changes to Existing Documentation</h3>
<p><i>perluniprops</i></p>
<dl> 
<dt>•</dt> 
<dd>This has been updated to note that &quot;\p{Word}&quot; now includes code points matching the &quot;\p{Join_Control}&quot; property. The change to the property was made in Perl 5.18, but not documented until now. There are currently only two code points that match this property: U+200C (ZERO WIDTH NON-JOINER) and U+200D (ZERO WIDTH JOINER).</dd>
</dl> <h2>Platform Support</h2> <h3>Platform-Specific Notes</h3>
<dl> 
<dt>Windows</dt> 
<dd>Visual C++ compiler version detection has been improved to work on non-English language systems. [GH #16235] &lt;https://github.com/Perl/perl5/issues/16235&gt; <p>We now set $Config{libpth} correctly for 64-bit builds using Visual C++ versions earlier than 14.1. [GH #16269] &lt;https://github.com/Perl/perl5/issues/16269&gt;</p> </dd>
</dl> <h2>Selected Bug Fixes</h2>
<ul> <li>The readpipe() built-in function now checks at compile time that it has only one parameter expression, and puts it in scalar context, thus ensuring that it doesn't corrupt the stack at runtime. [GH #2793] &lt;https://github.com/Perl/perl5/issues/2793&gt;</li> <li>Fixed a use after free bug in &quot;pp_list&quot; introduced in Perl 5.27.1. [GH #16124] &lt;https://github.com/Perl/perl5/issues/16124&gt;</li> <li>Parsing a &quot;sub&quot; definition could cause a use after free if the &quot;sub&quot; keyword was followed by whitespace including newlines (and comments). [GH #16097] &lt;https://github.com/Perl/perl5/issues/16097&gt;</li> <li>The tokenizer now correctly adjusts a parse pointer when skipping whitespace in an &quot; ${identifier} &quot; construct. [perl #131949] &lt;https://rt.perl.org/Public/Bug/Display.html?id=131949&gt;</li> <li>Accesses to &quot;${^LAST_FH}&quot; no longer assert after using any of a variety of I/O operations on a non-glob. [GH #15372] &lt;https://github.com/Perl/perl5/issues/15372&gt;</li> <li>&quot;sort&quot; now performs correct reference counting when aliasing $a and $b, thus avoiding premature destruction and leakage of scalars if they are re-aliased during execution of the sort comparator. [GH #11422] &lt;https://github.com/Perl/perl5/issues/11422&gt;</li> <li>Some convoluted kinds of regexp no longer cause an arithmetic overflow when compiled. [GH #16113] &lt;https://github.com/Perl/perl5/issues/16113&gt;</li> <li>Fixed a duplicate symbol failure with <b>-flto -mieee-fp</b> builds. <i>pp.c</i> defined &quot;_LIB_VERSION&quot; which <b>-lieee</b> already defines. [GH #16086] &lt;https://github.com/Perl/perl5/issues/16086&gt;</li> <li>A NULL pointer dereference in the S_regmatch() function has been fixed. [perl #132017] &lt;https://rt.perl.org/Public/Bug/Display.html?id=132017&gt;</li> <li>Failures while compiling code within other constructs, such as with string interpolation and the right part of &quot;s///e&quot; now cause compilation to abort earlier. <p>Previously compilation could continue in order to report other errors, but the failed sub-parse could leave partly parsed constructs on the parser shift-reduce stack, confusing the parser, leading to perl crashes. [GH #14739] &lt;https://github.com/Perl/perl5/issues/14739&gt;</p> </li>
</ul> <h2>Acknowledgements</h2>
<p>Perl 5.26.2 represents approximately 7 months of development since Perl 5.26.1 and contains approximately 3,300 lines of changes across 82 files from 17 authors.</p>
<p>Excluding auto-generated files, documentation and release tools, there were approximately 1,800 lines of changes to 36 .pm, .t, .c and .h files.</p>
<p>Perl continues to flourish into its third decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.26.2:</p>
<p>Aaron Crane, Abigail, Chris 'BinGOs' Williams, H.Merijn Brand, James E Keenan, Jarkko Hietaniemi, John SJ Anderson, Karen Etheridge, Karl Williamson, Lukas Mai, Renee Baecker, Sawyer X, Steve Hay, Todd Rinaldo, Tony Cook, Yves Orton, Zefram.</p>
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
