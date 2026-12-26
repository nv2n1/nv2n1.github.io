---

title: "perl5163delta(1)"
name: "perl5163delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5163delta/"
description: "perl5163delta – what is new for perl v5.16.3"
---

<p>perl5163delta – what is new for perl v5.16.3</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.16.2 release and the 5.16.3 release.</p>
<p>If you are upgrading from an earlier release such as 5.16.1, first read perl5162delta, which describes differences between 5.16.1 and 5.16.2.</p> <h2>Core Enhancements</h2>
<p>No changes since 5.16.0.</p> <h2>Security</h2>
<p>This release contains one major and a number of minor security fixes. These latter are included mainly to allow the test suite to pass cleanly with the clang compiler's address sanitizer facility.</p> <h3>CVE-2013-1667: memory exhaustion with arbitrary hash keys</h3>
<p>With a carefully crafted set of hash keys (for example arguments on a URL), it is possible to cause a hash to consume a large amount of memory and CPU, and thus possibly to achieve a Denial-of-Service.</p>
<p>This problem has been fixed.</p> <h3>wrap-around with IO on long strings</h3>
<p>Reading or writing strings greater than 2**31 bytes in size could segfault due to integer wraparound.</p>
<p>This problem has been fixed.</p> <h3>memory leak in Encode</h3>
<p>The UTF-8 encoding implementation in Encode.xs had a memory leak which has been fixed.</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with 5.16.0. If any exist, they are bugs and reports are welcome.</p> <h2>Deprecations</h2>
<p>There have been no deprecations since 5.16.0.</p> <h2>Modules and Pragmata</h2> <h3>Updated Modules and Pragmata</h3>
<ul> <li>Encode has been upgraded from version 2.44 to version 2.44_01.</li> <li>Module::CoreList has been upgraded from version 2.76 to version 2.76_02.</li> <li>XS::APItest has been upgraded from version 0.38 to version 0.39.</li>
</ul> <h2>Known Problems</h2>
<p>None.</p> <h2>Acknowledgements</h2>
<p>Perl 5.16.3 represents approximately 4 months of development since Perl 5.16.2 and contains approximately 870 lines of changes across 39 files from 7 authors.</p>
<p>Perl continues to flourish into its third decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.16.3:</p>
<p>Andy Dougherty, Chris 'BinGOs' Williams, Dave Rolsky, David Mitchell, Michael Schroeder, Ricardo Signes, Yves Orton.</p>
<p>The list above is almost certainly incomplete as it is automatically generated from version control history. In particular, it does not include the names of the (very much appreciated) contributors who reported issues to the Perl bug tracker.</p>
<p>For a more complete list of all of Perl's historical contributors, please see the <i>AUTHORS</i> file in the Perl source distribution.</p> <h2>Reporting Bugs</h2>
<p>If you find what you think is a bug, you might check the articles recently posted to the comp.lang.perl.misc newsgroup and the perl bug database at http://rt.perl.org/perlbug/ . There may also be information at http://www.perl.org/ , the Perl Home Page.</p>
<p>If you believe you have an unreported bug, please run the perlbug program included with your release. Be sure to trim your bug down to a tiny but sufficient test case. Your bug report, along with the output of &quot;perl -V&quot;, will be sent off to perlbug@perl.org to be analysed by the Perl porting team.</p>
<p>If the bug you are reporting has security implications, which make it inappropriate to send to a publicly archived mailing list, then please send it to perl5-security-report@perl.org. This points to a closed subscription unarchived mailing list, which includes all the core committers, who will be able to help assess the impact of issues, figure out a resolution, and help co-ordinate the release of patches to mitigate or fix the problem across all platforms on which Perl is supported. Please only use this address for security issues in the Perl core, not for modules independently distributed on CPAN.</p> <h2>SEE ALSO</h2>
<p>The <i>Changes</i> file for an explanation of how to view exhaustive details on what changed.</p>
<p>The <i>INSTALL</i> file for how to build Perl.</p>
<p>The <i>README</i> file for general stuff.</p>
<p>The <i>Artistic</i> and <i>Copying</i> files for copyright information.</p>
