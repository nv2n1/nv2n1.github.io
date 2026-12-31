---

title: "getcert-stop-tracking(1)"
name: "getcert-stop-tracking"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getcert-stop-tracking/"
description: "getcert"
---

<p>getcert</p>
 <h2>SYNOPSIS</h2>
<pre><code>getcert stop-tracking [options]</code></pre><h2>DESCRIPTION</h2>
<p>Tells <i>certmonger</i> to stop monitoring or attempting to obtain or refresh a certificate.</p>
 <h2>TRACKING OPTIONS</h2>
<dl> 
<dt><b>-i</b> <i>NAME</i>, <b>--id</b>=<i>NAME</i></dt> 
<dd>The certificate was tracked using the request with the specified nickname. If this option is not specified, some combination of <b>-d</b> and <b>-n</b> or <b>-f</b> can be used to specify which certificate should henceforth be forgotten.  </dd>
</dl> <h2>KEY AND CERTIFICATE STORAGE OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>DIR</i>, --dbdir=<i>DIR</i></dt> 
<dd>The certificate is the one stored in the specified NSS database.</dd> 
<dt><b>-n</b> <i>NAME</i>, --nickname=<i>NAME</i></dt> 
<dd>The certificate is the one which has this nickname. Only valid with <b>-d</b>.</dd> 
<dt><b>-t</b> <i>TOKEN</i>, <b>--token</b>=<i>TOKEN</i></dt> 
<dd>If the NSS database has more than one token available, the certificate is stored in this token. This argument only rarely needs to be specified. Only valid with <b>-d</b>.</dd> 
<dt><b>-f</b> <i>FILE</i>, <b>--certfile</b>=<i>FILE</i></dt> 
<dd>The certificate is or was to be stored in this file.</dd> 
<dt><b>-k</b> <i>FILE</i>, <b>--keyfile</b>=<i>FILE</i></dt> 
<dd>The private key is or was to be stored in this file. Only valid with <b>-f</b>.  </dd>
</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose about errors. Normally, the details of an error received from the daemon will be suppressed if the client can make a diagnostic suggestion.</dd>
</dl> <h2>BUS OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--session</b></dt> 
<dd>Connect to certmonger on the session bus rather than the system bus.</dd> 
<dt><b>-S</b>, <b>--system</b></dt> 
<dd>Connect to certmonger on the system bus rather than the session bus. This is the default.</dd>
</dl> <h2>BUGS</h2>
<p>Please file tickets for any that you find at https://fedorahosted.org/certmonger/</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-certmonger/">certmonger</a></b>(8) <b><a href="/docs/linux/man/1-getcert/">getcert</a></b>(1) <b><a href="/docs/linux/man/1-getcert-add-ca/">getcert-add-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-add-scep-ca/">getcert-add-scep-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list-cas/">getcert-list-cas</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list/">getcert-list</a></b>(1) <b><a href="/docs/linux/man/1-getcert-modify-ca/">getcert-modify-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh-ca/">getcert-refresh-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh/">getcert-refresh</a></b>(1) <b>getcert-rekey</b>(1) <b><a href="/docs/linux/man/1-getcert-remove-ca/">getcert-remove-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-request/">getcert-request</a></b>(1) <b><a href="/docs/linux/man/1-getcert-resubmit/">getcert-resubmit</a></b>(1) <b><a href="/docs/linux/man/1-getcert-start-tracking/">getcert-start-tracking</a></b>(1) <b><a href="/docs/linux/man/1-getcert-status/">getcert-status</a></b>(1) <b><a href="/docs/linux/man/8-certmonger-certmaster-submit/">certmonger-certmaster-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-ipa-renew-agent-submit/">certmonger-dogtag-ipa-renew-agent-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-submit/">certmonger-dogtag-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-ipa-submit/">certmonger-ipa-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-local-submit/">certmonger-local-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-scep-submit/">certmonger-scep-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger_selinux/">certmonger_selinux</a></b>(8)</p>
