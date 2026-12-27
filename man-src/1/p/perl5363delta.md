---
title: "perl5363delta(1)"
name: "perl5363delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5363delta/"
description: "perl5363delta – what is new for perl v5.36.3"
---

<p>perl5363delta – what is new for perl v5.36.3</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.36.1 release and the 5.36.3 release. <b>Please note:</b> This document ignores Perl 5.36.2, a broken release which existed for a couple of days only.</p>
<p>If you are upgrading from an earlier release such as 5.36.0, first read perl5361delta, which describes differences between 5.36.0 and 5.36.1.</p> <h2>Security</h2>
<p>This release fixes the following security issues.</p> <h3>CVE-2023-47038 - Write past buffer end via illegal user-defined Unicode property</h3>
<p>This vulnerability was reported directly to the Perl security team by Nathan Mills &quot;the.true.nathan.mills@gmail.com&quot;.</p>
<p>A crafted regular expression when compiled by perl 5.30.0 through 5.38.0 can cause a one-byte attacker controlled buffer overflow in a heap allocated buffer.</p> <h3>CVE-2023-47039 - Perl for Windows binary hijacking vulnerability</h3>
<p>This vulnerability was reported to the Intel Product Security Incident Response Team (PSIRT) by GitHub user ycdxsb &lt;https://github.com/ycdxsb/WindowsPrivilegeEscalation&gt;. PSIRT then reported it to the Perl security team.</p>
<p>Perl for Windows relies on the system path environment variable to find the shell (&quot;cmd.exe&quot;). When running an executable which uses Windows Perl interpreter, Perl attempts to find and execute &quot;cmd.exe&quot; within the operating system. However, due to path search order issues, Perl initially looks for cmd.exe in the current working directory.</p>
<p>An attacker with limited privileges can exploit this behavior by placing &quot;cmd.exe&quot; in locations with weak permissions, such as &quot;C:\ProgramData&quot;. By doing so, when an administrator attempts to use this executable from these compromised locations, arbitrary code can be executed.</p> <h2>Acknowledgements</h2>
<p>Perl 5.36.3 represents approximately 1 month of development since Perl 5.36.1 and contains approximately 2,300 lines of changes across 38 files from 4 authors.</p>
<p>Excluding auto-generated files, documentation and release tools, there were approximately 1,400 lines of changes to 8 .pm, .t, .c and .h files.</p>
<p>Perl continues to flourish into its fourth decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.36.3:</p>
<p>Karl Williamson, Paul Evans, Steve Hay, Tony Cook.</p>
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
