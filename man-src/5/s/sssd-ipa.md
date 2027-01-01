---
title: "sssd-ipa(5)"
name: "sssd-ipa"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sssd-ipa/"
description: "sssd-ipa – SSSD IPA provider"
---

<p>sssd-ipa – SSSD IPA provider</p> <h2>DESCRIPTION</h2>
<p>This manual page describes the configuration of the IPA provider for <b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8). For a detailed syntax reference, refer to the “FILE FORMAT” section of the <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5) manual page.</p>
<p>The IPA provider is a back end used to connect to an IPA server. (Refer to the freeipa.org web site for information about IPA servers.) This provider requires that the machine be joined to the IPA domain; configuration is almost entirely self-discovered and obtained directly from the server.</p>
<p>The IPA provider enables SSSD to use the <b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5) identity provider and the <b><a href="/docs/linux/man/5-sssd-krb5/">sssd-krb5</a></b>(5) authentication provider with optimizations for IPA environments. The IPA provider accepts the same options used by the sssd-ldap and sssd-krb5 providers with some exceptions. However, it is neither necessary nor recommended to set these options.</p>
<p>The IPA provider primarily copies the traditional ldap and krb5 provider default options with some exceptions, the differences are listed in the “MODIFIED DEFAULT OPTIONS” section.</p>
<p>As an access provider, the IPA provider has a minimal configuration (see “ipa_access_order”) as it mainly uses HBAC (host-based access control) rules. Please refer to freeipa.org for more information about HBAC.</p>
<p>If “auth_provider=ipa” or “access_provider=ipa” is configured in sssd.conf then the id_provider must also be set to “ipa”.</p>
<p>The IPA provider will use the PAC responder if the Kerberos tickets of users from trusted realms contain a PAC. To make configuration easier the PAC responder is started automatically if the IPA ID provider is configured.</p> <h2>CONFIGURATION OPTIONS</h2>
<p>Refer to the section “DOMAIN SECTIONS” of the <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5) manual page for details on the configuration of an SSSD domain.</p>
<p>ipa_domain (string)</p>
<p>Specifies the name of the IPA domain. This is optional. If not provided, the configuration domain name is used.</p>
<p>ipa_server, ipa_backup_server (string)</p>
<p>The comma-separated list of IP addresses or hostnames of the IPA servers to which SSSD should connect in the order of preference. For more information on failover and server redundancy, see the “FAILOVER” section. This is optional if autodiscovery is enabled. For more information on service discovery, refer to the “SERVICE DISCOVERY” section.</p>
<p>ipa_hostname (string)</p>
<p>Optional. May be set on machines where the <a href="/docs/linux/man/5-hostname/">hostname</a>(5) does not reflect the fully qualified name used in the IPA domain to identify this host. The hostname must be fully qualified.</p>
<p>dyndns_update (boolean)</p>
<p>Optional. This option tells SSSD to automatically update the DNS server built into FreeIPA with the IP address of this client. The update is secured using GSS-TSIG. The IP address of the IPA LDAP connection is used for the updates, if it is not otherwise specified by using the “dyndns_iface” option.</p><p>NOTE: On older systems (such as RHEL 5), for this behavior to work reliably, the default Kerberos realm must be set properly in /etc/krb5.conf</p>
<p>Default: false</p> <p>dyndns_ttl (integer)</p>
<p>The TTL to apply to the client DNS record when updating it. If dyndns_update is false this has no effect. This will override the TTL serverside if set by an administrator.</p><p>Default: 1200 (seconds)</p> <p>dyndns_iface (string)</p>
<p>Optional. Applicable only when dyndns_update is true. Choose the interface or a list of interfaces whose IP addresses should be used for dynamic DNS updates. The name of interface can be a wildcard pattern prefixed with <i>!</i> for interface excluding. First match stops the evaluation. For example list <i>!eth1, *</i> instruct SSSD to use all interfaces except <i>eth1</i>. See <i>man 7 glob</i> for details about patterns.</p><p>Default: Use the IP addresses of the interface which is used for IPA LDAP connection</p>
<p>Example: dyndns_iface = em[12], !vnet1, vnet*</p> <p>dyndns_address (string)</p>
<p>Optional. Applicable only when <i>dyndns_update</i> is true. A list of IP addresses or IP networks to be used for dynamic DNS updates. Network addresses must be in CIDR format. An entry can be prefixed with <i>!</i> to indicate exclusion. The <i>best match</i> is used to determine whether an address is included or excluded (i.e., a longer prefix takes precedence).</p><p>Default: No filtering of IP addresses.</p>
<p>Example: dyndns_address = 10.0.0.0/16, !10.0.1.0/24</p> <p>dyndns_auth (string)</p>
<p>Whether the nsupdate utility should use GSS-TSIG authentication for secure updates with the DNS server, insecure updates can be sent by setting this option to 'none'.</p><p>Default: GSS-TSIG</p> <p>dyndns_auth_ptr (string)</p>
<p>Whether the nsupdate utility should use GSS-TSIG authentication for secure PTR updates with the DNS server, insecure updates can be sent by setting this option to 'none'.</p><p>Default: Same as dyndns_auth</p> <p>dyndns_refresh_interval (integer)</p>
<p>How often should the back end perform periodic DNS update in addition to the automatic update performed when the back end goes online. This option is optional and applicable only when dyndns_update is true.</p><p>Default: 0 (disabled)</p> <p>dyndns_update_ptr (bool)</p>
<p>Whether the PTR record should also be explicitly updated when updating the client's DNS records. Applicable only when dyndns_update is true.</p><p>This option should be False in most IPA deployments as the IPA server generates the PTR records automatically when forward records are changed.</p>
<p>Note that <i>dyndns_update_per_family</i> parameter does not apply for PTR record updates. Those updates are always sent separately.</p>
<p>Default: False (disabled)</p> <p>dyndns_force_tcp (bool)</p>
<p>Whether the nsupdate utility should default to using TCP for communicating with the DNS server.</p><p>Default: False (let nsupdate choose the protocol)</p> <p>dyndns_server (string)</p>
<p>The DNS server to use when performing a DNS update. In most setups, it's recommended to leave this option unset.</p><p>Setting this option makes sense for environments where the DNS server is different from the identity server or when we use encrypted DNS.</p>
<p>The parameter can be a simple string containing DNS name or IP address. It can also be an URI. The URI can look like <i>dns://servername/</i> or <i>dns+tls://1.2.3.4:853#servername/</i>.</p>
<p>The second example enables DNS-over-TLS protocol for DNS updates. The nsupdate utility must support DoT - check the <i>man nsupdate</i> before enabling it in SSSD.</p>
<p>Please note that this option will be only used in fallback attempt when previous attempt using autodetected settings failed or when DNS-over-TLS is enabled.</p>
<p>Default: None (let nsupdate choose the server)</p> <p>dyndns_update_per_family (boolean)</p>
<p>DNS update is by default performed in two steps - IPv4 update and then IPv6 update. In some cases it might be desirable to perform IPv4 and IPv6 update in single step.</p><p>Default: true</p> <p>dyndns_dot_cacert (string)</p>
<p>This option specifies the file of the certificate authorities certificates (in PEM format) in order to verify the remote server TLS certificate when using DoT.</p><p>Default: None (use global certificate store)</p> <p>dyndns_dot_cert (string)</p>
<p>This option sets the certificate(s) file for authentication for the DoT transport to the remote server. The certificate chain file is expected to be in PEM format.</p><p>The <i>dyndns_dot_cert</i> and <i>dyndns_dot_key</i> options must be both set to achieve mutual TLS authentication.</p>
<p>Default: None (Do not use TLS authentication)</p> <p>dyndns_dot_key (string)</p>
<p>This option sets the key file for authenticated encryption for the DoT transport to the remote server. The private key file is expected to be in PEM format.</p><p>Default: None (Do not use TLS authentication)</p> <p>ipa_access_order (string)</p>
<p>Comma separated list of access control options. Allowed values are:</p><p><i>expire</i>: use IPA's account expiration policy.</p>
<p><i>pwd_expire_policy_reject, pwd_expire_policy_warn, pwd_expire_policy_renew: </i> These options are useful if users are interested in being warned that password is about to expire and authentication is based on using a different method than passwords - for example SSH keys.</p>
<p>The difference between these options is the action taken if user password is expired:</p>

