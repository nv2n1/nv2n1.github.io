---
title: "pam_sss_gss(8)"
name: "pam_sss_gss"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_sss_gss/"
description: "pam_sss_gss – PAM module for SSSD GSSAPI authentication"
---

<p>pam_sss_gss – PAM module for SSSD GSSAPI authentication</p> <h2>SYNOPSIS</h2>
<pre><code>pam_sss_gss.so [debug]</code></pre><h2>DESCRIPTION</h2>
<p><b>pam_sss_gss.so</b> authenticates user over GSSAPI in cooperation with SSSD.</p>
<p>This module will try to authenticate the user using the GSSAPI hostbased service name host@hostname which translates to host/hostname@REALM Kerberos principal. The <i>REALM</i> part of the Kerberos principal name is derived by Kerberos internal mechanisms and it can be set explicitly in configuration of [domain_realm] section in /etc/krb5.conf.</p>
<p>SSSD is used to provide desired service name and to validate the user's credentials using GSSAPI calls. If the service ticket is already present in the Kerberos credentials cache or if user's ticket granting ticket can be used to get the correct service ticket then the user will be authenticated.</p>
<p>If <b>pam_gssapi_check_upn</b> is True (default) then SSSD requires that the credentials used to obtain the service tickets can be associated with the user. This means that the principal that owns the Kerberos credentials must match with the user principal name as defined in LDAP.</p>
<p>To enable GSSAPI authentication in SSSD, set <b>pam_gssapi_services</b> option in [pam] or domain section of sssd.conf. The service credentials need to be stored in SSSD's keytab (it is already present if you use ipa or ad provider). The keytab location can be set with <b>krb5_keytab</b> option. See <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5) and <b><a href="/docs/linux/man/5-sssd-krb5/">sssd-krb5</a></b>(5) for more details on these options.</p>
<p>Some Kerberos deployments allow to associate authentication indicators with a particular pre-authentication method used to obtain the ticket granting ticket by the user. <b>pam_sss_gss.so</b> allows to enforce presence of authentication indicators in the service tickets before a particular PAM service can be accessed.</p>
<p>If <b>pam_gssapi_indicators_map</b> is set in the [pam] or domain section of sssd.conf, then SSSD will perform a check of the presence of any configured indicators in the service ticket.</p> <h2>OPTIONS</h2>
<p><b>debug</b></p>
<p>Print debugging information.</p> <h2>MODULE TYPES PROVIDED</h2>
<p>Only the <b>auth</b> module type is provided.</p> <h2>RETURN VALUES</h2>
<p>PAM_SUCCESS</p>
<p>The PAM operation finished successfully.</p>
<p>PAM_USER_UNKNOWN</p>
<p>The user is not known to the authentication service or the GSSAPI authentication is not supported.</p>
<p>PAM_AUTH_ERR</p>
<p>Authentication failure.</p>
<p>PAM_AUTHINFO_UNAVAIL</p>
<p>Unable to access the authentication information. This might be due to a network or hardware failure.</p>
<p>PAM_SYSTEM_ERR</p>
<p>A system error occurred. The SSSD log files may contain additional information about the error.</p> <h2>EXAMPLES</h2>
<p>The main use case is to provide password-less authentication in sudo but without the need to disable authentication completely. To achieve this, first enable GSSAPI authentication for sudo in sssd.conf:</p>
 <pre>[domain/MYDOMAIN]
pam_gssapi_services = sudo, sudo-i
        </pre> <p>And then enable the module in desired PAM stack (e.g. /etc/pam.d/sudo and /etc/pam.d/sudo-i).</p>
 <pre>...
auth sufficient pam_sss_gss.so
...
        </pre> <h2>TROUBLESHOOTING</h2>
<p>SSSD logs, pam_sss_gss debug output and syslog may contain helpful information about the error. Here are some common issues:</p>
<p>1. I have KRB5CCNAME environment variable set and the authentication does not work: Depending on your sudo version, it is possible that sudo does not pass this variable to the PAM environment. Try adding KRB5CCNAME to <b>env_keep</b> in /etc/sudoers or in your LDAP sudo rules default options.</p>
<p>2. Authentication does not work and syslog contains &quot;Server not found in Kerberos database&quot;: Kerberos is probably not able to resolve correct realm for the service ticket based on the hostname. Try adding the hostname directly to <b>[domain_realm]</b> in /etc/krb5.conf like so:</p>
<p>3. Authentication does not work and syslog contains &quot;No Kerberos credentials available&quot;: You don't have any credentials that can be used to obtain the required service ticket. Use kinit or authenticate over SSSD to acquire those credentials.</p>
<p>4. Authentication does not work and SSSD sssd-pam log contains &quot;User with UPN [$UPN] was not found.&quot; or &quot;UPN [$UPN] does not match target user [$username].&quot;: You are using credentials that can not be mapped to the user that is being authenticated. Try to use kswitch to select different principal, make sure you authenticated with SSSD or consider disabling <b>pam_gssapi_check_upn</b>.</p>
 <pre>[domain_realm]
.myhostname = MYREALM
        </pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8), <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5), <b>sssd-ldap-attributes</b>(5), <b><a href="/docs/linux/man/5-sssd-krb5/">sssd-krb5</a></b>(5), <b><a href="/docs/linux/man/5-sssd-simple/">sssd-simple</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ipa/">sssd-ipa</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ad/">sssd-ad</a></b>(5), <b>sssd-idp</b>(5), <b><a href="/docs/linux/man/5-sssd-sudo/">sssd-sudo</a></b>(5), <b>sssd-session-recording</b>(5), <b><a href="/docs/linux/man/8-sss_cache/">sss_cache</a></b>(8), <b><a href="/docs/linux/man/8-sss_debuglevel/">sss_debuglevel</a></b>(8), <b><a href="/docs/linux/man/8-sss_obfuscate/">sss_obfuscate</a></b>(8), <b><a href="/docs/linux/man/8-sss_seed/">sss_seed</a></b>(8), <b><a href="/docs/linux/man/8-sssd_krb5_locator_plugin/">sssd_krb5_locator_plugin</a></b>(8), <b><a href="/docs/linux/man/1-sss_ssh_authorizedkeys/">sss_ssh_authorizedkeys</a></b>(1), <b><a href="/docs/linux/man/1-sss_ssh_knownhosts/">sss_ssh_knownhosts</a></b>(1), <b><a href="/docs/linux/man/5-sssd-ifp/">sssd-ifp</a></b>(5), <b><a href="/docs/linux/man/8-pam_sss/">pam_sss</a></b>(8). <b><a href="/docs/linux/man/5-sss_rpcidmapd/">sss_rpcidmapd</a></b>(5) <b>sssd-systemtap</b>(5)</p> <h2>AUTHORS</h2>
<p><b>The SSSD upstream - https://github.com/SSSD/sssd/</b></p>
