---
title: "perl5301delta(1)"
name: "perl5301delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5301delta/"
description: "perl5301delta – what is new for perl v5.30.1"
---

<p>perl5301delta – what is new for perl v5.30.1</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.30.0 release and the 5.30.1 release.</p>
<p>If you are upgrading from an earlier release such as 5.28.0, first read perl5300delta, which describes differences between 5.28.0 and 5.30.0.</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with 5.30.1. If any exist, they are bugs, and we request that you submit a report. See &quot;Reporting Bugs&quot; below.</p> <h2>Modules and Pragmata</h2> <h3>Updated Modules and Pragmata</h3>
<dl> 
<dt>•</dt> 
<dd>Module::CoreList has been upgraded from version 5.20190522 to 5.20191110.</dd>
</dl> <h2>Documentation</h2> <h3>Changes to Existing Documentation</h3>
<p>We have attempted to update the documentation to reflect the changes listed in this document. If you find any we have missed, send email to perlbug@perl.org &lt;mailto:perlbug@perl.org&gt;.</p>
<p>Additionally, documentation has been updated to reference GitHub as the new canonical repository and to describe the new GitHub pull request workflow.</p> <h2>Configuration and Compilation</h2>
<dl> 
<dt>•</dt> 
<dd>The &quot;ECHO&quot; macro is now defined. This is used in a &quot;dtrace&quot; rule that was originally changed for FreeBSD, and the FreeBSD make apparently predefines it. The Solaris make does not predefine &quot;ECHO&quot; which broke this rule on Solaris. [perl #17057] &lt;https://github.com/perl/perl5/issues/17057&gt;</dd>
</dl> <h2>Testing</h2>
<p>Tests were added and changed to reflect the other additions and changes in this release.</p> <h2>Platform Support</h2> <h3>Platform-Specific Notes</h3>
<dl> 
<dt>Win32</dt> 
<dd>The locale tests could crash on Win32 due to a Windows bug, and separately due to the CRT throwing an exception if the locale name wasn't validly encoded in the current code page. <p>For the second we now decode the locale name ourselves, and always decode it as UTF-8.</p> <p>[perl #16922] &lt;https://github.com/perl/perl5/issues/16922&gt;</p> </dd>
</dl> <h2>Selected Bug Fixes</h2>
<ul> <li>Setting $) now properly sets supplementary group ids, if you have the necessary privileges. [perl #17031] &lt;https://github.com/perl/perl5/issues/17031&gt;</li> <li>&quot;readline @foo&quot; now evaluates @foo in scalar context. Previously, it would be evaluated in list context, and since <b>readline()</b> pops only one argument from the stack, the stack could underflow, or be left with unexpected values on it. [perl #16929] &lt;https://github.com/perl/perl5/issues/16929&gt;</li> <li><b>sv_gets()</b> now recovers better if the target SV is modified by a signal handler. [perl #16960] &lt;https://github.com/perl/perl5/issues/16960&gt;</li> <li>Matching a non-&quot;SVf_UTF8&quot; string against a regular expression containing Unicode literals could leak an SV on each match attempt. [perl #17140] &lt;https://github.com/perl/perl5/issues/17140&gt;</li> <li>&quot;sprintf(&quot;%.*a&quot;, -10000, $x)&quot; would cause a buffer overflow due to mishandling of the negative precision value. [perl #16942] &lt;https://github.com/perl/perl5/issues/16942&gt;</li> <li>scalar() on a reference could cause an erroneous assertion failure during compilation. [perl #16969] &lt;https://github.com/perl/perl5/issues/16969&gt;</li>
</ul> <h2>Acknowledgements</h2>
<p>Perl 5.30.1 represents approximately 6 months of development since Perl 5.30.0 and contains approximately 4,700 lines of changes across 67 files from 14 authors.</p>
<p>Excluding auto-generated files, documentation and release tools, there were approximately 910 lines of changes to 20 .pm, .t, .c and .h files.</p>
<p>Perl continues to flourish into its fourth decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.30.1:</p>
<p>Chris 'BinGOs' Williams, Dan Book, David Mitchell, Hugo van der Sanden, James E Keenan, Karen Etheridge, Karl Williamson, Manuel Mausz, Max Maischein, Nicolas R., Sawyer X, Steve Hay, Tom Hukins, Tony Cook.</p>
<p>The list above is almost certainly incomplete as it is automatically generated from version control history. In particular, it does not include the names of the (very much appreciated) contributors who reported issues to the Perl bug tracker.</p>
<p>Many of the changes included in this version originated in the CPAN modules included in Perl's core. We're grateful to the entire CPAN community for helping Perl to flourish.</p>
<p>For a more complete list of all of Perl's historical contributors, please see the <i>AUTHORS</i> file in the Perl source distribution.</p> <h2>Reporting Bugs</h2>
<p>If you find what you think is a bug, you might check the perl bug database at &lt;https://rt.perl.org/&gt;. There may also be information at &lt;http://www.perl.org/&gt;, the Perl Home Page.</p>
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
