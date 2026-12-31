---
title: "certmonger-local-submit(8)"
name: "certmonger-local-submit"
section: "8"
letter: "c"
url: "/docs/linux/man/8-certmonger-local-submit/"
description: "local-submit"
---

<p>local-submit</p>
 <h2>SYNOPSIS</h2>
<pre><code>local-submit [-d state-directory] [-v] [csrfile]</code></pre><h2>DESCRIPTION</h2>
<p><i>local-submit</i> is the helper which <i>certmonger</i> uses to implement its local signer. It is not normally run interactively, but it can be for troubleshooting purposes. The signing request which is to be submitted should either be in a file whose name is given as an argument, or fed into <i>local-submit</i> via stdin.</p>
<p>The local signer is currently hard-coded to generate and use a 2048-bit RSA key and a name and initial serial number based on a UUID, replacing that key and certificate at roughly the midpoint of their useful lifetime.</p>
<p><b>certmonger</b> supports retrieving the list of current and previously-used local CA certificates. See <b><a href="/docs/linux/man/1-getcert-request/">getcert-request</a></b>(1) and <b><a href="/docs/linux/man/1-getcert-resubmit/">getcert-resubmit</a></b>(1) for information about specifying where those certificates should be stored.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>DIR</i>, <b>--ca-data-directory</b>=<i>DIR</i></dt> 
<dd>Identifies the directory which contains the local signer's private key, certificates, and other data used by the local signer.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increases the verbosity of the tool's diagnostic logging.  </dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>if the certificate was issued. The new certificate will be printed.</dd> 
<dt>3</dt> 
<dd>if the helper needs to be called again. An error message may be printed.</dd> 
<dt>4</dt> 
<dd>if critical configuration information is missing. An error message may be printed.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>creds</i></dt> 
<dd>is currently a PKCS#12 bundle containing the local signer's current signing key and current and previously-used signer certificates. It should not be modified except by the local signer. A new key is currently generated when ever a new signer certificate is needed.</dd> 
<dt><i>serial</i></dt> 
<dd>currently contains the serial number which will be used for the next issued certificate. It should not be modified except by the local signer.  </dd>
</dl> <h2>BUGS</h2>
<p>Please file tickets for any that you find at https://fedorahosted.org/certmonger/</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-certmonger/">certmonger</a></b>(8) <b><a href="/docs/linux/man/1-getcert/">getcert</a></b>(1) <b><a href="/docs/linux/man/1-getcert-add-ca/">getcert-add-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-add-scep-ca/">getcert-add-scep-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list-cas/">getcert-list-cas</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list/">getcert-list</a></b>(1) <b><a href="/docs/linux/man/1-getcert-modify-ca/">getcert-modify-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh-ca/">getcert-refresh-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh/">getcert-refresh</a></b>(1) <b>getcert-rekey</b>(1) <b><a href="/docs/linux/man/1-getcert-remove-ca/">getcert-remove-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-resubmit/">getcert-resubmit</a></b>(1) <b><a href="/docs/linux/man/1-getcert-start-tracking/">getcert-start-tracking</a></b>(1) <b><a href="/docs/linux/man/1-getcert-status/">getcert-status</a></b>(1) <b><a href="/docs/linux/man/1-getcert-stop-tracking/">getcert-stop-tracking</a></b>(1) <b><a href="/docs/linux/man/8-certmonger-certmaster-submit/">certmonger-certmaster-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-ipa-renew-agent-submit/">certmonger-dogtag-ipa-renew-agent-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-submit/">certmonger-dogtag-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-ipa-submit/">certmonger-ipa-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-scep-submit/">certmonger-scep-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger_selinux/">certmonger_selinux</a></b>(8)</p>
