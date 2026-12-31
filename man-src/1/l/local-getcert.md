---

title: "local-getcert(1)"
name: "local-getcert"
section: "1"
letter: "l"
url: "/docs/linux/man/1-local-getcert/"
description: "local-getcert"
---

<p>local-getcert</p>
 <h2>SYNOPSIS</h2>
<pre><code>local-getcert request [options]
local-getcert resubmit [options]
local-getcert start-tracking [options]
local-getcert status [options]
local-getcert stop-tracking [options]
local-getcert list [options]
local-getcert list-cas [options]
local-getcert refresh-cas [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>local-getcert</i> tool issues requests to a org.fedorahosted.certmonger service on behalf of the invoking user. It can ask the service to begin enrollment, optionally generating a key pair to use, it can ask the service to begin monitoring a certificate in a specified location for expiration, and optionally to refresh it when expiration nears, it can list the set of certificates that the service is already monitoring, or it can list the set of CAs that the service is capable of using.</p>
<p>If no command is given as the first command-line argument, <i>local-getcert</i> will print short usage information for each of its functions.</p>
<p>The <i>local-getcert</i> tool behaves identically to the generic <i>getcert</i> tool when it is used with the <b>-c</b> <b></b><i>local</i> option.</p>
<p><b>certmonger</b> supports retrieving the list of current and previously-used local CA certificates. See <b><a href="/docs/linux/man/1-getcert-request/">getcert-request</a></b>(1) and <b><a href="/docs/linux/man/1-getcert-resubmit/">getcert-resubmit</a></b>(1) for information about using the <b>-F</b> and <b>-a</b> options to specify where those certificates should be stored.</p>
 <h2>BUGS</h2>
<p>Please file tickets for any that you find at https://fedorahosted.org/certmonger/</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-certmonger/">certmonger</a></b>(8) <b><a href="/docs/linux/man/1-getcert/">getcert</a></b>(1) <b><a href="/docs/linux/man/1-getcert-add-ca/">getcert-add-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-add-scep-ca/">getcert-add-scep-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list-cas/">getcert-list-cas</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list/">getcert-list</a></b>(1) <b><a href="/docs/linux/man/1-getcert-modify-ca/">getcert-modify-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh-ca/">getcert-refresh-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh/">getcert-refresh</a></b>(1) <b>getcert-rekey</b>(1) <b><a href="/docs/linux/man/1-getcert-remove-ca/">getcert-remove-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-request/">getcert-request</a></b>(1) <b><a href="/docs/linux/man/1-getcert-resubmit/">getcert-resubmit</a></b>(1) <b><a href="/docs/linux/man/1-getcert-start-tracking/">getcert-start-tracking</a></b>(1) <b><a href="/docs/linux/man/1-getcert-status/">getcert-status</a></b>(1) <b><a href="/docs/linux/man/1-getcert-stop-tracking/">getcert-stop-tracking</a></b>(1) <b><a href="/docs/linux/man/8-certmonger-certmaster-submit/">certmonger-certmaster-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-ipa-renew-agent-submit/">certmonger-dogtag-ipa-renew-agent-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-submit/">certmonger-dogtag-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-ipa-submit/">certmonger-ipa-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-local-submit/">certmonger-local-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-scep-submit/">certmonger-scep-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger_selinux/">certmonger_selinux</a></b>(8)</p>
