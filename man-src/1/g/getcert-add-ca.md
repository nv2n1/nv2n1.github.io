---

title: "getcert-add-ca(1)"
name: "getcert-add-ca"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getcert-add-ca/"
description: "getcert"
---

<p>getcert</p>
 <h2>SYNOPSIS</h2>
<pre><code>getcert add-ca [options]</code></pre><h2>DESCRIPTION</h2>
<p>Adds a CA configuration to <i>certmonger</i>, which can subsequently be used to enroll certificates.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> <i>NAME</i>, <b>--ca</b>=<i>NAME</i></dt> 
<dd>The nickname to give to this CA configuration. This same value can later be passed in to <i>getcert</i>'s <i>request</i>, <i>resubmit</i>, and <i>start-tracking</i> commands using the <b>-c</b> flag.</dd> 
<dt><b>-e</b> <i>COMMAND</i>, <b>--command</b>=<i>COMMAND</i></dt> 
<dd>The helper command to run for communicating with the CA. The helper will be used to pass signing requests to the CA, relay the CA's responses back to the <i>certmonger</i> service, and to read information about the CA.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose about errors. Normally, the details of an error received from the daemon will be suppressed if the client can make a diagnostic suggestion.  </dd>
</dl> <h2>BUGS</h2>
<p>Please file tickets for any that you find at https://fedorahosted.org/certmonger/</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-certmonger/">certmonger</a></b>(8) <b><a href="/docs/linux/man/1-getcert/">getcert</a></b>(1) <b><a href="/docs/linux/man/1-getcert-add-scep-ca/">getcert-add-scep-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list-cas/">getcert-list-cas</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list/">getcert-list</a></b>(1) <b><a href="/docs/linux/man/1-getcert-modify-ca/">getcert-modify-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh-ca/">getcert-refresh-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh/">getcert-refresh</a></b>(1) <b>getcert-rekey</b>(1) <b><a href="/docs/linux/man/1-getcert-remove-ca/">getcert-remove-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-request/">getcert-request</a></b>(1) <b><a href="/docs/linux/man/1-getcert-resubmit/">getcert-resubmit</a></b>(1) <b><a href="/docs/linux/man/1-getcert-status/">getcert-status</a></b>(1) <b><a href="/docs/linux/man/1-getcert-stop-tracking/">getcert-stop-tracking</a></b>(1) <b><a href="/docs/linux/man/8-certmonger-certmaster-submit/">certmonger-certmaster-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-ipa-renew-agent-submit/">certmonger-dogtag-ipa-renew-agent-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-submit/">certmonger-dogtag-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-ipa-submit/">certmonger-ipa-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-local-submit/">certmonger-local-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-scep-submit/">certmonger-scep-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger_selinux/">certmonger_selinux</a></b>(8)</p>
