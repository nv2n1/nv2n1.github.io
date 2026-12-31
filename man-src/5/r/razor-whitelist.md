---
title: "razor-whitelist(5)"
name: "razor-whitelist"
section: "5"
letter: "r"
url: "/docs/linux/man/5-razor-whitelist/"
description: "\"razor-whitelist\" – Format for Vipul's Razor Whitelist"
---

<p>&quot;razor-whitelist&quot; – Format for Vipul's Razor Whitelist</p> <h2>DESCRIPTION</h2>
<p>The razor whitelist is a list of email addresses and body signatures. Emails that match the whitelist are not processed by any of the Razor Agents. That is, They are not checked, reported, or revoked. In the case of <b><a href="/docs/linux/man/1-razor-check/">razor-check</a></b>(1), they are instantly marked as non-spam.</p> <h2>LOCATION</h2>
<p>The razor whitelist is usually &quot;&lt;razorhome&gt;/razor-whitelist&quot;. The &quot;whitelist&quot; parameter in <b><a href="/docs/linux/man/5-razor-agent-conf/">razor-agent.conf</a></b>(5) should point to this file. If the &quot;whitelist&quot; parameter in <b><a href="/docs/linux/man/5-razor-agent-conf/">razor-agent.conf</a></b>(5) is missing, &quot;whitelist&quot; is not used.</p> <h2>FORMAT</h2>
<p>Each whitelist rule is placed on a line of its own. Lines that begin in a `#' character are considered to be comments and are ignored by the parser. A rule contains the name of a header and the string to match against the header, separated by whitespace. Here are some examples:</p>

<pre> to bugtraq@securityfocus.com
 cc a.list@somewhere.net
</pre>
<p>These rules imply that when a mail contains &quot;bugtraq@securityfocus.com&quot; in its `to' and `cc' headers, it should be whitelisted. It's worth noting that a match occurs if the address string matches any part of the address.</p>

<pre> from @mydomain.com
</pre>
<p>A special rule called `sha1' can be used for whitelisting signatures. For example:</p>

<pre> sha1 75f8bcc2357366bbfa9c6ab0b6e5648ed0cf7083
</pre>
<p>whitelists a message with the body of `test'.</p> <h2>AUTHORS</h2>
<p>Vipul Ved Prakash &lt;mail@vipul.net&gt;, and Chad Norwood &lt;chad@samo.org&gt;</p> <h2>SEE ALSO</h2>
<p><b>razor-agents</b>(1), <b><a href="/docs/linux/man/5-razor-agent-conf/">razor-agent.conf</a></b>(5), <b><a href="/docs/linux/man/1-razor-check/">razor-check</a></b>(1), <b><a href="/docs/linux/man/1-razor-admin/">razor-admin</a></b>(1), <b><a href="/docs/linux/man/1-razor-report/">razor-report</a></b>(1), <b><a href="/docs/linux/man/1-razor-revoke/">razor-revoke</a></b>(1)</p> <h2>LICENSE</h2>
<p>This is free software, distributed under the Artistic License 2.0.</p>
