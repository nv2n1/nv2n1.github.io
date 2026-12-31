---

title: "getcert(1)"
name: "getcert"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getcert/"
description: "getcert"
---

<p>getcert</p>
 <h2>SYNOPSIS</h2>
<pre><code>getcert request [options]
getcert start-tracking [options]
getcert stop-tracking [options]
getcert resubmit [options]
getcert rekey [options]
getcert refresh [options]
getcert list [options]
getcert status [options]
getcert add-ca [options]
getcert add-scep-ca [options]
getcert list-cas [options]
getcert modify-ca [options]
getcert refresh-ca [options]
getcert remove-ca [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>getcert</i> tool issues requests to a org.fedorahosted.certmonger service on behalf of the invoking user. It can ask the service to begin enrollment, optionally generating a key pair to use, it can ask the service to begin monitoring a certificate in a specified location for expiration, and optionally to refresh it when expiration nears, it can list the set of certificates that the service is already monitoring, or it can list the set of CAs that the service is capable of using.</p>
<p>If no command is given as the first command-line argument, <i>getcert</i> will print short usage information for each of its functions.</p>
<p>If <i>getcert</i> is invoked by a user with UID 0, and there is no system bus available, <i>getcert</i> will attempt to launch a temporary copy of the <i>certmonger</i> daemon to handle its requests.</p>
 <h2>COMMON ARGUMENTS</h2>
<p>If <i>CERTMONGER_PVT_ADDRESS</i> is set in the environment, <i>getcert</i> contacts the service directly at the specified location. All commands can take either the <b>-s</b> or <b>-S</b> arguments, which instruct <i>getcert</i> to contact the org.fedorahosted.certmonger service on the session or system bus, if no value is set. By default, <i>getcert</i> consults the org.fedorahosted.certmonger service attached to the system bus.</p>
 <h2>EXIT STATUS</h2>
<p>The exit status is 0 on success, nonzero on error.</p>
<p>0 Success</p>
<p>1 Error</p>
<p>2 Duplicate entry</p>
 <h2>BUGS</h2>
<p>Please file tickets for any that you find at https://fedorahosted.org/certmonger/</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-certmonger/">certmonger</a></b>(8) <b><a href="/docs/linux/man/1-getcert-add-ca/">getcert-add-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-add-scep-ca/">getcert-add-scep-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list-cas/">getcert-list-cas</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list/">getcert-list</a></b>(1) <b><a href="/docs/linux/man/1-getcert-modify-ca/">getcert-modify-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh-ca/">getcert-refresh-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh/">getcert-refresh</a></b>(1) <b>getcert-rekey</b>(1) <b><a href="/docs/linux/man/1-getcert-remove-ca/">getcert-remove-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-request/">getcert-request</a></b>(1) <b><a href="/docs/linux/man/1-getcert-resubmit/">getcert-resubmit</a></b>(1) <b><a href="/docs/linux/man/1-getcert-start-tracking/">getcert-start-tracking</a></b>(1) <b><a href="/docs/linux/man/1-getcert-status/">getcert-status</a></b>(1) <b><a href="/docs/linux/man/1-getcert-stop-tracking/">getcert-stop-tracking</a></b>(1) <b><a href="/docs/linux/man/8-certmonger-certmaster-submit/">certmonger-certmaster-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-ipa-renew-agent-submit/">certmonger-dogtag-ipa-renew-agent-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-submit/">certmonger-dogtag-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-ipa-submit/">certmonger-ipa-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-local-submit/">certmonger-local-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-scep-submit/">certmonger-scep-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger_selinux/">certmonger_selinux</a></b>(8)</p>
