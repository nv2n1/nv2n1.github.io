---

title: "perl5201delta(1)"
name: "perl5201delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5201delta/"
description: "perl5201delta – what is new for perl v5.20.1"
---

<p>perl5201delta – what is new for perl v5.20.1</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.20.0 release and the 5.20.1 release.</p>
<p>If you are upgrading from an earlier release such as 5.18.0, first read perl5200delta, which describes differences between 5.18.0 and 5.20.0.</p> <h2>Incompatible Changes</h2>
<p>There are no changes intentionally incompatible with 5.20.0. If any exist, they are bugs, and we request that you submit a report. See &quot;Reporting Bugs&quot; below.</p> <h2>Performance Enhancements</h2>
<ul> <li>An optimization to avoid problems with COW and deliberately overallocated PVs has been disabled because it interfered with another, more important, optimization, causing a slowdown on some platforms. [GH #13878] &lt;https://github.com/Perl/perl5/issues/13878&gt;</li> <li>Returning a string from a lexical variable could be slow in some cases. This has now been fixed. [GH #13880] &lt;https://github.com/Perl/perl5/issues/13880&gt;</li>
</ul> <h2>Modules and Pragmata</h2> <h3>Updated Modules and Pragmata</h3>
<ul> <li>Config::Perl::V has been upgraded from version 0.20 to 0.22. <p>The list of Perl versions covered has been updated and some flaws in the parsing have been fixed.</p> </li> <li>Exporter has been upgraded from version 5.70 to 5.71. <p>Illegal POD syntax in the documentation has been corrected.</p> </li> <li>ExtUtils::CBuilder has been upgraded from version 0.280216 to 0.280217. <p>Android builds now link to both <b>-lperl</b> and $Config::Config{perllibs}.</p> </li> <li>File::Copy has been upgraded from version 2.29 to 2.30. <p>The documentation now notes that &quot;copy&quot; will not overwrite read-only files.</p> </li> <li>Module::CoreList has been upgraded from version 3.11 to 5.020001. <p>The list of Perl versions covered has been updated.</p> </li> <li>The PathTools module collection has been upgraded from version 3.47 to 3.48. <p>Fallbacks are now in place when cross-compiling for Android and $Config::Config{sh} is not yet defined. [GH #13872] &lt;https://github.com/Perl/perl5/issues/13872&gt;</p> </li> <li>PerlIO::via has been upgraded from version 0.14 to 0.15. <p>A minor portability improvement has been made to the XS implementation.</p> </li> <li>Unicode::UCD has been upgraded from version 0.57 to 0.58. <p>The documentation includes many clarifications and fixes.</p> </li> <li>utf8 has been upgraded from version 1.13 to 1.13_01. <p>The documentation has some minor formatting improvements.</p> </li> <li>version has been upgraded from version 0.9908 to 0.9909. <p>External libraries and Perl may have different ideas of what the locale is. This is problematic when parsing version strings if the locale's numeric separator has been changed. Version parsing has been patched to ensure it handles the locales correctly. [GH #13863] &lt;https://github.com/Perl/perl5/issues/13863&gt;</p> </li>
</ul> <h2>Documentation</h2> <h3>Changes to Existing Documentation</h3>
<p><i>perlapi</i></p>
<ul> <li>&quot;av_len&quot; - Emphasize that this returns the highest index in the array, not the size of the array. [GH #13377] &lt;https://github.com/Perl/perl5/issues/13377&gt;</li> <li>Note that &quot;SvSetSV&quot; doesn't do set magic.</li> <li>&quot;sv_usepvn_flags&quot; - Fix documentation to mention the use of &quot;NewX&quot; instead of &quot;malloc&quot;. [GH #13835] &lt;https://github.com/Perl/perl5/issues/13835&gt;</li> <li>Clarify where &quot;NUL&quot; may be embedded or is required to terminate a string.</li>
</ul>
<p><i>perlfunc</i></p>
<ul> <li>Clarify the meaning of &quot;-B&quot; and &quot;-T&quot;.</li> <li>&quot;-l&quot; now notes that it will return false if symlinks aren't supported by the file system. [GH #13695] &lt;https://github.com/Perl/perl5/issues/13695&gt;</li> <li>Note that &quot;each&quot;, &quot;keys&quot; and &quot;values&quot; may produce different orderings for tied hashes compared to other perl hashes. [GH #13650] &lt;https://github.com/Perl/perl5/issues/13650&gt;</li> <li>Note that &quot;exec LIST&quot; and &quot;system LIST&quot; may fall back to the shell on Win32. Only &quot;exec PROGRAM LIST&quot; and &quot;system PROGRAM LIST&quot; indirect object syntax will reliably avoid using the shell. This has also been noted in perlport. [GH #13907] &lt;https://github.com/Perl/perl5/issues/13907&gt;</li> <li>Clarify the meaning of &quot;our&quot;. [GH #13938] &lt;https://github.com/Perl/perl5/issues/13938&gt;</li>
</ul>
<p><i>perlguts</i></p>
<dl> 
<dt>•</dt> 
<dd>Explain various ways of modifying an existing SV's buffer. [GH #12813] &lt;https://github.com/Perl/perl5/issues/12813&gt;</dd>
</dl>
<p><i>perlpolicy</i></p>
<dl> 
<dt>•</dt> 
<dd>We now have a code of conduct for the <i>p5p</i> mailing list, as documented in &quot;STANDARDS OF CONDUCT&quot; in perlpolicy.</dd>
</dl>
<p><i>perlre</i></p>
<dl> 
<dt>•</dt> 
<dd>The &quot;/x&quot; modifier has been clarified to note that comments cannot be continued onto the next line by escaping them.</dd>
</dl>
<p><i>perlsyn</i></p>
<dl> 
<dt>•</dt> 
<dd>Mention the use of empty conditionals in &quot;for&quot;/&quot;while&quot; loops for infinite loops.</dd>
</dl>
<p><i>perlxs</i></p>
<dl> 
<dt>•</dt> 
<dd>Added a discussion of locale issues in XS code.</dd>
</dl> <h2>Diagnostics</h2>
<p>The following additions or changes have been made to diagnostic output, including warnings and fatal error messages. For the complete list of diagnostic messages, see perldiag.</p> <h3>Changes to Existing Diagnostics</h3>
<dl> 
<dt>•</dt> 
<dd>Variable length lookbehind not implemented in regex m/%s/ <p>Information about Unicode behaviour has been added.</p> </dd>
</dl> <h2>Configuration and Compilation</h2>
<dl> 
<dt>•</dt> 
<dd>Building Perl no longer writes to the source tree when configured with <i>Configure</i>'s <b>-Dmksymlinks</b> option. [GH #13712] &lt;https://github.com/Perl/perl5/issues/13712&gt;</dd>
</dl> <h2>Platform Support</h2> <h3>Platform-Specific Notes</h3>
<dl> 
<dt>Android</dt> 
<dd>Build support has been improved for cross-compiling in general and for Android in particular.</dd> 
<dt>OpenBSD</dt> 
<dd>Corrected architectures and version numbers used in configuration hints when building Perl.</dd> 
<dt>Solaris</dt> 
<dd><b>c99</b> options have been cleaned up, hints look for <b>solstudio</b> as well as <b>SUNWspro</b>, and support for native &quot;setenv&quot; has been added.</dd> 
<dt>VMS</dt> 
<dd>An old bug in feature checking, mainly affecting pre-7.3 systems, has been fixed.</dd> 
<dt>Windows</dt> 
<dd>%I64d is now being used instead of %lld for MinGW.</dd>
</dl> <h2>Internal Changes</h2>
<dl> 
<dt>•</dt> 
<dd>Added &quot;sync_locale&quot; in perlapi. Changing the program's locale should be avoided by XS code. Nevertheless, certain non-Perl libraries called from XS, such as &quot;Gtk&quot; do so. When this happens, Perl needs to be told that the locale has changed. Use this function to do so, before returning to Perl.</dd>
</dl> <h2>Selected Bug Fixes</h2>
<ul> <li>A bug has been fixed where zero-length assertions and code blocks inside of a regex could cause &quot;pos&quot; to see an incorrect value. [GH #14016] &lt;https://github.com/Perl/perl5/issues/14016&gt;</li> <li>Using &quot;s///e&quot; on tainted utf8 strings could issue bogus &quot;Malformed UTF-8 character (unexpected end of string)&quot; warnings. This has now been fixed. [GH #13948] &lt;https://github.com/Perl/perl5/issues/13948&gt;</li> <li>&quot;system&quot; and friends should now work properly on more Android builds. <p>Due to an oversight, the value specified through <b>-Dtargetsh</b> to <i>Configure</i> would end up being ignored by some of the build process. This caused perls cross-compiled for Android to end up with defective versions of &quot;system&quot;, &quot;exec&quot; and backticks: the commands would end up looking for <i>/bin/sh</i> instead of <i>/system/bin/sh</i>, and so would fail for the vast majority of devices, leaving $! as &quot;ENOENT&quot;.</p> </li> <li>Many issues have been detected by Coverity &lt;http://www.coverity.com/&gt; and fixed.</li>
</ul> <h2>Acknowledgements</h2>
<p>Perl 5.20.1 represents approximately 4 months of development since Perl 5.20.0 and contains approximately 12,000 lines of changes across 170 files from 36 authors.</p>
<p>Excluding auto-generated files, documentation and release tools, there were approximately 2,600 lines of changes to 110 .pm, .t, .c and .h files.</p>
<p>Perl continues to flourish into its third decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.20.1:</p>
<p>Aaron Crane, Abigail, Alberto Simões, Alexandr Ciornii, Alexandre (Midnite) Jousset, Andrew Fresh, Andy Dougherty, Brian Fraser, Chris 'BinGOs' Williams, Craig A. Berry, Daniel Dragan, David Golden, David Mitchell, H.Merijn Brand, James E Keenan, Jan Dubois, Jarkko Hietaniemi, John Peacock, kafka, Karen Etheridge, Karl Williamson, Lukas Mai, Matthew Horsfall, Michael Bunk, Peter Martini, Rafael Garcia-Suarez, Reini Urban, Ricardo Signes, Shirakata Kentaro, Smylers, Steve Hay, Thomas Sibley, Todd Rinaldo, Tony Cook, Vladimir Marek, Yves Orton.</p>
<p>The list above is almost certainly incomplete as it is automatically generated from version control history. In particular, it does not include the names of the (very much appreciated) contributors who reported issues to the Perl bug tracker.</p>
<p>Many of the changes included in this version originated in the CPAN modules included in Perl's core. We're grateful to the entire CPAN community for helping Perl to flourish.</p>
<p>For a more complete list of all of Perl's historical contributors, please see the <i>AUTHORS</i> file in the Perl source distribution.</p> <h2>Reporting Bugs</h2>
<p>If you find what you think is a bug, you might check the articles recently posted to the comp.lang.perl.misc newsgroup and the perl bug database at https://rt.perl.org/ . There may also be information at http://www.perl.org/ , the Perl Home Page.</p>
<p>If you believe you have an unreported bug, please run the perlbug program included with your release. Be sure to trim your bug down to a tiny but sufficient test case. Your bug report, along with the output of &quot;perl -V&quot;, will be sent off to perlbug@perl.org to be analysed by the Perl porting team.</p>
<p>If the bug you are reporting has security implications, which make it inappropriate to send to a publicly archived mailing list, then please send it to perl5-security-report@perl.org. This points to a closed subscription unarchived mailing list, which includes all the core committers, who will be able to help assess the impact of issues, figure out a resolution, and help co-ordinate the release of patches to mitigate or fix the problem across all platforms on which Perl is supported. Please only use this address for security issues in the Perl core, not for modules independently distributed on CPAN.</p> <h2>SEE ALSO</h2>
<p>The <i>Changes</i> file for an explanation of how to view exhaustive details on what changed.</p>
<p>The <i>INSTALL</i> file for how to build Perl.</p>
<p>The <i>README</i> file for general stuff.</p>
<p>The <i>Artistic</i> and <i>Copying</i> files for copyright information.</p>
