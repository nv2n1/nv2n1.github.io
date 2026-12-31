---
title: "sssd-simple(5)"
name: "sssd-simple"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sssd-simple/"
description: "sssd-simple – the configuration file for SSSD's 'simple' access-control provider"
---

<p>sssd-simple – the configuration file for SSSD's 'simple' access-control provider</p> <h2>DESCRIPTION</h2>
<p>This manual page describes the configuration of the simple access-control provider for <b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8). For a detailed syntax reference, refer to the “FILE FORMAT” section of the <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5) manual page.</p>
<p>The simple access provider grants or denies access based on an access or deny list of user or group names.</p>
<p>Groups from other domains configured in sssd.conf, even if the simple access provider is used there as well, and groups managed outside of SSSD are not evaluated.</p>
<p>The following rules apply:</p>

<p>•It is not recommended to leave an option empty, it might cause errors. If you want to allow all users, do not specify any `simple_allow_users` or `simple_allow_groups`.</p>

<p>•If any list is provided, the order of evaluation is: allow → deny. This means that any matching deny rule will supersede any matched allow rule.</p>

<p>•If either or both &quot;allow&quot; lists are provided, all users are denied unless they appear in at least one of these lists (OR condition).</p>

<p>•If either or both &quot;deny&quot; lists are provided, all users are granted access unless they appear in at least one of these lists (OR condition).</p>
 <h2>CONFIGURATION OPTIONS</h2>
<p>Refer to the section “DOMAIN SECTIONS” of the <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5) manual page for details on the configuration of an SSSD domain.</p>
<p>simple_allow_users (string)</p>
<p>Comma-separated list of users who are allowed to log in. If this option is specified, all other users are denied unless they are members of groups listed in`simple_allow_groups`.</p>
<p>simple_deny_users (string)</p>
<p>Comma-separated list of users who are explicitly denied access. If this option is specified, these users will be denied regardless of whether they appear in `simple_allow_users` or `simple_allow_groups`.</p><p>OR Logic Applies: A user will be denied access if they are listed in `simple_deny_users` or if they are a member of a group in `simple_deny_groups`.</p> <p>simple_allow_groups (string)</p>
<p>Comma-separated list of groups that are allowed to log in. If this option is specified, all other users are denied unless they are explicitly listed in `simple_allow_users`.</p><p>OR Logic Applies: A user can log in if they are listed in `simple_allow_users` or if they belong to a group in `simple_allow_groups`.</p>
<p>This applies only to groups within this SSSD domain. Local groups are not evaluated.</p> <p>simple_deny_groups (string)</p>
<p>Comma-separated list of groups that are explicitly denied access. This applies only to groups within this SSSD domain. Local groups are not evaluated.</p><p>OR Logic Applies: A user will be denied access if they are listed in `simple_deny_users` or if they are a member of any group in `simple_deny_groups`.</p>
<p>This applies only to groups within this SSSD domain. Local groups are not evaluated.</p> <p>Specifying no values for any of the lists is equivalent to skipping it entirely. Beware of this while generating parameters for the simple provider using automated scripts.</p> <h2>EXAMPLE</h2>
<p>The following example assumes that SSSD is correctly configured and example.com is one of the domains in the <i>[sssd]</i> section. This example shows only the simple access provider-specific options.</p>
 <pre>[domain/example.com]
access_provider = simple
simple_allow_users = user1, user2
simple_deny_users = user3, user4
simple_allow_groups = allowed_group1
simple_deny_groups = denied_group1</pre>  <h2>NOTES</h2>
<p>The complete group membership hierarchy is resolved before the access check, thus even nested groups can be included in the access lists. Please be aware that the “ldap_group_nesting_level” option may impact the results and should be set to a sufficient value. (<b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5)) option.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8), <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5), <b>sssd-ldap-attributes</b>(5), <b><a href="/docs/linux/man/5-sssd-krb5/">sssd-krb5</a></b>(5), <b><a href="/docs/linux/man/5-sssd-simple/">sssd-simple</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ipa/">sssd-ipa</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ad/">sssd-ad</a></b>(5), <b>sssd-idp</b>(5), <b><a href="/docs/linux/man/5-sssd-sudo/">sssd-sudo</a></b>(5), <b>sssd-session-recording</b>(5), <b><a href="/docs/linux/man/8-sss_cache/">sss_cache</a></b>(8), <b><a href="/docs/linux/man/8-sss_debuglevel/">sss_debuglevel</a></b>(8), <b><a href="/docs/linux/man/8-sss_obfuscate/">sss_obfuscate</a></b>(8), <b><a href="/docs/linux/man/8-sss_seed/">sss_seed</a></b>(8), <b><a href="/docs/linux/man/8-sssd_krb5_locator_plugin/">sssd_krb5_locator_plugin</a></b>(8), <b><a href="/docs/linux/man/1-sss_ssh_authorizedkeys/">sss_ssh_authorizedkeys</a></b>(1), <b>sss_ssh_knownhosts</b>(1), <b><a href="/docs/linux/man/5-sssd-ifp/">sssd-ifp</a></b>(5), <b><a href="/docs/linux/man/8-pam_sss/">pam_sss</a></b>(8). <b><a href="/docs/linux/man/5-sss_rpcidmapd/">sss_rpcidmapd</a></b>(5) <b>sssd-systemtap</b>(5)</p> <h2>AUTHORS</h2>
<p><b>The SSSD upstream - https://github.com/SSSD/sssd/</b></p>
