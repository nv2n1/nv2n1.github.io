---

title: "getcert-add-scep-ca(1)"
name: "getcert-add-scep-ca"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getcert-add-scep-ca/"
description: "getcert"
---

<p>getcert</p>
 <h2>SYNOPSIS</h2>
<pre><code>getcert add-scep-ca [options]</code></pre><h2>DESCRIPTION</h2>
<p>Adds a CA configuration to <i>certmonger</i>, which can subsequently be used to enroll certificates. The configuration will use the bundled <i>scep-submit</i> helper. The <i>add-scep-ca</i> command is more or less a wrapper for the <i>add-ca</i> command.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>All user-provided certificate files must be in PEM format.</dt> 
 
<dt><b>-c</b> <i>NAME</i>, <b>--ca</b>=<i>NAME</i></dt> 
<dd>The nickname to give to this CA configuration. This same value can later be passed in to <i>getcert</i>'s <i>request</i>, <i>resubmit</i>, and <i>start-tracking</i> commands using the <b>-c</b> flag.</dd> 
<dt><b>-u</b> <i>URL</i>, <b>--url</b>=<i>URL</i></dt> 
<dd>The location of the SCEP server's enrollment interface. This option must be specified.</dd> 
<dt><b>-R</b> <i>FILE</i>, <b>--ca-cert</b>=<i>FILE</i></dt> 
<dd>The location of a PEM-formatted copy of the CA's certificate used to verify the TLS connection the SCEP server. <p>This option must be specified if the URL is an <i>https</i> location.</p> </dd> 
<dt><b>-N</b> <i>FILE</i>, <b>--signingca</b>=<i>FILE</i></dt> 
<dd>The location of a PEM-formatted copy of the SCEP server's CA certificate. A discovered value is normally supplied by the certmonger daemon, but one can be specified for troubleshooting purposes.</dd> 
<dt><b>-r</b> <i>FILE</i>, <b>--ra-cert</b>=<i>FILE</i></dt> 
<dd>The location of a PEM-formatted copy of the SCEP server's RA's certificate. A discovered value is normally supplied by the certmonger daemon, but one can be specified for troubleshooting purposes.</dd> 
<dt><b>-I</b> <i>FILE</i>, <b>--other-certs</b>=<i>FILE</i></dt> 
<dd>The location of a file containing other PEM-formatted certificates which may be needed in order to properly verify signed responses sent by the SCEP server back to the client. A discovered set is normally supplied by the certmonger daemon, but can be specified for troubleshooting purposes.</dd> 
<dt><b>-i</b> <i>ID</i>, <b>--id</b>=<i>ID</i></dt> 
<dd>A CA identifier value which will passed to the server when the <i>scep-submit</i> helper is used to retrieve copies of the server's certificates.</dd> 
<dt><b>-n</b>, <b>--non-renewal</b></dt> 
<dd>The SCEP Renewal feature allows a client with a previously-issued certificate to use that certificate and the associated private key to request a new certificate for a different key pair, and can be used to support <i>certmonger</i>'s rekeying feature if the SCEP server advertises support for it. This option forces the <i>scep-submit</i> helper to issue requests without making use of this feature.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose about errors. Normally, the details of an error received from the daemon will be suppressed if the client can make a diagnostic suggestion.  </dd>
</dl> <h2>BUGS</h2>
<p>Please file tickets for any that you find at https://fedorahosted.org/certmonger/</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-certmonger/">certmonger</a></b>(8) <b><a href="/docs/linux/man/1-getcert/">getcert</a></b>(1) <b><a href="/docs/linux/man/1-getcert-add-ca/">getcert-add-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list-cas/">getcert-list-cas</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list/">getcert-list</a></b>(1) <b><a href="/docs/linux/man/1-getcert-modify-ca/">getcert-modify-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh-ca/">getcert-refresh-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh/">getcert-refresh</a></b>(1) <b>getcert-rekey</b>(1) <b><a href="/docs/linux/man/1-getcert-remove-ca/">getcert-remove-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-request/">getcert-request</a></b>(1) <b><a href="/docs/linux/man/1-getcert-resubmit/">getcert-resubmit</a></b>(1) <b><a href="/docs/linux/man/1-getcert-status/">getcert-status</a></b>(1) <b><a href="/docs/linux/man/1-getcert-stop-tracking/">getcert-stop-tracking</a></b>(1) <b><a href="/docs/linux/man/8-certmonger-certmaster-submit/">certmonger-certmaster-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-ipa-renew-agent-submit/">certmonger-dogtag-ipa-renew-agent-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-submit/">certmonger-dogtag-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-ipa-submit/">certmonger-ipa-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-local-submit/">certmonger-local-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-scep-submit/">certmonger-scep-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger_selinux/">certmonger_selinux</a></b>(8)</p>
