---
title: "sssd-ldap-attributes(5)"
name: "sssd-ldap-attributes"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sssd-ldap-attributes/"
description: "sssd-ldap-attributes – SSSD LDAP Provider: Mapping Attributes"
---

<p>sssd-ldap-attributes – SSSD LDAP Provider: Mapping Attributes</p> <h2>DESCRIPTION</h2>
<p>This manual page describes the mapping attributes of SSSD LDAP provider <b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5). Refer to the <b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5) manual page for full details about SSSD LDAP provider configuration options.</p> <h2>USER ATTRIBUTES</h2>
<p>ldap_user_object_class (string)</p>
<p>The object class of a user entry in LDAP.</p><p>Default: posixAccount</p> <p>ldap_user_name (string)</p>
<p>The LDAP attribute that corresponds to the user's login name.</p><p>Default: uid (rfc2307, rfc2307bis and IPA), sAMAccountName (AD)</p> <p>ldap_user_uid_number (string)</p>
<p>The LDAP attribute that corresponds to the user's id.</p><p>Default: uidNumber</p> <p>ldap_user_gid_number (string)</p>
<p>The LDAP attribute that corresponds to the user's primary group id.</p><p>Default: gidNumber</p> <p>ldap_user_primary_group (string)</p>
<p>Active Directory primary group attribute for ID-mapping. Note that this attribute should only be set manually if you are running the “ldap” provider with ID mapping.</p><p>Default: unset (LDAP), primaryGroupID (AD)</p> <p>ldap_user_gecos (string)</p>
<p>The LDAP attribute that corresponds to the user's gecos field.</p><p>Default: gecos</p> <p>ldap_user_home_directory (string)</p>
<p>The LDAP attribute that contains the name of the user's home directory.</p><p>Default: homeDirectory (LDAP and IPA), unixHomeDirectory (AD)</p> <p>ldap_user_shell (string)</p>
<p>The LDAP attribute that contains the path to the user's default shell.</p><p>Default: loginShell</p> <p>ldap_user_uuid (string)</p>
<p>The LDAP attribute that contains the UUID/GUID of an LDAP user object.</p><p>Default: not set in the general case, objectGUID for AD and ipaUniqueID for IPA</p> <p>ldap_user_objectsid (string)</p>
<p>The LDAP attribute that contains the objectSID of an LDAP user object. This is usually only necessary for ActiveDirectory servers.</p><p>Default: objectSid for ActiveDirectory, not set for other servers.</p> <p>ldap_user_modify_timestamp (string)</p>
<p>The LDAP attribute that contains timestamp of the last modification of the parent object.</p><p>Default: modifyTimestamp</p> <p>ldap_user_shadow_last_change (string)</p>
<p>When using ldap_pwd_policy=shadow, this parameter contains the name of an LDAP attribute corresponding to its <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5) counterpart (date of the last password change).</p><p>Default: shadowLastChange</p> <p>ldap_user_shadow_min (string)</p>
<p>When using ldap_pwd_policy=shadow, this parameter contains the name of an LDAP attribute corresponding to its <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5) counterpart (minimum password age).</p><p>Default: shadowMin</p> <p>ldap_user_shadow_max (string)</p>
<p>When using ldap_pwd_policy=shadow, this parameter contains the name of an LDAP attribute corresponding to its <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5) counterpart (maximum password age).</p><p>Default: shadowMax</p> <p>ldap_user_shadow_warning (string)</p>
<p>When using ldap_pwd_policy=shadow, this parameter contains the name of an LDAP attribute corresponding to its <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5) counterpart (password warning period).</p><p>Default: shadowWarning</p> <p>ldap_user_shadow_inactive (string)</p>
<p>When using ldap_pwd_policy=shadow, this parameter contains the name of an LDAP attribute corresponding to its <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5) counterpart (password inactivity period).</p><p>Default: shadowInactive</p> <p>ldap_user_shadow_expire (string)</p>
<p>When using ldap_pwd_policy=shadow or ldap_account_expire_policy=shadow, this parameter contains the name of an LDAP attribute corresponding to its <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5) counterpart (account expiration date).</p><p>Default: shadowExpire</p> <p>ldap_user_krb_last_pwd_change (string)</p>
<p>When using ldap_pwd_policy=mit_kerberos, this parameter contains the name of an LDAP attribute storing the date and time of last password change in kerberos.</p><p>Default: krbLastPwdChange</p> <p>ldap_user_krb_password_expiration (string)</p>
<p>When using ldap_pwd_policy=mit_kerberos, this parameter contains the name of an LDAP attribute storing the date and time when current password expires.</p><p>Default: krbPasswordExpiration</p> <p>ldap_user_ad_account_expires (string)</p>
<p>When using ldap_account_expire_policy=ad, this parameter contains the name of an LDAP attribute storing the expiration time of the account.</p><p>Default: accountExpires</p> <p>ldap_user_ad_user_account_control (string)</p>
<p>When using ldap_account_expire_policy=ad, this parameter contains the name of an LDAP attribute storing the user account control bit field.</p><p>Default: userAccountControl</p> <p>ldap_ns_account_lock (string)</p>
<p>When using ldap_account_expire_policy=rhds or equivalent, this parameter determines if access is allowed or not.</p><p>Default: nsAccountLock</p> <p>ldap_user_nds_login_disabled (string)</p>
<p>When using ldap_account_expire_policy=nds, this attribute determines if access is allowed or not.</p><p>Default: loginDisabled</p> <p>ldap_user_nds_login_expiration_time (string)</p>
<p>When using ldap_account_expire_policy=nds, this attribute determines until which date access is granted.</p><p>Default: loginDisabled</p> <p>ldap_user_nds_login_allowed_time_map (string)</p>
<p>When using ldap_account_expire_policy=nds, this attribute determines the hours of a day in a week when access is granted.</p><p>Default: loginAllowedTimeMap</p> <p>ldap_user_principal (string)</p>
<p>The LDAP attribute that contains the user's Kerberos User Principal Name (UPN).</p><p>Default: krbPrincipalName</p> <p>ldap_user_extra_attrs (string)</p>
<p>Comma-separated list of LDAP attributes that SSSD would fetch along with the usual set of user attributes.</p><p>The list can either contain LDAP attribute names only, or colon-separated tuples of SSSD cache attribute name and LDAP attribute name. In case only LDAP attribute name is specified, the attribute is saved to the cache verbatim. Using a custom SSSD attribute name might be required by environments that configure several SSSD domains with different LDAP schemas.</p>
<p>Please note that several attribute names are reserved by SSSD, notably the “name” attribute. SSSD would report an error if any of the reserved attribute names is used as an extra attribute name.</p>
<p>Examples:</p>
<p>ldap_user_extra_attrs = telephoneNumber</p>
<p>Save the “telephoneNumber” attribute from LDAP as “telephoneNumber” to the cache.</p>
<p>ldap_user_extra_attrs = phone:telephoneNumber</p>
<p>Save the “telephoneNumber” attribute from LDAP as “phone” to the cache.</p>
<p>Default: not set</p> <p>ldap_user_ssh_public_key (string)</p>
<p>The LDAP attribute that contains the user's SSH public keys.</p><p>Default: sshPublicKey</p> <p>ldap_user_fullname (string)</p>
<p>The LDAP attribute that corresponds to the user's full name.</p><p>Default: cn</p> <p>ldap_user_member_of (string)</p>
<p>The LDAP attribute that lists the user's group memberships.</p><p>Default: memberOf</p> <p>ldap_user_authorized_service (string)</p>
<p>If access_provider=ldap and ldap_access_order=authorized_service, SSSD will use the presence of the authorizedService attribute in the user's LDAP entry to determine access privilege.</p><p>An explicit deny (!svc) is resolved first. Second, SSSD searches for explicit allow (svc) and finally for allow_all (*).</p>
<p>Please note that the ldap_access_order configuration option <i>must</i> include “authorized_service” in order for the ldap_user_authorized_service option to work.</p>
<p>Some distributions (such as Fedora-29+ or RHEL-8) always include the “systemd-user” PAM service as part of the login process. Therefore when using service-based access control, the “systemd-user” service might need to be added to the list of allowed services.</p>
<p>Default: authorizedService</p> <p>ldap_user_authorized_host (string)</p>
<p>If access_provider=ldap and ldap_access_order=host, SSSD will use the presence of the host attribute in the user's LDAP entry to determine access privilege.</p><p>An explicit deny (!host) is resolved first. Second, SSSD searches for explicit allow (host) and finally for allow_all (*).</p>
<p>Please note that the ldap_access_order configuration option <i>must</i> include “host” in order for the ldap_user_authorized_host option to work.</p>
<p>Default: host</p> <p>ldap_user_authorized_rhost (string)</p>
<p>If access_provider=ldap and ldap_access_order=rhost, SSSD will use the presence of the rhost attribute in the user's LDAP entry to determine access privilege. Similarly to host verification process.</p><p>An explicit deny (!rhost) is resolved first. Second, SSSD searches for explicit allow (rhost) and finally for allow_all (*).</p>
<p>Please note that the ldap_access_order configuration option <i>must</i> include “rhost” in order for the ldap_user_authorized_rhost option to work.</p>
<p>Default: rhost</p> <p>ldap_user_certificate (string)</p>
<p>Name of the LDAP attribute containing the X509 certificate of the user.</p><p>Default: userCertificate;binary</p> <p>ldap_user_email (string)</p>
<p>Name of the LDAP attribute containing the email address of the user.</p><p>Note: If an email address of a user conflicts with an email address or fully qualified name of another user, then SSSD will not be able to serve those users properly. This option allows users to login by (1) username, and (2) e-mail address. If for some reason several users need to share the same email address then set this option to a nonexistent attribute name in order to disable user lookup/login by email.</p>
<p>Default: mail</p> <p>ldap_user_passkey (string)</p>
<p>Name of the LDAP attribute containing the passkey mapping data of the user.</p><p>Default: passkey (LDAP), ipaPassKey (IPA), altSecurityIdentities (AD)</p> <h2>GROUP ATTRIBUTES</h2>
<p>ldap_group_object_class (string)</p>
<p>The object class of a group entry in LDAP.</p><p>Default: posixGroup</p> <p>ldap_group_name (string)</p>
<p>The LDAP attribute that corresponds to the group name. In an environment with nested groups, this value must be an LDAP attribute which has a unique name for every group. This requirement includes non-POSIX groups in the tree of nested groups.</p><p>Default: cn (rfc2307, rfc2307bis and IPA), sAMAccountName (AD)</p> <p>ldap_group_gid_number (string)</p>
<p>The LDAP attribute that corresponds to the group's id.</p><p>Default: gidNumber</p> <p>ldap_group_member (string)</p>
<p>The LDAP attribute that contains the names of the group's members.</p><p>Default: memberuid (rfc2307) / member (rfc2307bis)</p> <p>ldap_group_uuid (string)</p>
<p>The LDAP attribute that contains the UUID/GUID of an LDAP group object.</p><p>Default: not set in the general case, objectGUID for AD and ipaUniqueID for IPA</p> <p>ldap_group_objectsid (string)</p>
<p>The LDAP attribute that contains the objectSID of an LDAP group object. This is usually only necessary for ActiveDirectory servers.</p><p>Default: objectSid for ActiveDirectory, not set for other servers.</p> <p>ldap_group_modify_timestamp (string)</p>
<p>The LDAP attribute that contains timestamp of the last modification of the parent object.</p><p>Default: modifyTimestamp</p> <p>ldap_group_type (string)</p>
<p>The LDAP attribute that contains an integer value indicating the type of the group and maybe other flags.</p><p>This attribute is currently only used by the AD provider to determine if a group is a domain local groups and has to be filtered out for trusted domains.</p>
<p>Default: groupType in the AD provider, otherwise not set</p> <p>ldap_group_external_member (string)</p>
<p>The LDAP attribute that references group members that are defined in an external domain. At the moment, only IPA's external members are supported.</p><p>Default: ipaExternalMember in the IPA provider, otherwise unset.</p> <h2>NETGROUP ATTRIBUTES</h2>
<p>ldap_netgroup_object_class (string)</p>
<p>The object class of a netgroup entry in LDAP.</p><p>In IPA provider, ipa_netgroup_object_class should be used instead.</p>
<p>Default: nisNetgroup</p> <p>ldap_netgroup_name (string)</p>
<p>The LDAP attribute that corresponds to the netgroup name.</p><p>In IPA provider, ipa_netgroup_name should be used instead.</p>
<p>Default: cn</p> <p>ldap_netgroup_member (string)</p>
<p>The LDAP attribute that contains the names of the netgroup's members.</p><p>In IPA provider, ipa_netgroup_member should be used instead.</p>
<p>Default: memberNisNetgroup</p> <p>ldap_netgroup_triple (string)</p>
<p>The LDAP attribute that contains the (host, user, domain) netgroup triples.</p><p>This option is not available in IPA provider.</p>
<p>Default: nisNetgroupTriple</p> <p>ldap_netgroup_modify_timestamp (string)</p>
<p>The LDAP attribute that contains timestamp of the last modification of the parent object.</p><p>This option is not available in IPA provider.</p>
<p>Default: modifyTimestamp</p> <h2>HOST ATTRIBUTES</h2>
<p>ldap_host_object_class (string)</p>
<p>The object class of a host entry in LDAP.</p><p>Default: ipService</p> <p>ldap_host_name (string)</p>
<p>The LDAP attribute that corresponds to the host's name.</p><p>Default: cn</p> <p>ldap_host_fqdn (string)</p>
<p>The LDAP attribute that corresponds to the host's fully-qualified domain name.</p><p>Default: fqdn</p> <p>ldap_host_serverhostname (string)</p>
<p>The LDAP attribute that corresponds to the host's name.</p><p>Default: serverHostname</p> <p>ldap_host_member_of (string)</p>
<p>The LDAP attribute that lists the host's group memberships.</p><p>Default: memberOf</p> <p>ldap_host_ssh_public_key (string)</p>
<p>The LDAP attribute that contains the host's SSH public keys.</p><p>Default: sshPublicKey</p> <p>ldap_host_uuid (string)</p>
<p>The LDAP attribute that contains the UUID/GUID of an LDAP host object.</p><p>Default: not set</p> <h2>SERVICE ATTRIBUTES</h2>
<p>ldap_service_object_class (string)</p>
<p>The object class of a service entry in LDAP.</p><p>Default: ipService</p> <p>ldap_service_name (string)</p>
<p>The LDAP attribute that contains the name of service attributes and their aliases.</p><p>Default: cn</p> <p>ldap_service_port (string)</p>
<p>The LDAP attribute that contains the port managed by this service.</p><p>Default: ipServicePort</p> <p>ldap_service_proto (string)</p>
<p>The LDAP attribute that contains the protocols understood by this service.</p><p>Default: ipServiceProtocol</p> <h2>SUDO ATTRIBUTES</h2>
<p>ldap_sudorule_object_class (string)</p>
<p>The object class of a sudo rule entry in LDAP.</p><p>Default: sudoRole</p> <p>ldap_sudorule_name (string)</p>
<p>The LDAP attribute that corresponds to the sudo rule name.</p><p>Default: cn</p> <p>ldap_sudorule_command (string)</p>
<p>The LDAP attribute that corresponds to the command name.</p><p>Default: sudoCommand</p> <p>ldap_sudorule_host (string)</p>
<p>The LDAP attribute that corresponds to the host name (or host IP address, host IP network, or host netgroup)</p><p>Default: sudoHost</p> <p>ldap_sudorule_user (string)</p>
<p>The LDAP attribute that corresponds to the user name (or UID, group name or user's netgroup)</p><p>Default: sudoUser</p> <p>ldap_sudorule_option (string)</p>
<p>The LDAP attribute that corresponds to the sudo options.</p><p>Default: sudoOption</p> <p>ldap_sudorule_runasuser (string)</p>
<p>The LDAP attribute that corresponds to the user name that commands may be run as.</p><p>Default: sudoRunAsUser</p> <p>ldap_sudorule_runasgroup (string)</p>
<p>The LDAP attribute that corresponds to the group name or group GID that commands may be run as.</p><p>Default: sudoRunAsGroup</p> <p>ldap_sudorule_notbefore (string)</p>
<p>The LDAP attribute that corresponds to the start date/time for when the sudo rule is valid.</p><p>Default: sudoNotBefore</p> <p>ldap_sudorule_notafter (string)</p>
<p>The LDAP attribute that corresponds to the expiration date/time, after which the sudo rule will no longer be valid.</p><p>Default: sudoNotAfter</p> <p>ldap_sudorule_order (string)</p>
<p>The LDAP attribute that corresponds to the ordering index of the rule.</p><p>Default: sudoOrder</p> <h2>AUTOFS ATTRIBUTES</h2>
<p>ldap_autofs_map_object_class (string)</p>
<p>The object class of an automount map entry in LDAP.</p><p>Default: nisMap (rfc2307, autofs_provider=ad), otherwise automountMap</p> <p>ldap_autofs_map_name (string)</p>
<p>The name of an automount map entry in LDAP.</p><p>Default: nisMapName (rfc2307, autofs_provider=ad), otherwise automountMapName</p> <p>ldap_autofs_entry_object_class (string)</p>
<p>The object class of an automount entry in LDAP. The entry usually corresponds to a mount point.</p><p>Default: nisObject (rfc2307, autofs_provider=ad), otherwise automount</p> <p>ldap_autofs_entry_key (string)</p>
<p>The key of an automount entry in LDAP. The entry usually corresponds to a mount point.</p><p>Default: cn (rfc2307, autofs_provider=ad), otherwise automountKey</p> <p>ldap_autofs_entry_value (string)</p>
<p>The key of an automount entry in LDAP. The entry usually corresponds to a mount point.</p><p>Default: nisMapEntry (rfc2307, autofs_provider=ad), otherwise automountInformation</p> <h2>IP HOST ATTRIBUTES</h2>
<p>ldap_iphost_object_class (string)</p>
<p>The object class of an iphost entry in LDAP.</p><p>Default: ipHost</p> <p>ldap_iphost_name (string)</p>
<p>The LDAP attribute that contains the name of the IP host attributes and their aliases.</p><p>Default: cn</p> <p>ldap_iphost_number (string)</p>
<p>The LDAP attribute that contains the IP host address.</p><p>Default: ipHostNumber</p> <h2>IP NETWORK ATTRIBUTES</h2>
<p>ldap_ipnetwork_object_class (string)</p>
<p>The object class of an ipnetwork entry in LDAP.</p><p>Default: ipNetwork</p> <p>ldap_ipnetwork_name (string)</p>
<p>The LDAP attribute that contains the name of the IP network attributes and their aliases.</p><p>Default: cn</p> <p>ldap_ipnetwork_number (string)</p>
<p>The LDAP attribute that contains the IP network address.</p><p>Default: ipNetworkNumber</p> <h2>SUBID ATTRIBUTES</h2>
<p>ldap_subuid_object_class (string)</p>
<p>The object class of an subid entry in LDAP.</p><p>Default: subordinateIdEntry</p> <p>ldap_subuid_count (string)</p>
<p>Subordinate user ID count (range size)</p><p>Default: subUidCount</p> <p>ldap_subgid_count (string)</p>
<p>Subordinate group ID count (range size)</p><p>Default: subGidCount</p> <p>ldap_subuid_number (string)</p>
<p>Numerical subordinate user ID (range start value)</p><p>Default: subUidNumber</p> <p>ldap_subgid_number (string)</p>
<p>Numerical subordinate group ID (range start value)</p><p>Default: subGidNumber</p> <p>ldap_subid_range_owner (string)</p>
<p>Owner of an entry</p><p>Default: subidRangeOwner</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8), <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5), <b>sssd-ldap-attributes</b>(5), <b><a href="/docs/linux/man/5-sssd-krb5/">sssd-krb5</a></b>(5), <b><a href="/docs/linux/man/5-sssd-simple/">sssd-simple</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ipa/">sssd-ipa</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ad/">sssd-ad</a></b>(5), <b>sssd-idp</b>(5), <b><a href="/docs/linux/man/5-sssd-sudo/">sssd-sudo</a></b>(5), <b>sssd-session-recording</b>(5), <b><a href="/docs/linux/man/8-sss_cache/">sss_cache</a></b>(8), <b><a href="/docs/linux/man/8-sss_debuglevel/">sss_debuglevel</a></b>(8), <b><a href="/docs/linux/man/8-sss_obfuscate/">sss_obfuscate</a></b>(8), <b><a href="/docs/linux/man/8-sss_seed/">sss_seed</a></b>(8), <b><a href="/docs/linux/man/8-sssd_krb5_locator_plugin/">sssd_krb5_locator_plugin</a></b>(8), <b><a href="/docs/linux/man/1-sss_ssh_authorizedkeys/">sss_ssh_authorizedkeys</a></b>(1), <b><a href="/docs/linux/man/1-sss_ssh_knownhosts/">sss_ssh_knownhosts</a></b>(1), <b><a href="/docs/linux/man/5-sssd-ifp/">sssd-ifp</a></b>(5), <b><a href="/docs/linux/man/8-pam_sss/">pam_sss</a></b>(8). <b><a href="/docs/linux/man/5-sss_rpcidmapd/">sss_rpcidmapd</a></b>(5) <b>sssd-systemtap</b>(5)</p> <h2>AUTHORS</h2>
<p><b>The SSSD upstream - https://github.com/SSSD/sssd/</b></p>
