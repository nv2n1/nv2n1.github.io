---
title: "Mail::MtPolicyd::Plugin::LdapUserConfig(3)"
name: "mail-mtpolicyd-plugin-ldapuserconfig"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-ldapuserconfig/"
description: "Mail::MtPolicyd::Plugin::LdapUserConfig – mtpolicyd plugin for retrieving per user configuration from LDAP"
---

<p>Mail::MtPolicyd::Plugin::LdapUserConfig – mtpolicyd plugin for retrieving per user configuration from LDAP</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>SYNOPSIS</h2>
<pre><code>  ldap_host="localhost"
  ldap_binddn="cn=readonly,dc=domain,dc=com"
  ldap_password="secret"
  &lt;Plugin user_config&gt;
    module="LdapUserConfig"
    basedn="ou=users,dc=domain,dc=com"
    filter="(mail=%s)"
    filter_field="sasl_username"
    config_fields="mailMessageLimit,mailSendExternal"
  &lt;/Plugin&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This plugin could be used to retrieve session variables/user configuration from a LDAP server.</p> <h2>PARAMETERS</h2>
<p>The LDAP connection must be configured in the global configuration section of mtpolicyd. See mtpolicyd.</p>
<dl> 
<dt>basedn (default: '')</dt> 
<dd>The basedn to use for the search.</dd> 
<dt>filter (required)</dt> 
<dd>The filter to use for the search. <p>The pattern %s will be replaced with the content of filter_field.</p> </dd> 
<dt>filter_field (required)</dt> 
<dd>The content of this request field will be used to replace %s in the filter string.</dd> 
<dt>config_fields (required)</dt> 
<dd>A comma separated list of LDAP attributes to retrieve and copy into the current mtpolicyd session.</dd>
</dl> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
