---
title: "sssd-krb5(5)"
name: "sssd-krb5"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sssd-krb5/"
description: "sssd-krb5 – SSSD Kerberos provider"
---

<p>sssd-krb5 – SSSD Kerberos provider</p> <h2>DESCRIPTION</h2>
<p>This manual page describes the configuration of the Kerberos 5 authentication backend for <b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8). For a detailed syntax reference, please refer to the “FILE FORMAT” section of the <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5) manual page.</p>
<p>The Kerberos 5 authentication backend contains auth and chpass providers. It must be paired with an identity provider in order to function properly (for example, id_provider = ldap). Some information required by the Kerberos 5 authentication backend must be provided by the identity provider, such as the user's Kerberos Principal Name (UPN). The configuration of the identity provider should have an entry to specify the UPN. Please refer to the man page for the applicable identity provider for details on how to configure this.</p>
<p>This backend also provides access control based on the .k5login file in the home directory of the user. See <b><a href="/docs/linux/man/5-k5login/">k5login</a></b>(5) for more details. Please note that an empty .k5login file will deny all access to this user. To activate this feature, use 'access_provider = krb5' in your SSSD configuration.</p>
<p>In the case where the UPN is not available in the identity backend, <b>sssd</b> will construct a UPN using the format <i>username</i>@<i>krb5_realm</i>.</p> <h2>CONFIGURATION OPTIONS</h2>
<p>If the auth-module krb5 is used in an SSSD domain, the following options must be used. See the <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5) manual page, section “DOMAIN SECTIONS”, for details on the configuration of an SSSD domain.</p>
<p>krb5_server, krb5_backup_server (string)</p>
<p>Specifies the comma-separated list of IP addresses or hostnames of the Kerberos servers to which SSSD should connect, in the order of preference. For more information on failover and server redundancy, see the “FAILOVER” section. An optional port number (preceded by a colon) may be appended to the addresses or hostnames. If empty, service discovery is enabled; for more information, refer to the “SERVICE DISCOVERY” section.</p><p>When using service discovery for KDC or kpasswd servers, SSSD first searches for DNS entries that specify _udp as the protocol and falls back to _tcp if none are found.</p>
<p>This option was named “krb5_kdcip” in earlier releases of SSSD. While the legacy name is recognized for the time being, users are advised to migrate their config files to use “krb5_server” instead.</p> <p>krb5_realm (string)</p>
<p>The name of the Kerberos realm. This option is required and must be specified.</p>
<p>krb5_kpasswd, krb5_backup_kpasswd (string)</p>
<p>If the change password service is not running on the KDC, alternative servers can be defined here. An optional port number (preceded by a colon) may be appended to the addresses or hostnames.</p><p>For more information on failover and server redundancy, see the “FAILOVER” section. NOTE: Even if there are no more kpasswd servers to try, the backend is not switched to operate offline if authentication against the KDC is still possible.</p>
<p>Default: Use the KDC</p> <p>krb5_ccachedir (string)</p>
<p>Directory to store credential caches. All the substitution sequences of krb5_ccname_template can be used here, too, except %d and %P. The directory is created as private and owned by the user, with permissions set to 0700.</p><p>Default: /tmp</p> <p>krb5_ccname_template (string)</p>
<p>Location of the user's credential cache. Three credential cache types are currently supported: “FILE”, “DIR” and “KEYRING:persistent”. The cache can be specified either as <i>TYPE:RESIDUAL</i>, or as an absolute path, which implies the “FILE” type. In the template, the following sequences are substituted:</p><p>%u</p>
<p>login name</p>
<p>%U</p>
<p>login UID</p>
<p>%p</p>
<p>principal name</p>
<p>%r</p>
<p>realm name</p>
<p>%h</p>
<p>home directory</p>
<p>%d</p>
<p>value of krb5_ccachedir</p>
<p>%P</p>
<p>the process ID of the SSSD client</p>
<p>%%</p>
<p>a literal '%'</p>
<p>If the template ends with 'XXXXXX' <a href="/docs/linux/man/3-mkstemp/">mkstemp</a>(3) is used to create a unique filename in a safe way.</p>
<p>When using KEYRING types, the only supported mechanism is “KEYRING:persistent:%U”, which uses the Linux kernel keyring to store credentials on a per-UID basis. This is also the recommended choice, as it is the most secure and predictable method.</p>
<p>The default value for the credential cache name is sourced from the profile stored in the system wide krb5.conf configuration file in the [libdefaults] section. The option name is default_ccache_name. See <a href="/docs/linux/man/5-krb5-conf/">krb5.conf</a>(5)'s PARAMETER EXPANSION paragraph for additional information on the expansion format defined by krb5.conf.</p>
<p>NOTE: Please be aware that libkrb5 ccache expansion template from <b><a href="/docs/linux/man/5-krb5-conf/">krb5.conf</a></b>(5) uses different expansion sequences than SSSD.</p>
<p>Default: (from libkrb5)</p> <p>krb5_keytab (string)</p>
<p>The location of the keytab to use when validating credentials obtained from KDCs.</p><p>Default: System keytab, normally /etc/krb5.keytab</p> <p>krb5_store_password_if_offline (boolean)</p>
<p>Store the password of the user if the provider is offline and use it to request a TGT when the provider comes online again.</p><p>NOTE: this feature is only available on Linux. Passwords stored in this way are kept in plaintext in the kernel keyring and are potentially accessible by the root user (with difficulty).</p>
<p>Default: false</p> <p>krb5_use_fast (string)</p>
<p>Enables flexible authentication secure tunneling (FAST) for Kerberos pre-authentication. The following options are supported:</p><p><i>never</i> use FAST. This is equivalent to not setting this option at all.</p>
<p><i>try</i> to use FAST. If the server does not support FAST, continue the authentication without it.</p>
<p><i>demand</i> to use FAST. The authentication fails if the server does not require fast.</p>
<p>Default: not set, i.e. FAST is not used.</p>
<p>NOTE: a keytab or support for anonymous PKINIT is required to use FAST.</p>
<p>NOTE: SSSD supports FAST only with MIT Kerberos version 1.8 and later. If SSSD is used with an older version of MIT Kerberos, using this option is a configuration error.</p> <p>krb5_fast_principal (string)</p>
<p>Specifies the server principal to use for FAST.</p>
<p>krb5_fast_use_anonymous_pkinit (boolean)</p>
<p>If set to true try to use anonymous PKINIT instead of a keytab to get the required credential for FAST. The krb5_fast_principal options is ignored in this case.</p><p>Default: false</p> <p>krb5_use_kdcinfo (boolean)</p>
<p>Specifies if the SSSD should instruct the Kerberos libraries what realm and which KDCs to use. This option is on by default, if you disable it, you need to configure the Kerberos library using the <b><a href="/docs/linux/man/5-krb5-conf/">krb5.conf</a></b>(5) configuration file.</p><p>See the <b><a href="/docs/linux/man/8-sssd_krb5_locator_plugin/">sssd_krb5_locator_plugin</a></b>(8) manual page for more information on the locator plugin.</p>
<p>Default: true</p> <p>krb5_kdcinfo_lookahead (string)</p>
<p>When krb5_use_kdcinfo is set to true, you can limit the amount of servers handed to <b><a href="/docs/linux/man/8-sssd_krb5_locator_plugin/">sssd_krb5_locator_plugin</a></b>(8). This might be helpful when there are too many servers discovered using SRV record.</p><p>The krb5_kdcinfo_lookahead option contains two numbers separated by a colon. The first number represents number of primary servers used and the second number specifies the number of backup servers.</p>
<p>For example <i>10:0</i> means that up to 10 primary servers will be handed to <b><a href="/docs/linux/man/8-sssd_krb5_locator_plugin/">sssd_krb5_locator_plugin</a></b>(8) but no backup servers.</p>
<p>Default: 3:1</p> <p>krb5_use_enterprise_principal (boolean)</p>
<p>Specifies if the user principal should be treated as enterprise principal. See section 5 of RFC 6806 for more details about enterprise principals.</p><p>Default: false (AD provider: true)</p>
<p>The IPA provider will set to option to 'true' if it detects that the server is capable of handling enterprise principals and the option is not set explicitly in the config file.</p> <p>krb5_use_subdomain_realm (boolean)</p>
<p>Specifies to use subdomains realms for the authentication of users from trusted domains. This option can be set to 'true' if enterprise principals are used with upnSuffixes which are not known on the parent domain KDCs. If the option is set to 'true' SSSD will try to send the request directly to a KDC of the trusted domain the user is coming from.</p><p>Default: false</p> <p>krb5_map_user (string)</p>
<p>The list of mappings is given as a comma-separated list of pairs “username:primary” where “username” is a UNIX user name and “primary” is a user part of a kerberos principal. This mapping is used when user is authenticating using “auth_provider = krb5”.</p><p>example:</p>
 <pre>krb5_realm = REALM