<p>•pwd_expire_policy_reject - user is denied to log in,</p>

<p>•pwd_expire_policy_warn - user is still able to log in,</p>

<p>•pwd_expire_policy_renew - user is prompted to change their password immediately.</p>
<p>Please note that 'access_provider = ipa' must be set for this feature to work.</p> <p>ipa_deskprofile_search_base (string)</p>
<p>Optional. Use the given string as search base for Desktop Profile related objects.</p><p>Default: Use base DN</p> <p>ipa_subid_ranges_search_base (string)</p>
<p>Deprecated. Use ldap_subid_ranges_search_base instead.</p>
<p>ipa_hbac_search_base (string)</p>
<p>Optional. Use the given string as search base for HBAC related objects.</p><p>Default: Use base DN</p> <p>ipa_host_search_base (string)</p>
<p>Deprecated. Use ldap_host_search_base instead.</p>
<p>ipa_selinux_search_base (string)</p>
<p>Optional. Use the given string as search base for SELinux user maps.</p><p>See “ldap_search_base” for information about configuring multiple search bases.</p>
<p>Default: the value of <i>ldap_search_base</i></p> <p>ipa_subdomains_search_base (string)</p>
<p>Optional. Use the given string as search base for trusted domains.</p><p>See “ldap_search_base” for information about configuring multiple search bases.</p>
<p>Default: the value of <i>cn=trusts,%basedn</i></p> <p>ipa_master_domain_search_base (string)</p>
<p>Optional. Use the given string as search base for master domain object.</p><p>See “ldap_search_base” for information about configuring multiple search bases.</p>
<p>Default: the value of <i>cn=ad,cn=etc,%basedn</i></p> <p>ipa_views_search_base (string)</p>
<p>Optional. Use the given string as search base for views containers.</p><p>See “ldap_search_base” for information about configuring multiple search bases.</p>
<p>Default: the value of <i>cn=views,cn=accounts,%basedn</i></p> <p>krb5_realm (string)</p>
<p>The name of the Kerberos realm. This is optional and defaults to the value of “ipa_domain”.</p><p>The name of the Kerberos realm has a special meaning in IPA - it is converted into the base DN to use for performing LDAP operations.</p> <p>krb5_confd_path (string)</p>
<p>Absolute path of a directory where SSSD should place Kerberos configuration snippets.</p><p>To disable the creation of the configuration snippets set the parameter to 'none'.</p>
<p>Default: not set (krb5.include.d subdirectory of SSSD's pubconf directory)</p> <p>ipa_deskprofile_refresh (integer)</p>
<p>The amount of time between lookups of the Desktop Profile rules against the IPA server. This will reduce the latency and load on the IPA server if there are many desktop profiles requests made in a short period.</p><p>Default: 5 (seconds)</p> <p>ipa_deskprofile_request_interval (integer)</p>
<p>The amount of time between lookups of the Desktop Profile rules against the IPA server in case the last request did not return any rule.</p><p>Default: 60 (minutes)</p> <p>ipa_hbac_refresh (integer)</p>
<p>The amount of time between lookups of the HBAC rules against the IPA server. This will reduce the latency and load on the IPA server if there are many access-control requests made in a short period.</p><p>Default: 5 (seconds)</p> <p>ipa_hbac_selinux (integer)</p>
<p>The amount of time between lookups of the SELinux maps against the IPA server. This will reduce the latency and load on the IPA server if there are many user login requests made in a short period.</p><p>Default: 5 (seconds)</p> <p>ipa_server_mode (boolean)</p>
<p>This option will be set by the IPA installer (ipa-server-install) automatically and denotes if SSSD is running on an IPA server or not.</p><p>On an IPA server SSSD will lookup users and groups from trusted domains directly while on a client it will ask an IPA server.</p>
<p>NOTE: There are currently some assumptions that must be met when SSSD is running on an IPA server.</p>

<p>•The “ipa_server” option must be configured to point to the IPA server itself. This is already the default set by the IPA installer, so no manual change is required.</p>

<p>•The “full_name_format” option must not be tweaked to only print short names for users from trusted domains.</p>
<p>Default: false</p> <p>ipa_automount_location (string)</p>
<p>The automounter location this IPA client will be using</p><p>Default: The location named &quot;default&quot;</p>
<p>Please note that the automounter only reads the master map on startup, so if any autofs-related changes are made to the sssd.conf, you typically also need to restart the automounter daemon after restarting the SSSD.</p> <h3>VIEWS AND OVERRIDES</h3>
<p>SSSD can handle views and overrides which are offered by FreeIPA 4.1 and later version. Since all paths and objectclasses are fixed on the server side there is basically no need to configure anything. For completeness the related options are listed here with their default values.</p>
<p>ipa_view_class (string)</p>
<p>Objectclass of the view container.</p><p>Default: nsContainer</p> <p>ipa_view_name (string)</p>
<p>Name of the attribute holding the name of the view.</p><p>Default: cn</p> <p>ipa_override_object_class (string)</p>
<p>Objectclass of the override objects.</p><p>Default: ipaOverrideAnchor</p> <p>ipa_anchor_uuid (string)</p>
<p>Name of the attribute containing the reference to the original object in a remote domain.</p><p>Default: ipaAnchorUUID</p> <p>ipa_user_override_object_class (string)</p>
<p>Name of the objectclass for user overrides. It is used to determine if the found override object is related to a user or a group.</p><p>User overrides can contain attributes given by</p>

<p>•ldap_user_name</p>

<p>•ldap_user_uid_number</p>

<p>•ldap_user_gid_number</p>

<p>•ldap_user_gecos</p>

<p>•ldap_user_home_directory</p>

<p>•ldap_user_shell</p>

<p>•ldap_user_ssh_public_key</p>
<p>Default: ipaUserOverride</p> <p>ipa_group_override_object_class (string)</p>
<p>Name of the objectclass for group overrides. It is used to determine if the found override object is related to a user or a group.</p><p>Group overrides can contain attributes given by</p>

<p>•ldap_group_name</p>

<p>•ldap_group_gid_number</p>
<p>Default: ipaGroupOverride</p> <h2>MODIFIED DEFAULT OPTIONS</h2>
<p>Certain option defaults do not match their respective backend provider defaults, these option names and IPA provider-specific defaults are listed below:</p> <h3>KRB5 Provider</h3>
<p>•krb5_validate = true</p>

<p>•krb5_use_fast = try</p>

<p>•krb5_canonicalize = true</p> <h3>LDAP Provider - General</h3>
<p>•ldap_schema = ipa_v1</p>

<p>•ldap_force_upper_case_realm = true</p>

<p>•ldap_sasl_mech = GSSAPI</p>

<p>•ldap_sasl_minssf = 56</p>

<p>•ldap_account_expire_policy = ipa</p>

<p>•ldap_use_tokengroups = true</p> <h3>LDAP Provider - User options</h3>
<p>•ldap_user_member_of = memberOf</p>

<p>•ldap_user_uuid = ipaUniqueID</p>

<p>•ldap_user_ssh_public_key = ipaSshPubKey</p>

<p>•ldap_user_auth_type = ipaUserAuthType</p> <h3>LDAP Provider - Group options</h3>
<p>•ldap_group_object_class = ipaUserGroup</p>

<p>•ldap_group_object_class_alt = posixGroup</p>

<p>•ldap_group_member = member</p>

<p>•ldap_group_uuid = ipaUniqueID</p>

<p>•ldap_group_objectsid = ipaNTSecurityIdentifier</p>

<p>•ldap_group_external_member = ipaExternalMember</p> <h2>SUBDOMAINS PROVIDER</h2>
<p>The IPA subdomains provider behaves slightly differently if it is configured explicitly or implicitly.</p>
<p>If the option 'subdomains_provider = ipa' is found in the domain section of sssd.conf, the IPA subdomains provider is configured explicitly, and all subdomain requests are sent to the IPA server if necessary.</p>
<p>If the option 'subdomains_provider' is not set in the domain section of sssd.conf but there is the option 'id_provider = ipa', the IPA subdomains provider is configured implicitly. In this case, if a subdomain request fails and indicates that the server does not support subdomains, i.e. is not configured for trusts, the IPA subdomains provider is disabled. After an hour or after the IPA provider goes online, the subdomains provider is enabled again.</p> <h2>TRUSTED DOMAINS CONFIGURATION</h2>
<p>Some configuration options can also be set for a trusted domain. A trusted domain configuration can be set using the trusted domain subsection as shown in the example below. Alternatively, the “subdomain_inherit” option can be used in the parent domain.</p>
 <pre>[domain/ipa.domain.com/ad.domain.com]
ad_server = dc.ad.domain.com</pre> <p>For more details, see the <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5) manual page.</p>
<p>Different configuration options are tunable for a trusted domain depending on whether you are configuring SSSD on an IPA server or an IPA client.</p> <h3>OPTIONS TUNABLE ON IPA MASTERS</h3>
<p>The following options can be set in a subdomain section on an IPA master:</p>

