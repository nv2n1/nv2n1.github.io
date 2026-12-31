---
title: "sssd-sudo(5)"
name: "sssd-sudo"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sssd-sudo/"
description: "sssd-sudo – Configuring sudo with the SSSD back end"
---

<p>sssd-sudo – Configuring sudo with the SSSD back end</p> <h2>DESCRIPTION</h2>
<p>This manual page describes how to configure <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8) to work with <b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8) and how SSSD caches sudo rules.</p> <h2>CONFIGURING SUDO TO COOPERATE WITH SSSD</h2>
<p>To enable SSSD as a source for sudo rules, add <i>sss</i> to the <i>sudoers</i> entry in <b><a href="/docs/linux/man/5-nsswitch-conf/">nsswitch.conf</a></b>(5).</p>
<p>For example, to configure sudo to first lookup rules in the standard <b><a href="/docs/linux/man/5-sudoers/">sudoers</a></b>(5) file (which should contain rules that apply to local users) and then in SSSD, the nsswitch.conf file should contain the following line:</p>
 <pre>sudoers: files sss</pre> <p>More information about configuring the sudoers search order from the nsswitch.conf file as well as information about the LDAP schema that is used to store sudo rules in the directory can be found in <b><a href="/docs/linux/man/5-sudoers-ldap/">sudoers.ldap</a></b>(5).</p>
<p><i>Note</i>: in order to use netgroups or IPA hostgroups in sudo rules, you also need to correctly set <b><a href="/docs/linux/man/1-nisdomainname/">nisdomainname</a></b>(1) to your NIS domain name (which equals to IPA domain name when using hostgroups).</p> <h2>CONFIGURING SSSD TO FETCH SUDO RULES</h2>
<p>All configuration that is needed on SSSD side is to extend the list of <i>services</i> with &quot;sudo&quot; in [sssd] section of <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5). To speed up the LDAP lookups, you can also set search base for sudo rules using <i>ldap_sudo_search_base</i> option.</p>
<p>The following example shows how to configure SSSD to download sudo rules from an LDAP server.</p>
 <pre>[sssd]
services = nss, pam, sudo
domains = EXAMPLE
[domain/EXAMPLE]
id_provider = ldap
sudo_provider = ldap
ldap_uri = ldap://example.com
ldap_sudo_search_base = ou=sudoers,dc=example,dc=com</pre> 
<p>It's important to note that on platforms where systemd is supported there's no need to add the &quot;sudo&quot; provider to the list of services, as it became optional. However, sssd-sudo.socket must be enabled instead.</p>
<p>When SSSD is configured to use IPA as the ID provider, the sudo provider is automatically enabled. The sudo search base is configured to use the IPA native LDAP tree (cn=sudo,$SUFFIX). If any other search base is defined in sssd.conf, this value will be used instead. The compat tree (ou=sudoers,$SUFFIX) is no longer required for IPA sudo functionality.</p> <h2>THE SUDO RULE CACHING MECHANISM</h2>
<p>The biggest challenge, when developing sudo support in SSSD, was to ensure that running sudo with SSSD as the data source provides the same user experience and is as fast as sudo but keeps providing the most current set of rules as possible. To satisfy these requirements, SSSD uses three kinds of updates. They are referred to as full refresh, smart refresh and rules refresh.</p>
<p>The <i>smart refresh</i> periodically downloads rules that are new or were modified after the last update. Its primary goal is to keep the database growing by fetching only small increments that do not generate large amounts of network traffic.</p>
<p>The <i>full refresh</i> simply deletes all sudo rules stored in the cache and replaces them with all rules that are stored on the server. This is used to keep the cache consistent by removing every rule which was deleted from the server. However, full refresh may produce a lot of traffic and thus it should be run only occasionally depending on the size and stability of the sudo rules.</p>
<p>The <i>rules refresh</i> ensures that we do not grant the user more permission than defined. It is triggered each time the user runs sudo. Rules refresh will find all rules that apply to this user, check their expiration time and redownload them if expired. In the case that any of these rules are missing on the server, the SSSD will do an out of band full refresh because more rules (that apply to other users) may have been deleted.</p>
<p>If enabled, SSSD will store only rules that can be applied to this machine. This means rules that contain one of the following values in <i>sudoHost</i> attribute:</p>

<p>•keyword ALL</p>

<p>•wildcard</p>

<p>•netgroup (in the form &quot;+netgroup&quot;)</p>

<p>•hostname or fully qualified domain name of this machine</p>

<p>•one of the IP addresses of this machine</p>

<p>•one of the IP addresses of the network (in the form &quot;address/mask&quot;)</p>
<p>There are many configuration options that can be used to adjust the behavior. Please refer to &quot;ldap_sudo_*&quot; in <b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5) and &quot;sudo_*&quot; in <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5).</p> <h2>TUNING THE PERFORMANCE</h2>
<p>SSSD uses different kinds of mechanisms with more or less complex LDAP filters to keep the cached sudo rules up to date. The default configuration is set to values that should satisfy most of our users, but the following paragraphs contain few tips on how to fine- tune the configuration to your requirements.</p>
<p>1. <i>Index LDAP attributes</i>. Make sure that following LDAP attributes are indexed: objectClass, cn, entryUSN or modifyTimestamp.</p>
<p>2. <i>Set ldap_sudo_search_base</i>. Set the search base to the container that holds the sudo rules to limit the scope of the lookup.</p>
<p>3. <i>Set full and smart refresh interval</i>. If your sudo rules do not change often and you do not require quick update of cached rules on your clients, you may consider increasing the <i>ldap_sudo_full_refresh_interval</i> and <i>ldap_sudo_smart_refresh_interval</i>. You may also consider disabling the smart refresh by setting <i>ldap_sudo_smart_refresh_interval = 0</i>.</p>
<p>4. If you have large number of clients, you may consider increasing the value of <i>ldap_sudo_random_offset</i> to distribute the load on the server better.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8), <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5), <b>sssd-ldap-attributes</b>(5), <b><a href="/docs/linux/man/5-sssd-krb5/">sssd-krb5</a></b>(5), <b><a href="/docs/linux/man/5-sssd-simple/">sssd-simple</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ipa/">sssd-ipa</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ad/">sssd-ad</a></b>(5), <b>sssd-idp</b>(5), <b><a href="/docs/linux/man/5-sssd-sudo/">sssd-sudo</a></b>(5), <b>sssd-session-recording</b>(5), <b><a href="/docs/linux/man/8-sss_cache/">sss_cache</a></b>(8), <b><a href="/docs/linux/man/8-sss_debuglevel/">sss_debuglevel</a></b>(8), <b><a href="/docs/linux/man/8-sss_obfuscate/">sss_obfuscate</a></b>(8), <b><a href="/docs/linux/man/8-sss_seed/">sss_seed</a></b>(8), <b><a href="/docs/linux/man/8-sssd_krb5_locator_plugin/">sssd_krb5_locator_plugin</a></b>(8), <b><a href="/docs/linux/man/1-sss_ssh_authorizedkeys/">sss_ssh_authorizedkeys</a></b>(1), <b>sss_ssh_knownhosts</b>(1), <b><a href="/docs/linux/man/5-sssd-ifp/">sssd-ifp</a></b>(5), <b><a href="/docs/linux/man/8-pam_sss/">pam_sss</a></b>(8). <b><a href="/docs/linux/man/5-sss_rpcidmapd/">sss_rpcidmapd</a></b>(5) <b>sssd-systemtap</b>(5)</p> <h2>AUTHORS</h2>
<p><b>The SSSD upstream - https://github.com/SSSD/sssd/</b></p>
