---

title: "getcert-refresh(1)"
name: "getcert-refresh"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getcert-refresh/"
description: "getcert"
---

<p>getcert</p>
 <h2>SYNOPSIS</h2>
<pre><code>getcert refresh [options]</code></pre><h2>DESCRIPTION</h2>
<p>Forces <i>certmonger</i> to immediately check on the status of an enrollment request for which it was either unable to contact a CA or for which it is waiting for the CA.</p>
 <h2>SPECIFYING REQUESTS BY NICKNAME</h2>
<dl> 
<dt><b>-i</b> <i>NAME</i>, <b>--id</b>=<i>NAME</i></dt> 
<dd>Check on the status of the signing request which has this nickname. If this option is not specified, and a tracking entry which matches the certificate storage options which are specified already exists, that entry will be used. If not specified, the location of the certificate should be specified with either a combination of the <b>-d</b> and <b>-n</b> options, or with the <b>-f</b> option.  </dd>
</dl> <h2>SPECIFYING REQUESTS BY CERTIFICATE LOCATION</h2>
<dl> 
<dt><b>-d</b> IDIR, <b>--dbdir</b>=<i>DIR</i></dt> 
<dd>The certificate is in the NSS database in the specified directory.</dd> 
<dt><b>-n</b> <i>NAME</i>, <b>--nickname</b>=<i>NAME</i></dt> 
<dd>The certificate in the NSS database named with <b>-d</b> has the specified nickname. Only valid with <b>-d</b>.</dd> 
<dt><b>-t</b> <i>TOKEN</i>, <b>--token</b>=<i>TOKEN</i></dt> 
<dd>If the NSS database has more than one token available, the certificate is stored in this token. This argument only rarely needs to be specified. Only valid with <b>-d</b>.</dd> 
<dt><b>-f</b> <i>FILE</i>, <b>--certfile</b>=<i>FILE</i></dt> 
<dd>The certificate is stored in the named file.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Refresh information about all requests for which the service will need to attempt to contact the CA again.  </dd>
</dl> <h2>BUGS</h2>
<p>Please file tickets for any that you find at https://fedorahosted.org/certmonger/</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-certmonger/">certmonger</a></b>(8) <b><a href="/docs/linux/man/1-getcert/">getcert</a></b>(1) <b><a href="/docs/linux/man/1-getcert-add-ca/">getcert-add-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-add-scep-ca/">getcert-add-scep-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list-cas/">getcert-list-cas</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list/">getcert-list</a></b>(1) <b><a href="/docs/linux/man/1-getcert-modify-ca/">getcert-modify-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh-ca/">getcert-refresh-ca</a></b>(1) <b>getcert-rekey</b>(1) <b><a href="/docs/linux/man/1-getcert-remove-ca/">getcert-remove-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-request/">getcert-request</a></b>(1) <b><a href="/docs/linux/man/1-getcert-resubmit/">getcert-resubmit</a></b>(1) <b><a href="/docs/linux/man/1-getcert-start-tracking/">getcert-start-tracking</a></b>(1) <b><a href="/docs/linux/man/1-getcert-status/">getcert-status</a></b>(1) <b><a href="/docs/linux/man/1-getcert-stop-tracking/">getcert-stop-tracking</a></b>(1) <b><a href="/docs/linux/man/8-certmonger-certmaster-submit/">certmonger-certmaster-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-ipa-renew-agent-submit/">certmonger-dogtag-ipa-renew-agent-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-submit/">certmonger-dogtag-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-ipa-submit/">certmonger-ipa-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-local-submit/">certmonger-local-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-scep-submit/">certmonger-scep-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger_selinux/">certmonger_selinux</a></b>(8)</p>