<p>•ad_server</p>

<p>•ad_backup_server</p>

<p>•ad_site</p>

<p>•ipa_server</p>

<p>•ipa_backup_server</p>

<p>•ldap_search_base</p>

<p>•ldap_user_search_base</p>

<p>•ldap_group_search_base</p>

<p>•use_fully_qualified_names</p>
<p>Options prefixed with 'ad_' or 'ipa_' only apply to their respective subdomain type.</p> <h3>OPTIONS TUNABLE ON IPA CLIENTS</h3>
<p>The following options can be set in an AD subdomain section on an IPA client:</p>

<p>•ad_server</p>

<p>•ad_site</p>
<p>Note that if both options are set, only “ad_server” is evaluated.</p>
<p>Since any request for a user or a group identity from a trusted domain triggered from an IPA client is resolved by the IPA server, the “ad_server” and “ad_site” options only affect which AD DC will the authentication be performed against. In particular, the addresses resolved from these lists will be written to “kdcinfo” files read by the Kerberos locator plugin. Please refer to the <b><a href="/docs/linux/man/8-sssd_krb5_locator_plugin/">sssd_krb5_locator_plugin</a></b>(8) manual page for more details on the Kerberos locator plugin.</p> <h2>FAILOVER</h2>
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
<p>The following example assumes that SSSD is correctly configured and example.com is one of the domains in the <i>[sssd]</i> section. This examples shows only the ipa provider-specific options.</p>
 <pre>[domain/example.com]
