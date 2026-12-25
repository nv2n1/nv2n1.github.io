---
title: "idmap_ad(8)"
name: "idmap_ad"
section: "8"
letter: "i"
url: "/docs/linux/man/8-idmap_ad/"
description: "idmap_ad – Samba's idmap_ad Backend for Winbind"
---

<p>idmap_ad – Samba's idmap_ad Backend for Winbind</p> <h2>DESCRIPTION</h2>
<p>The idmap_ad plugin provides a way for Winbind to read id mappings from an AD server that uses RFC2307/SFU schema extensions. This module implements only the &quot;idmap&quot; API, and is READONLY. Mappings must be provided in advance by the administrator by adding the uidNumber attributes for users and gidNumber attributes for groups in the AD. Winbind will only map users that have a uidNumber and whose primary group have a gidNumber attribute set. It is however recommended that all groups in use have gidNumber attributes assigned, otherwise they are not working.</p>
<p>Currently, the <i>ad</i> backend does not work as the default idmap backend, but one has to configure it separately for each domain for which one wants to use it, using disjoint ranges. One usually needs to configure a writeable default idmap range, using for example the <i>tdb</i> or <i>ldap</i> backend, in order to be able to map the BUILTIN sids and possibly other trusted domains. The writeable default config is also needed in order to be able to create group mappings. This catch-all default idmap configuration should have a range that is disjoint from any explicitly configured domain with idmap backend <i>ad</i>. See the example below.</p> <h2>IDMAP OPTIONS</h2>
<p>range = low - high</p>
<p>Defines the available matching UID and GID range for which the backend is authoritative. Note that the range acts as a filter. If specified any UID or GID stored in AD that fall outside the range is ignored and the corresponding map is discarded. It is intended as a way to avoid accidental UID/GID overlaps between local and remotely defined IDs.</p>
<p>schema_mode = &lt;rfc2307 | sfu | sfu20&gt;</p>
<p>Defines the schema that idmap_ad should use when querying Active Directory regarding user and group information. This can be either the RFC2307 schema support included in Windows Server 2003 R2 and newer or the Service for Unix (SFU) schema for versions before Windows Server 2003 R2. For SFU 3.0 or 3.5 please choose &quot;sfu&quot;, for SFU 2.0 please choose &quot;sfu20&quot;. Please note that the behavior of primary group membership is controlled by the <i>unix_primary_group</i> option.</p><p>Default: rfc2307</p> <p>unix_primary_group = yes/no</p>
<p>Defines whether the user's primary group is fetched from the SFU attributes or the AD primary group. If set to <i>yes</i> the primary group membership is fetched from the LDAP attributes (gidNumber). If set to <i>no</i> the primary group membership is calculated via the &quot;primaryGroupID&quot; LDAP attribute.</p><p>Default: no</p> <p>unix_nss_info = yes/no</p>
<p>If set to <i>yes</i> winbind will retrieve the login shell and home directory from the LDAP attributes. If set to <i>no</i> or the AD LDAP entry lacks the SFU attributes the options <i>template shell</i> and <i>template homedir</i> are used.</p><p>Default: no</p> <p>all_groupmem = yes/no</p>
<p>If set to <i>yes</i> winbind will retrieve all group members for <a href="/docs/linux/man/3-getgrnam/">getgrnam</a>(3), <a href="/docs/linux/man/3-getgrgid/">getgrgid</a>(3) and <a href="/docs/linux/man/3-getgrent/">getgrent</a>(3) calls, including those with missing uidNumber.</p><p>Default: no</p> <p>deny ous</p>
<p>This parameter is a list of OUs from which objects will not be mapped via the ad idmap module. If <i>deny ous</i> is set but <i>allow ous</i> is not set, every object outside the OUs listed in <i>deny ous</i> is allowed.</p><p>Default: none</p> <p>allow ous</p>
<p>This parameter is a list of OUs from which objects will be mapped via the ad idmap module. If <i>allow ous</i> is set but <i>deny ous</i> is not set, every object outside the OUs <i>allow ous</i> is denied.</p><p>If both <i>allow ous</i> and <i>deny ous</i> are set, <i>deny ous</i> is evaluated first, then <i>allow ous</i> is looked at. If an AD object matches neither, it is denied.</p>
<p>Default: none</p> <h2>EXAMPLES</h2>
<p>The following example shows how to retrieve idmappings from our principal and trusted AD domains. If trusted domains are present id conflicts must be resolved beforehand, there is no guarantee on the order conflicting mappings would be resolved at this point. This example also shows how to leave a small non conflicting range for local id allocation that may be used in internal backends like BUILTIN.</p>
 <pre>	[global]
	workgroup = CORP
	idmap config * : backend = tdb
	idmap config * : range = 1000000-1999999
	idmap config CORP : backend  = ad
	idmap config CORP : range = 1000-999999</pre> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