krb5_map_user = joe:juser,dick:richard</pre> <p>“joe” and “dick” are UNIX user names and “juser” and “richard” are primaries of kerberos principals. For user “joe” resp. “dick” SSSD will try to kinit as “juser@REALM” resp. “richard@REALM”.</p>
<p>Default: not set</p> <p>krb5_auth_timeout (integer)</p>
<p>Timeout in seconds after an online authentication request or change password request is aborted. If possible, the authentication request is continued offline.</p><p>Default: 6</p> <p>krb5_validate (boolean)</p>
<p>Verify with the help of krb5_keytab that the TGT obtained has not been spoofed. The keytab is checked for entries sequentially, and the first entry with a matching realm is used for validation. If no entry matches the realm, the last entry in the keytab is used. This process can be used to validate environments using cross-realm trust by placing the appropriate keytab entry as the last entry or the only entry in the keytab file.</p><p>Default: false (IPA and AD provider: true)</p>
<p>Please note that the ticket validation is the first step when checking the PAC (see 'pac_check' in the <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5) manual page for details). If ticket validation is disabled the PAC checks will be skipped as well.</p> <p>krb5_renewable_lifetime (string)</p>
<p>Request a renewable ticket with a total lifetime, given as an integer immediately followed by a time unit:</p><p><i>s</i> for seconds</p>
<p><i>m</i> for minutes</p>
<p><i>h</i> for hours</p>
<p><i>d</i> for days.</p>
<p>If there is no unit given, <i>s</i> is assumed.</p>
<p>NOTE: It is not possible to mix units. To set the renewable lifetime to one and a half hours, use '90m' instead of '1h30m'.</p>
<p>Default: not set, i.e. the TGT is not renewable</p> <p>krb5_lifetime (string)</p>
<p>Request ticket with a lifetime, given as an integer immediately followed by a time unit:</p><p><i>s</i> for seconds</p>
<p><i>m</i> for minutes</p>
<p><i>h</i> for hours</p>
<p><i>d</i> for days.</p>
<p>If there is no unit given <i>s</i> is assumed.</p>
<p>NOTE: It is not possible to mix units. To set the lifetime to one and a half hours please use '90m' instead of '1h30m'.</p>
<p>Default: not set, i.e. the default ticket lifetime configured on the KDC.</p> <p>krb5_renew_interval (string)</p>
<p>The time in seconds between two checks if the TGT should be renewed. TGTs are renewed if about half of their lifetime is exceeded, given as an integer immediately followed by a time unit:</p><p><i>s</i> for seconds</p>
<p><i>m</i> for minutes</p>
<p><i>h</i> for hours</p>
<p><i>d</i> for days.</p>
<p>If there is no unit given, <i>s</i> is assumed.</p>
<p>NOTE: It is not possible to mix units. To set the renewable lifetime to one and a half hours, use '90m' instead of '1h30m'.</p>
<p>If this option is not set or is 0 the automatic renewal is disabled.</p>
<p>Default: not set</p> <p>krb5_canonicalize (boolean)</p>
<p>Specifies if the host and user principal should be canonicalized. This feature is available with MIT Kerberos 1.7 and later versions.</p><p>Default: false</p> <h2>FAILOVER</h2>
<p>The failover feature allows back ends to automatically switch to a different server if the current server fails.</p> <h3>Failover Syntax</h3>
<p>The list of servers is given as a comma-separated list; any number of spaces is allowed around the comma. The servers are listed in order of preference. The list can contain any number of servers.</p>
<p>For each failover-enabled config option, two variants exist: <i>primary</i> and <i>backup</i>. The idea is that servers in the primary list are preferred and backup servers are only searched if no primary servers can be reached. If a backup server is selected, a timeout of 31 seconds is set. After this timeout SSSD will periodically try to reconnect to one of the primary servers. If it succeeds, it will replace the current active (backup) server.</p> <h3>The Failover Mechanism</h3>
<p>The failover mechanism distinguishes between a machine and a service. The back end first tries to resolve the hostname of a given machine; if this resolution attempt fails, the machine is considered offline. No further attempts are made to connect to this machine for any other service. If the resolution attempt succeeds, the back end tries to connect to a service on this machine. If the service connection attempt fails, then only this particular service is considered offline and the back end automatically switches over to the next service. The machine is still considered online and might still be tried for another service.</p>
<p>Further connection attempts are made to machines or services marked as offline after a specified period of time; this is currently hard coded to 30 seconds.</p>
<p>If there are no more machines to try, the back end as a whole switches to offline mode, and then attempts to reconnect every 30 seconds.</p> <h3>Failover time outs and tuning</h3>
<p>Resolving a server to connect to can be as simple as running a single DNS query or can involve several steps, such as finding the correct site or trying out multiple host names in case some of the configured servers are not reachable. The more complex scenarios can take some time and SSSD needs to balance between providing enough time to finish the resolution process but on the other hand, not trying for too long before falling back to offline mode. If the SSSD debug logs show that the server resolution is timing out before a live server is contacted, you can consider changing the time outs.</p>
<p>This section lists the available tunables. Please refer to their description in the <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5), manual page.</p>
<p>dns_resolver_server_timeout</p>
<p>Time in milliseconds that sets how long would SSSD talk to a single DNS server before trying next one.</p><p>Default: 1000</p> <p>dns_resolver_op_timeout</p>
<p>Time in seconds to tell how long would SSSD try to resolve single DNS query (e.g. resolution of a hostname or an SRV record) before trying the next hostname or discovery domain.</p><p>Default: 3</p> <p>dns_resolver_timeout</p>
<p>How long would SSSD try to resolve a failover service. This service resolution internally might include several steps, such as resolving DNS SRV queries or locating the site.</p><p>Default: 6</p> <p>For LDAP-based providers, the resolve operation is performed as part of an LDAP connection operation. Therefore, also the “ldap_opt_timeout” timeout should be set to a larger value than “dns_resolver_timeout” which in turn should be set to a larger value than “dns_resolver_op_timeout” which should be larger than “dns_resolver_server_timeout”.</p> <h2>SERVICE DISCOVERY</h2>
<p>The service discovery feature allows back ends to automatically find the appropriate servers to connect to using a special DNS query. This feature is not supported for backup servers.</p> <h3>Configuration</h3>
<p>If no servers are specified, the back end automatically uses service discovery to try to find a server. Optionally, the user may choose to use both fixed server addresses and service discovery by inserting a special keyword, “_srv_”, in the list of servers. The order of preference is maintained. This feature is useful if, for example, the user prefers to use service discovery whenever possible, and fall back to a specific server when no servers can be discovered using DNS.</p> <h3>The domain name</h3>
<p>Please refer to the “dns_discovery_domain” parameter in the <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5) manual page for more details.</p> <h3>The protocol</h3>
<p>The queries usually specify _tcp as the protocol. Exceptions are documented in respective option description.</p> <h3>See Also</h3>
<p>For more information on the service discovery mechanism, refer to RFC 2782.</p> <h2>EXAMPLE</h2>
<p>The following example assumes that SSSD is correctly configured and FOO is one of the domains in the <i>[sssd]</i> section. This example shows only configuration of Kerberos authentication; it does not include any identity provider.</p>
 <pre>[domain/FOO]
