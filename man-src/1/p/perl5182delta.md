---

title: "perl5182delta(1)"
name: "perl5182delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5182delta/"
description: "perl5182delta – what is new for perl v5.18.2"
---

<p>perl5182delta – what is new for perl v5.18.2</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.18.1 release and the 5.18.2 release.</p>
<p>If you are upgrading from an earlier release such as 5.18.0, first read perl5181delta, which describes differences between 5.18.0 and 5.18.1.</p> <h2>Modules and Pragmata</h2> <h3>Updated Modules and Pragmata</h3>
<ul> <li>B has been upgraded from version 1.42_01 to 1.42_02. <p>The fix for [perl #118525] introduced a regression in the behaviour of &quot;B::CV::GV&quot;, changing the return value from a &quot;B::SPECIAL&quot; object on a &quot;NULL&quot; &quot;CvGV&quot; to &quot;undef&quot;. &quot;B::CV::GV&quot; again returns a &quot;B::SPECIAL&quot; object in this case. [perl #119413]</p> </li> <li>B::Concise has been upgraded from version 0.95 to 0.95_01. <p>This fixes a bug in dumping unexpected SPECIALs.</p> </li> <li>English has been upgraded from version 1.06 to 1.06_01. This fixes an error about the performance of &quot;$`&quot;, $&amp;, and &quot;$'&quot;.</li> <li>File::Glob has been upgraded from version 1.20 to 1.20_01.</li>
</ul> <h2>Documentation</h2> <h3>Changes to Existing Documentation</h3>
<ul> <li>perlrepository has been restored with a pointer to more useful pages.</li> <li>perlhack has been updated with the latest changes from blead.</li>
</ul> <h2>Selected Bug Fixes</h2>
<ul> <li>Perl 5.18.1 introduced a regression along with a bugfix for lexical subs. Some B::SPECIAL results from B::CV::GV became undefs instead. This broke Devel::Cover among other libraries. This has been fixed. [perl #119351]</li> <li>Perl 5.18.0 introduced a regression whereby &quot;[:^ascii:]&quot;, if used in the same character class as other qualifiers, would fail to match characters in the Latin-1 block. This has been fixed. [perl #120799]</li> <li>Perl 5.18.0 introduced a regression when using -&gt;SUPER::method with AUTOLOAD by looking up AUTOLOAD from the current package, rather than the current package’s superclass. This has been fixed. [perl #120694]</li> <li>Perl 5.18.0 introduced a regression whereby &quot;-bareword&quot; was no longer permitted under the &quot;strict&quot; and &quot;integer&quot; pragmata when used together. This has been fixed. [perl #120288]</li> <li>Previously PerlIOBase_dup didn't check if pushing the new layer succeeded before (optionally) setting the utf8 flag. This could cause segfaults-by-nullpointer. This has been fixed.</li> <li>A buffer overflow with very long identifiers has been fixed.</li> <li>A regression from 5.16 in the handling of padranges led to assertion failures if a keyword plugin declined to handle the second ‘my’, but only after creating a padop. <p>This affected, at least, Devel::CallParser under threaded builds.</p> <p>This has been fixed.</p> </li> <li>The construct &quot;$r=qr/.../; /$r/p&quot; is now handled properly, an issue which had been worsened by changes 5.18.0. [perl #118213]</li>
</ul> <h2>Acknowledgements</h2>
<p>Perl 5.18.2 represents approximately 3 months of development since Perl 5.18.1 and contains approximately 980 lines of changes across 39 files from 4 authors.</p>
<p>Perl continues to flourish into its third decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.18.2:</p>
<p>Craig A. Berry, David Mitchell, Ricardo Signes, Tony Cook.</p>
<p>The list above is almost certainly incomplete as it is automatically generated from version control history. In particular, it does not include the names of the (very much appreciated) contributors who reported issues to the Perl bug tracker.</p>
<p>Many of the changes included in this version originated in the CPAN modules included in Perl's core. We're grateful to the entire CPAN community for helping Perl to flourish.</p>
<p>For a more complete list of all of Perl's historical contributors, please see the <i>AUTHORS</i> file in the Perl source distribution.</p> <h2>Reporting Bugs</h2>
<p>If you find what you think is a bug, you might check the articles recently posted to the comp.lang.perl.misc newsgroup and the perl bug database at http://rt.perl.org/perlbug/ . There may also be information at http://www.perl.org/ , the Perl Home Page.</p>
<p>If you believe you have an unreported bug, please run the perlbug program included with your release. Be sure to trim your bug down to a tiny but sufficient test case. Your bug report, along with the output of &quot;perl -V&quot;, will be sent off to perlbug@perl.org to be analysed by the Perl porting team.</p>
<p>If the bug you are reporting has security implications, which make it inappropriate to send to a publicly archived mailing list, then please send it to perl5-security-report@perl.org. This points to a closed subscription unarchived mailing list, which includes all the core committers, who will be able to help assess the impact of issues, figure out a resolution, and help co-ordinate the release of patches to mitigate or fix the problem across all platforms on which Perl is supported. Please only use this address for security issues in the Perl core, not for modules independently distributed on CPAN.</p> <h2>SEE ALSO</h2>
<p>The <i>Changes</i> file for an explanation of how to view exhaustive details on what changed.</p>
<p>The <i>INSTALL</i> file for how to build Perl.</p>
<p>The <i>README</i> file for general stuff.</p>
<p>The <i>Artistic</i> and <i>Copying</i> files for copyright information.</p>