id_provider = ipa
ipa_server = ipaserver.example.com
ipa_hostname = myhost.example.com</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8), <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5), <b>sssd-ldap-attributes</b>(5), <b><a href="/docs/linux/man/5-sssd-krb5/">sssd-krb5</a></b>(5), <b><a href="/docs/linux/man/5-sssd-simple/">sssd-simple</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ipa/">sssd-ipa</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ad/">sssd-ad</a></b>(5), <b>sssd-idp</b>(5), <b><a href="/docs/linux/man/5-sssd-sudo/">sssd-sudo</a></b>(5), <b>sssd-session-recording</b>(5), <b><a href="/docs/linux/man/8-sss_cache/">sss_cache</a></b>(8), <b><a href="/docs/linux/man/8-sss_debuglevel/">sss_debuglevel</a></b>(8), <b><a href="/docs/linux/man/8-sss_obfuscate/">sss_obfuscate</a></b>(8), <b><a href="/docs/linux/man/8-sss_seed/">sss_seed</a></b>(8), <b><a href="/docs/linux/man/8-sssd_krb5_locator_plugin/">sssd_krb5_locator_plugin</a></b>(8), <b><a href="/docs/linux/man/1-sss_ssh_authorizedkeys/">sss_ssh_authorizedkeys</a></b>(1), <b>sss_ssh_knownhosts</b>(1), <b><a href="/docs/linux/man/5-sssd-ifp/">sssd-ifp</a></b>(5), <b><a href="/docs/linux/man/8-pam_sss/">pam_sss</a></b>(8). <b><a href="/docs/linux/man/5-sss_rpcidmapd/">sss_rpcidmapd</a></b>(5) <b>sssd-systemtap</b>(5)</p> <h2>AUTHORS</h2>
<p><b>The SSSD upstream - https://github.com/SSSD/sssd/</b></p>