auth_provider = krb5
krb5_server = 192.168.1.1
krb5_realm = EXAMPLE.COM</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8), <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5), <b>sssd-ldap-attributes</b>(5), <b><a href="/docs/linux/man/5-sssd-krb5/">sssd-krb5</a></b>(5), <b><a href="/docs/linux/man/5-sssd-simple/">sssd-simple</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ipa/">sssd-ipa</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ad/">sssd-ad</a></b>(5), <b>sssd-idp</b>(5), <b><a href="/docs/linux/man/5-sssd-sudo/">sssd-sudo</a></b>(5), <b>sssd-session-recording</b>(5), <b><a href="/docs/linux/man/8-sss_cache/">sss_cache</a></b>(8), <b><a href="/docs/linux/man/8-sss_debuglevel/">sss_debuglevel</a></b>(8), <b><a href="/docs/linux/man/8-sss_obfuscate/">sss_obfuscate</a></b>(8), <b><a href="/docs/linux/man/8-sss_seed/">sss_seed</a></b>(8), <b><a href="/docs/linux/man/8-sssd_krb5_locator_plugin/">sssd_krb5_locator_plugin</a></b>(8), <b><a href="/docs/linux/man/1-sss_ssh_authorizedkeys/">sss_ssh_authorizedkeys</a></b>(1), <b>sss_ssh_knownhosts</b>(1), <b><a href="/docs/linux/man/5-sssd-ifp/">sssd-ifp</a></b>(5), <b><a href="/docs/linux/man/8-pam_sss/">pam_sss</a></b>(8). <b><a href="/docs/linux/man/5-sss_rpcidmapd/">sss_rpcidmapd</a></b>(5) <b>sssd-systemtap</b>(5)</p> <h2>AUTHORS</h2>
<p><b>The SSSD upstream - https://github.com/SSSD/sssd/</b></p>
