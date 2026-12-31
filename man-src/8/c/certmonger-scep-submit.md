---
title: "certmonger-scep-submit(8)"
name: "certmonger-scep-submit"
section: "8"
letter: "c"
url: "/docs/linux/man/8-certmonger-scep-submit/"
description: "scep-submit"
---

<p>scep-submit</p>
 <h2>SYNOPSIS</h2>
<pre><code>scep-submit -u SERVER-URL [-r ra-cert-file] [-R ca-cert-file] [-I other-certs-file] [-N ca-cert-file] [-i ca-identifier] [-v] [-n] [-c|-C|-g|-p] [pkimessage-filename]</code></pre><h2>DESCRIPTION</h2>
<p><i>scep-submit</i> is the helper which <i>certmonger</i> can use to transmit certificate enrollment and renewal requests to servers using SCEP. It is not normally run interactively, but it can be for troubleshooting purposes.</p>
<p>The request which is to be submitted should be a PEM-encoded SCEP pkiMessage either in a file whose name is given as an argument, or fed into <i>scep-submit</i> via stdin.</p>
 <h2>MODES</h2>
<dl> 
<dt><b>-c</b>, --retrieve-ca-capabilities</dt> 
<dd><i>scep-submit</i> will issue a <i>GetCACaps</i> request to the server and print the results.</dd> 
<dt><b>-C</b>, --retrieve-ca-certificates</dt> 
<dd><i>scep-submit</i> will issue a <i>GetCACert</i> request to the server, parse the response, and then print, in order, the RA certificate, the CA certificate, and any additional certificates.</dd> 
<dt><b>-p</b>, <b>--pki-message</b></dt> 
<dd><i>scep-submit</i> will issue a <i>PKIOperation</i> request to the server using the passed-in message as the message content. It will parse the server's response, verify the signature, and if the response includes an issued certificate, it will output the <i>pkcsPKIEnvelope</i> in PEM format. If the response indicates an error, it will print the error.</dd> 
<dt><b>-g</b>, <b>--get-initial-cert</b></dt> 
<dd><i>scep-submit</i> will issue a <i>PKIOperation</i> request to the server using the passed-in message as the message content. It will parse the server's response, verify the signature, and if the response includes an issued certificate, it will output the <i>pkcsPKIEnvelope</i> in PEM format. If the response indicates an error, it will print the error.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-u</b> <i>URL</i>, <b>--url</b>=<i>URL</i></dt> 
<dd>The location of the SCEP interface provided by the CA. This is typically <i>http://</i><b>SERVER</b><i>/cgi-bin/PKICLIENT.EXE</i> or <i>http://</i><b>SERVER</b><i>/certsrv/mscep/mscep.dll</i>. This option is always required.</dd> 
<dt><b>-R</b> <i>FILE</i>, <b>--cacert</b>=<i>FILE</i></dt> 
<dd>The location of the CA certificate which was used to issue the SCEP web server's certificate in PEM form. If the URL specified with the <b>-u</b> option is an <i>https</i> URL, then this option is required.</dd> 
<dt><b>-N</b> <i>FILE</i>, <b>--signingca</b>=<i>FILE</i></dt> 
<dd>The location of a PEM-formatted copy of the SCEP server's CA certificate. A discovered value is normally supplied by the certmonger daemon, but one can be specified for troubleshooting purposes.</dd> 
<dt><b>-r</b> <i>FILE</i>, <b>--racert</b>=<i>FILE</i></dt> 
<dd>The location of the SCEP server's RA certificate, which is expected to be used for signing responses sent by the SCEP server back to the client. This option is required when either the <b>-g</b> flag or the <b>-p</b> flag is specified.</dd> 
<dt><b>-I</b> <i>FILE</i>, <b>--other-certs</b>=<i>FILE</i></dt> 
<dd>The location of a file containing other PEM-formatted certificates which may be needed in order to properly verify signed responses sent by the SCEP server back to the client. This option may be necessary when either the <b>-g</b> flag or the <b>-p</b> flag is specified.</dd> 
<dt><b>-i</b> <i>NAME</i>, <b>--ca-identifier</b>=<i>NAME</i></dt> 
<dd>When called with the <b>-c</b> or <b>-C</b> flag, this option can be used to specify the CA identifier which is passed to the server as part of the client's request. The default is &quot;0&quot;.</dd> 
<dt><b>-n</b>, <b>--non-renewal</b></dt> 
<dd>The SCEP Renewal feature allows a client with a previously-issued certificate to use that certificate and the associated private key to request a new certificate for a different key pair, and can be used to support <i>certmonger</i>'s rekeying feature if the SCEP server advertises support for it. This option forces the <i>scep-submit</i> helper to prefer to issue requests which do not make use of this feature.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increases the logging level. Use twice for more logging. This option is mainly useful for troubleshooting.  </dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>if the certificate was issued. The pkcsPKIEnvelope will be printed in PEM-encoded form.</dd> 
<dt>1</dt> 
<dd>if the CA is still thinking. A cookie (state) value will be printed.</dd> 
<dt>2</dt> 
<dd>if the CA rejected the request. An error message may be printed.</dd> 
<dt>3</dt> 
<dd>if the CA was unreachable. An error message may be printed.</dd> 
<dt>4</dt> 
<dd>if critical configuration information is missing. An error message may be printed.</dd> 
<dt>5</dt> 
<dd>if the CA is still thinking. A suggested poll delay (specified in seconds) and a cookie (state) value will be printed.</dd> 
<dt>16</dt> 
<dd>if the helper needs an SCEP pkiMessage, but couldn't read one.</dd> 
<dt>17</dt> 
<dd>if the CA indicates that the client needs to attempt enrollment using a new key pair.  </dd>
</dl> <h2>BUGS</h2>
<p>Please file tickets for any that you find at https://fedorahosted.org/certmonger/</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-certmonger/">certmonger</a></b>(8) <b><a href="/docs/linux/man/1-getcert/">getcert</a></b>(1) <b><a href="/docs/linux/man/1-getcert-add-ca/">getcert-add-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-add-scep-ca/">getcert-add-scep-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list-cas/">getcert-list-cas</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list/">getcert-list</a></b>(1) <b><a href="/docs/linux/man/1-getcert-modify-ca/">getcert-modify-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh-ca/">getcert-refresh-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh/">getcert-refresh</a></b>(1) <b>getcert-rekey</b>(1) <b><a href="/docs/linux/man/1-getcert-remove-ca/">getcert-remove-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-resubmit/">getcert-resubmit</a></b>(1) <b><a href="/docs/linux/man/1-getcert-start-tracking/">getcert-start-tracking</a></b>(1) <b><a href="/docs/linux/man/1-getcert-status/">getcert-status</a></b>(1) <b><a href="/docs/linux/man/1-getcert-stop-tracking/">getcert-stop-tracking</a></b>(1) <b><a href="/docs/linux/man/8-certmonger-certmaster-submit/">certmonger-certmaster-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-ipa-renew-agent-submit/">certmonger-dogtag-ipa-renew-agent-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-submit/">certmonger-dogtag-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-ipa-submit/">certmonger-ipa-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-local-submit/">certmonger-local-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger_selinux/">certmonger_selinux</a></b>(8)</p>
