---
title: "Mail::SpamAssassin::Plugin::PhishTag(3)"
name: "mail-spamassassin-plugin-phishtag"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-phishtag/"
description: "PhishTag – SpamAssassin plugin for redirecting links in incoming emails."
---

<p>PhishTag – SpamAssassin plugin for redirecting links in incoming emails.</p> <h2>SYNOPSIS</h2>
<pre><code> loadplugin     Mail::SpamAssassin::Plugin::PhishTag
 trigger_ratio    0.1
 trigger_target   RULE_NAME  http://www.antiphishing.org/consumer_recs.html</code></pre><h2>DESCRIPTION</h2>
<p>PhishTag enables administrators to rewrite links in emails that trigger certain tests, preferably anti-phishing blocklist tests. The plugin will inhibit the blocking of a portion of the emails that trigger the test by SpamAssassin, and let them pass to the users' inbox after the rewrite. It is useful in providing training to email users about company policies and general email usage.</p> <h2>OPTIONS</h2>
<p>The following options can be set by modifying the configuration file.</p>
<ul> <li>trigger_ratio percentage_value <p>Sets the probability in percentage that a positive test will trigger the email rewrite, e.g. 0.1 will rewrite on the average 1 in 1000 emails that match the trigger.</p> </li> <li>trigger_target RULE_NAME http_url <p>The name of the test which would trigger the email rewrite; all the URLs will be replaced by http_url.</p> </li>
</ul> <h2>DOWNLOAD</h2>
<p>The source of this plugin is available at: http://umut.topkara.org/PhishTag/PhishTag.pm a sample configuration file is also available: http://umut.topkara.org/PhishTag/PhishTag.cf</p> <h2>SEE ALSO</h2>
<p>Check the list of tests performed by SpamAssassin to modify the configuration file to match your needs from https://spamassassin.apache.org/tests.html</p> <h2>AUTHOR</h2>
<p>Umut Topkara, 2008, &lt;umut@topkara.org&gt; http://umut.topkara.org</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This plugin is free software; you can redistribute it and/or modify it under the same terms as SpamAssassin itself, either version 3.2.4 or, at your option, any later version of SpamAssassin you may have available.</p>
