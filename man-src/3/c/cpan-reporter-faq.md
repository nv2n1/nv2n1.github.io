---
title: "CPAN::Reporter::FAQ(3)"
name: "cpan-reporter-faq"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-reporter-faq/"
description: "CPAN::Reporter::FAQ – Answers and tips for using CPAN::Reporter"
---

<p>CPAN::Reporter::FAQ – Answers and tips for using CPAN::Reporter</p> <h2>VERSION</h2>
<p>version 1.2020</p> <h2>REPORT GRADES</h2> <h3>Why did I receive a report?</h3>
<p>Historically, CPAN Testers was designed to have each tester send a copy of reports to authors. This philosophy changed in September 2008 and CPAN Testers tools were updated to no longer copy authors, but some testers may still be using an older version.</p> <h3>Why was a report sent if a prerequisite is missing?</h3>
<p>As of CPAN::Reporter 0.46, FAIL and UNKNOWN reports with unsatisfied prerequisites are discarded. Earlier versions may have sent these reports out by mistake as either an NA or UNKNOWN report.</p>
<p>PASS reports are not discarded because it may be useful to know when tests passed despite a missing prerequisite. NA reports are sent because information about the lack of support for a platform is relevant regardless of prerequisites.</p> <h2>SENDING REPORTS</h2> <h3>Why did I get an error sending a test report?</h3>
<p>Historically, test reports were sent via ordinary email. The most common reason for errors sending a report back then was that many Internet Service Providers (ISP's) would block outbound SMTP (email) connections as part of their efforts to fight spam.</p>
<p>Since 2010, test reports are sent to the CPAN Testers Metabase over HTTPS. The most common reason for failures are systems which upgraded CPAN::Reporter but are still configured to use the deprecated and unsupported email system instead of Metabase for transport.</p>
<p>If you are unsure which transport mechanism you're using, look for the &quot;transport&quot; rule in the &quot;.cpanreporter/config.ini&quot; file, in the user's home directory. See CPAN::Reporter::Config for details on how to set the &quot;transport&quot; option for Metabase.</p>
<p>Other errors could be caused by the absence of the &quot;.cpanreporter/metabase_id.json&quot; file in the user's home directory. This file should be manually created prior to sending any reports, via the &quot;metabase-profile&quot; program. Simply run it and fill in the information accordingly, and it will create the &quot;metabase_id.json&quot; file for you. Move that file to your &quot;.cpanreporter&quot; directory and you're all set.</p>
<p>If you experience intermittent network issues, you can set the 'retry_submission' option to make a second attempt at sending the report a few seconds later, in case the first one fails. This could be useful for extremely slow connections.</p>
<p>Finally, lack of Internet connection or firewall filtering will prevent the report from reaching the CPAN Testers servers. If you are experiencing HTTPS issues or messages complaining about SSL modules, try installing the LWP::Protocol::https module and trying again. If all fails, you may still change the transport uri to use HTTP instead of HTTPS, though this is <i>not</i> recommended.</p> <h3>Why didn't my test report show up on CPAN Testers?</h3>
<p>There is a delay between the time reports are sent to the Metabase and when they they appear on the CPAN Testers website. There is a further delay before summary statistics appear on search.cpan.org. If your reports do not appear after 24 hours, please contact the cpan-testers-discuss email list (&lt;http://lists.perl.org/list/cpan-testers-discuss.html&gt;) or join the &quot;#cpantesters-discuss&quot; IRC channel on &quot;irc.perl.org&quot;.</p> <h2>CPAN TESTERS</h2> <h3>Where can I find out more about CPAN Testers?</h3>
<p>A good place to start is the CPAN Testers Wiki: &lt;http://wiki.cpantesters.org/&gt;</p> <h3>Where can I find statistics about reports sent to CPAN Testers?</h3>
<p>CPAN Testers statistics are compiled at &lt;http://stats.cpantesters.org/&gt;</p> <h3>How do I make sure I get credit for my test reports?</h3>
<p>To get credit in the statistics, use the same Metabase profile file and the same email address wherever you run tests.</p> <h2>SEE ALSO</h2>
<ul> <li>CPAN::Testers</li> <li>CPAN::Reporter</li> <li>Test::Reporter</li>
</ul> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2023 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
