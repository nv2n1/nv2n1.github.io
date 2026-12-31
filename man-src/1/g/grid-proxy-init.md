---

title: "grid-proxy-init(1)"
name: "grid-proxy-init"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grid-proxy-init/"
description: "grid-proxy-init – Generate a new proxy certificate"
---

<p>grid-proxy-init – Generate a new proxy certificate</p> <h2>SYNOPSIS</h2>
<p>grid-proxy-init -help | -usage | -version</p><p>grid-proxy-init [OPTIONS]</p><h2>DESCRIPTION</h2>
<p>The <b>grid-proxy-init</b> program generates X.509 proxy certificates derived from the currently available certificate files. By default, this command generates a &lt;ulink url=&quot;http://www.ietf.org/rfc/rfc3820.txt&quot;&gt;RFC 3820&lt;/ulink&gt; Proxy Certificate with a 2048 bit key, valid for 12 hours, in a file named /tmp/x509up_u’UID'. Command-line options and environment variables can modify the format, strength, lifetime, and location of the generated proxy certificate.</p>
<p>X.509 proxy certificates are short-lived certificates, signed usually by a user’s identity certificate or another proxy certificate. The key associated with a proxy certificate is unencrypted, so applications can authenticate using a proxy identity without providing a pass phrase.</p>
<p>Proxy certificates provide a convenient alternative to constantly entering passwords, but are also less secure than the user’s normal security credential. Therefore, they should always be user-readable only (this is enforced by the GSI libraries), and should be deleted after they are no longer needed.</p>
<p>This version of <b>grid-proxy-init</b> supports three different proxy formats: the old proxy format used in early releases of the Globus Toolkit up to version 2.4.x, an IETF draft version of X.509 Proxy Certificate profile used in Globus Toolkit 3.0.x and 3.2.x, and the RFC 3820 profile used in Globus Toolkit Version 4.0.x and 4.2.x. By default, this version of <b>grid-proxy-init</b> creates an RFC 3820 compliant proxy. To create a proxy compatible with older versions of the Globus Toolkit, use the <i>-old</i> or <i>-draft</i> command-line options.</p> <h2>OPTIONS</h2>
<p>The full set of command-line options to <b>grid-proxy-init</b> are:</p>
<p><b>-help, -usage</b></p>
<p>Display the command-line options to <b>grid-proxy-init</b>.</p>
<p><b>-version</b></p>
<p>Display the version number of the <b>grid-proxy-init</b> command.</p>
<p><b>-debug</b></p>
<p>Display information about the path to the certificate and key used to generate the proxy certificate, the path to the trusted certificate directory, and verbose error messages.</p>
<p><b>-q</b></p>
<p>Suppress all output from <b>grid-proxy-init</b> except for pass phrase prompts.</p>
<p><b>-verify</b></p>
<p>Perform certificate chain validity checks on the generated proxy.</p>
<p><b>-valid </b><b></b><i>HOURS:MINUTES</i><b>, -hours </b><b></b><i>HOURS</i></p>
<p>Create a certificate that is valid for <i>HOURS</i> hours and <i>MINUTES</i> minutes. If not specified, the default of twelve hours is used.</p>
<p><b>-cert </b><b></b><i>CERTFILE</i><b>, -key </b><b></b><i>KEYFILE</i></p>
<p>Create a proxy certificate signed by the certificate located in <i>CERTFILE</i> using the key located in <i>KEYFILE</i>. If not specified the default certificate and key will be used. This overrides the values of environment variables described below.</p>
<p><b>-certdir </b><b></b><i>CERTDIR</i></p>
<p>Search <i>CERTDIR</i> for trusted certificates if verifying the proxy certificate. If not specified, the default trusted certificate search path is used. This overrides the value of the X509_CERT_DIR environment variable.</p>
<p><b>-out </b><b></b><i>PROXYPATH</i></p>
<p>Write the generated proxy certificate file to <i>PROXYPATH</i> instead of the default path of /tmp/x509up_u’UID'.</p>
<p><b>-bits </b><b></b><i>BITS</i></p>
<p>When creating the proxy certificate, use a <i>BITS</i> bit key instead of the default 2048-bit keys.</p>
<p><b>-policy </b><b></b><i>POLICYFILE</i></p>
<p>Add the certificate policy data described in <i>POLICYFILE</i> as the ProxyCertInfo X.509 extension to the generated proxy certificate.</p>
<p><b>-pl </b><b></b><i>POLICY-OID</i><b>, -policy-language </b><b></b><i>POLICY-OID</i></p>
<p>Set the policy language identifier of the policy data specified by the <i>-policy</i> command-line option to the OID specified by the <i>POLICY-OID</i> string.</p>
<p><b>-path-length </b><b></b><i>MAXIMUM</i></p>
<p>Set the maximum length of the chain of proxies that can be created by the generated proxy to <i>MAXIMUM</i>. If not set, the default of an unlimited proxy chain length is used.</p>
<p><b>-pwstdin</b></p>
<p>Read the private key’s pass phrase from standard input instead of reading input from the controlling tty. This is useful when scripting <b>grid-proxy-init</b>.</p>
<p><b>-limited</b></p>
<p>Create a limited proxy. Limited proxies are generally refused by process-creating services, but may be used to authorize with other services.</p>
<p><b>-independent</b></p>
<p>Create an independent proxy. An independent proxy is not treated as an impersonation proxy but as a separate identity for authorization purposes.</p>
<p><b>-draft</b></p>
<p>Create a IETF draft proxy instead of the default RFC 3280-compliant proxy. This type of proxy uses a non-standard proxy policy identifier. This might be useful for authenticating with older versions of the Globus Toolkit.</p>
<p><b>-old</b></p>
<p>Create a legacy proxy instead of the default RFC 3280-compliant proxy. This type of proxy uses a non-standard method of indicating that the certificate is a proxy and whether it is limited. This might be useful for authenticating with older versions of the Globus Toolkit.</p>
<p><b>-rfc</b></p>
<p>Create an RFC 3820-compliant proxy certificate. This is the default for this version of <b>grid-proxy-init</b>.</p> <h2>EXAMPLES</h2>
<p>To create a proxy with the default lifetime and format, run the <b>grid-proxy-init</b> program with no arguments. For example:</p>
 <pre>% grid-proxy-init
