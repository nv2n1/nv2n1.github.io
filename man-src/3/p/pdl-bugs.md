---
title: "PDL::Bugs(3)"
name: "pdl-bugs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-bugs/"
description: "PDL::Bugs – How to diagnose and report PDL problems"
---

<p>PDL::Bugs – How to diagnose and report PDL problems</p> <h2>VERSION</h2>
<p>version 1.0000</p> <h2>DESCRIPTION</h2>
<p>This module explains how to get help with a PDL problem and how, when, and where to submit a bug report. In the future it may be extended to provide some sort of automated bug reporting capability.</p> <h2>IF YOU HAVE A PDL PROBLEM</h2>
<p>The primary resource for support for the Perl Data Language is via the PDL mailing lists. The pdl-general list is for general use and discussions and is the one to use for questions about problems with PDL or PDL use for computation. This <i>is almost always</i> the list to post to for PDL problems.</p>
<p>The pdl-devel list is <i>specifically</i> for PDL development and often contains discussions of a rather technical nature relating to PDL internals. This is <i>not</i> the list for general PDL discussion or questions: &lt;http://pdl.perl.org/?page=mailing-lists&gt;.</p>
<p><b>NOTE</b>: Both pdl-general and pdl-devel are read by the PDL developers so you don't save time or increase the probability of response by posting to pdl-devel or by cross-posting to pdl-devel. Please stick to pdl-general list posts unless you want to talk PDL implementation and development.</p>
<p><b>NOTE</b>: There is also a PDL IRC channel which can be useful for immediate questions if populated. However, it has the big disadvantage of not being easily searched or routinely read by all PDL developers and users. As a result, if you get an answer there, it may be incorrect or incomplete depending on who happens to be chatting at the time. It is definitely not readily searchable.</p> <h2>REPORTING BUGS</h2>
<p>Please submit bug reports via the GitHub issue tracker at &lt;https://github.com/PDLPorters/pdl/issues&gt;.</p>
<p>where you can review the previously submitted bug reports. Click on &quot;New issue&quot; to generate a bug report. If you do not already have a GitHub account, you will need to create one to submit the report.</p>
<p>Try to include any information you think might help someone isolate, reproduce, and fix your problem.</p>
<p>At a <i>minimum</i>, include the following information:</p>
<ul> <li>PDL version number (e.g. PDL-2.007)</li> <li>Perl version information. Output from &quot;perl -v&quot; or &quot;perl -V&quot; (even better!)</li> <li>Your operating System. You can run the &quot;uname -a&quot; command on many unix systems</li> <li>The full output of &quot;perldl -V&quot; <p>If you are reporting a bug with an already installed PDL. If the PDL has compiled and built but not been installed, you may run &quot;perl -Mblib perldl -V&quot; from the top level of the PDL build directory.</p> </li> <li>The bug description and how to reproduce it. <p>Short examples using the PDL shell, &quot;perldl&quot;, are excellent! Don't forget to include needed input data (as small as possible) so that the code can be run with a cut and paste.</p> </li>
</ul>
<p>Other things that are often helpful:</p>
<ul> <li>Details about your operating environment that might be related to the problem</li> <li>Exact cut and pasted error or warning messages</li> <li>The shortest, clearest code you can manage to write which reproduces the bug described.</li> <li>A patch against the latest released version of this distribution which fixes this bug.</li>
</ul>
<p>Alternatively, send an e-mail report with the above information (including the output of &quot;perldl -V&quot;) to the pdl-devel mailing list. See &lt;http://pdl.perl.org/?page=mailing-lists&gt; for info on how to subscribe to this list.</p> <h2>BEFORE YOU SEND A REPORT</h2>
<p>BEFORE you report a bug make sure you got the latest release version of PDL, always available from CPAN, check &lt;http://metacpan.org/pod/PDL&gt;.</p>
<p>Also, you can check the FAQ at &lt;http://pdl.perl.org/?docs=FAQ&amp;title=PDL::FAQ&gt;. and the mailing list archives for hints. You can find links to the searchable archives at &lt;http://pdl.perl.org/?page=mailing-lists&gt;.</p>
<p>and there is a Google enable search box on the top right of &lt;http://pdl.perl.org&gt; which usually gives the best results.</p> <h2>PATCHES</h2>
<p>Patches can be submitted in several ways, in order of decreasing preference:</p>
<dl> 
<dt>1.</dt> 
<dd>Fork the pdl repository on GitHub, make and test your changes, and submit a pull request;</dd> 
<dt>2.</dt> 
<dd>Edit (or suggesting an edit to) the files in-place on GitHub;</dd> 
<dt>3.</dt> 
<dd>Email a patch to the pdl-devel mailing list.</dd>
</dl>
<p>Patches should be made against the latest released PDL or, ideally, against the current git sources which you can browse and check out at &lt;https://github.com/PDLPorters/pdl&gt;.</p>
<p>Thanks, The PDL developers.</p>
