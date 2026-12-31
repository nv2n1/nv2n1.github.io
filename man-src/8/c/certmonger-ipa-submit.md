---
title: "certmonger-ipa-submit(8)"
name: "certmonger-ipa-submit"
section: "8"
letter: "c"
url: "/docs/linux/man/8-certmonger-ipa-submit/"
description: "ipa-submit"
---

<p>ipa-submit</p>
 <h2>SYNOPSIS</h2>
<pre><code>ipa-submit [-h serverHost] [-H serverURL] [-d domain] [-L ldapurl] [-b basedn] [-c cafile] [-C capath] [[-K] | [-t keytab] [-k submitterPrincipal]] [-u UID] [-W PASSWORD] [-w FILE] [-P principalOfRequest] [-T profile] [-X issuer] [csrfile]</code></pre><h2>DESCRIPTION</h2>
<p><i>ipa-submit</i> is the helper which <i>certmonger</i> uses to make requests to IPA-based CAs. It is not normally run interactively, but it can be for troubleshooting purposes. The signing request which is to be submitted should either be in a file whose name is given as an argument, or fed into <i>ipa-submit</i> via stdin.</p>
<p><b>certmonger</b> supports retrieving trusted certificates from IPA CAs. See <b><a href="/docs/linux/man/1-getcert-request/">getcert-request</a></b>(1) and <b><a href="/docs/linux/man/1-getcert-resubmit/">getcert-resubmit</a></b>(1) for information about specifying where those certificates should be stored on the local system. Trusted certificates are retrieved from the <b>caCertificate</b> attribute of entries present at and below <i>cn=cacert,cn=ipa,cn=etc,</i>$BASE in the IPA LDAP server's directory tree, where $BASE defaults to the value of the <b>basedn</b> setting in <b>/etc/ipa/default.conf</b>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-P</b> <i>PRINCIPAL</i>, <b>--principal-of-request</b>=<i>PRINCIPAL</i></dt> 
<dd>Identifies the principal name of the service for which the certificate is being issued. This setting is required by IPA and must always be specified.</dd> 
<dt><b>-X</b> <i>NAME</i>, <b>--issuer</b><b>=</b><i>NAME</i></dt> 
<dd>Requests that the certificate be processed by the specified certificate issuer. By default, if this flag is not specified, and the <b>CERTMONGER_CA_ISSUER</b> variable is set in the environment, then the value of the environment variable will be used. This setting is optional, and if a server returns error 3005, indicating that it does not understand multiple profiles, the request will be re-submitted without specifying an issuer name.</dd> 
<dt><b>-T</b> <i>NAME</i>, <b>--profile</b>=<i>NAME</i></dt> 
<dd>Requests that the certificate be processed using the specified certificate profile. By default, if this flag is not specified, and the <b>CERTMONGER_CA_PROFILE</b> variable is set in the environment, then the value of the environment variable will be used. This setting is optional, and if a server returns error 3005, indicating that it does not understand multiple profiles, the request will be re-submitted without specifying a profile.</dd> 
<dt><b>-h</b> <i>HOSTNAME</i>, <b>--host</b>=<i>HOSTNAME</i></dt> 
<dd>Submit the request to the IPA server running on the named host. The default is to read the location of the host from <b>/etc/ipa/default.conf</b>. If no server is configured, or the configured server cannot be reached, the client will attempt to use DNS discovery to locate LDAP servers for the IPA domain. If servers are found, they will be searched for entries pointing to IPA masters running the &quot;CA&quot; service, and the client will attempt to contact each of those in turn.</dd> 
<dt><b>-H</b> <i>URL</i>, <b>--xmlrpc-url</b>=<i>URL</i></dt> 
<dd>Submit the request to the IPA server at the specified location. The default is to read the location of the host from <b>/etc/ipa/default.conf</b>. If no server is configured, or the configured server cannot be reached, the client will attempt to use DNS discovery to locate LDAP servers for the IPA domain. If servers are found, they will be searched for entries pointing to IPA masters running the &quot;CA&quot; service, and the client will attempt to contact each of those in turn.</dd> 
<dt><b>-L</b> <i>URL</i>, <b>--ldap-url</b>=<i>URL</i></dt> 
<dd>Provide the IPA LDAP service location rather than using DNS discovery. The default is to read the location of the host from <b>/etc/ipa/default.conf</b> and use DNS discovery to find the set of _ldap._tcp.DOMAIN values and pick one for use.</dd> 
<dt><b>-d</b> <i>DOMAIN</i>, <b>--domain</b>=<i>DOMAIN</i></dt> 
<dd>Use this domain when doing DNS discovery to locate LDAP servers for the IPA installation. The default is to read the location of the host from <b>/etc/ipa/default.conf</b>.</dd> 
<dt><b>-b</b> <i>BASEDN</i>, <b>--basedn</b>=<i>BASEDN</i></dt> 
<dd>Use this basedn to search for an IPA installation in LDAP. The default is to read the location of the host from <b>/etc/ipa/default.conf</b>.</dd> 
<dt><b>-c</b> <i>FILE</i>, <b>--cafile</b>=<i>FILE</i></dt> 
<dd>The server's certificate was issued by the CA whose certificate is in the named file. The default value is <i>/etc/ipa/ca.crt</i>.</dd> 
<dt><b>-C</b> <i>PATH</i>, <b>--capath</b>=<i>DIR</i></dt> 
<dd>Trust the server if its certificate was issued by a CA whose certificate is in a file in the named directory. There is no default for this option, and it is not expected to be necessary.</dd> 
<dt><b>-t</b> <i>KEYTAB</i>, <b>--keytab</b>=<i>KEYTAB</i></dt> 
<dd>Authenticate to the IPA server using Kerberos with credentials derived from keys stored in the named keytab. The default value can vary, but it is usually <i>/etc/krb5.keytab</i>. This option conflicts with the <b>-K</b>, <b>-u</b>, <b>-W</b>, and <b>-w</b> options.</dd> 
<dt><b>-k</b> <i>PRINCIPAL</i>, <b>--submitter-principal</b>=<i>PRINCIPAL</i></dt> 
<dd>Authenticate to the IPA server using Kerberos with credentials derived from keys stored in the named keytab for this principal name. The default value is the <b>host</b> service for the local host in the local realm. This option conflicts with the <b>-K</b>, <b>-u</b>, <b>-W</b>, and <b>-w</b> options.</dd> 
<dt><b>-K</b>, <b>--use-ccache-creds</b></dt> 
<dd>Authenticate to the IPA server using Kerberos with credentials derived from the default credential cache rather than a keytab. This option conflicts with the <b>-k</b>, <b>-u</b>, <b>-W</b>, and <b>-w</b> options.</dd> 
<dt><b>-u</b> <i>USERNAME</i>, <b>--uid</b>=<i>USERNAME</i></dt> 
<dd>Authenticate to the IPA server using a user name and password, using the specified value as the user name. This option conflicts with the <b>-k</b>, <b>-K</b>, and <b>-t</b> options.</dd> 
<dt><b>-W</b> <i>PASSWORD</i>, <b>--pwd</b>=<i>PASSWORD</i></dt> 
<dd>Authenticate to the IPA server using a user name and password, using the specified value as the password. This option conflicts with the <b>-k</b>, <b>-K</b>, <b>-t</b>, and <b>-w</b> options.</dd> 
<dt><b>-w</b> <i>FILE</i>, <b>--pwdfile</b>=<i>FILE</i></dt> 
<dd>Authenticate to the IPA server using a user name and password, reading the password from the specified file. This option conflicts with the <b>-k</b>, <b>-K</b>, <b>-t</b>, and <b>-W</b> options.  </dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>if the certificate was issued. The certificate will be printed.</dd> 
<dt>1</dt> 
<dd>if the CA is still thinking. A cookie value will be printed.</dd> 
<dt>2</dt> 
<dd>if the CA rejected the request. An error message may be printed.</dd> 
<dt>3</dt> 
<dd>if the CA was unreachable. An error message may be printed.</dd> 
<dt>4</dt> 
<dd>if critical configuration information is missing. An error message may be printed.</dd> 
<dt>17</dt> 
<dd>if the CA indicates that the client needs to attempt enrollment using a new key pair.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/ipa/default.conf</i></dt> 
<dd>is the IPA client configuration file. This file is consulted to determine the URL for the IPA server's XML-RPC interface.  </dd>
</dl> <h2>BUGS</h2>
<p>Please file tickets for any that you find at https://fedorahosted.org/certmonger/</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-certmonger/">certmonger</a></b>(8) <b><a href="/docs/linux/man/1-getcert/">getcert</a></b>(1) <b><a href="/docs/linux/man/1-getcert-add-ca/">getcert-add-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-add-scep-ca/">getcert-add-scep-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list-cas/">getcert-list-cas</a></b>(1) <b><a href="/docs/linux/man/1-getcert-list/">getcert-list</a></b>(1) <b><a href="/docs/linux/man/1-getcert-modify-ca/">getcert-modify-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh-ca/">getcert-refresh-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-refresh/">getcert-refresh</a></b>(1) <b>getcert-rekey</b>(1) <b><a href="/docs/linux/man/1-getcert-remove-ca/">getcert-remove-ca</a></b>(1) <b><a href="/docs/linux/man/1-getcert-request/">getcert-request</a></b>(1) <b><a href="/docs/linux/man/1-getcert-resubmit/">getcert-resubmit</a></b>(1) <b><a href="/docs/linux/man/1-getcert-start-tracking/">getcert-start-tracking</a></b>(1) <b><a href="/docs/linux/man/1-getcert-status/">getcert-status</a></b>(1) <b><a href="/docs/linux/man/1-getcert-stop-tracking/">getcert-stop-tracking</a></b>(1) <b><a href="/docs/linux/man/8-certmonger-certmaster-submit/">certmonger-certmaster-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-ipa-renew-agent-submit/">certmonger-dogtag-ipa-renew-agent-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-dogtag-submit/">certmonger-dogtag-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-local-submit/">certmonger-local-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger-scep-submit/">certmonger-scep-submit</a></b>(8) <b><a href="/docs/linux/man/8-certmonger_selinux/">certmonger_selinux</a></b>(8)</p>