Your identity: /DC=org/DC=example/CN=Joe User
Enter GRID pass phrase for this identity: XXXXXXX
Creating proxy .................................. Done
Your proxy is valid until: Thu Mar 18 03:48:05 2010</pre> <p>To create a stronger proxy that lasts for only 8 hours, use the <i>-hours</i> and <i>-bits</i> command-line options to <b>grid-proxy-init</b>. For example:</p>
 <pre>% grid-proxy-init -hours 8 -bits 4096
Your identity: /DC=org/DC=example/CN=Joe User
Enter GRID pass phrase for this identity: XXXXXXX
Creating proxy .................................. Done
Your proxy is valid until: Thu Mar 17 23:48:05 2010</pre> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect the execution of <b>grid-proxy-init</b>:</p>
<p><b>X509_USER_CERT</b></p>
<p>Path to the certificate to use as issuer of the new proxy.</p>
<p><b>X509_USER_KEY</b></p>
<p>Path to the key to use to sign the new proxy.</p>
<p><b>X509_CERT_DIR</b></p>
<p>Path to the directory containing trusted certificates and signing policies.</p> <h2>FILES</h2>
<p>The following files affect the execution of <b>grid-proxy-init</b>:</p>
<p><b>$HOME/.globus/usercert.pem</b></p>
<p>Default path to the certificate to use as issuer of the new proxy.</p>
<p><b>$HOME/.globus/userkey.pem</b></p>
<p>Default path to the key to use to sign the new proxy.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-grid-proxy-destroy/">grid-proxy-destroy</a>(1), <a href="/docs/linux/man/1-grid-proxy-info/">grid-proxy-info</a>(1)</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2014 University of Chicago</p>
