---
title: "rlm_files(5)"
name: "rlm_files"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rlm_files/"
description: "rlm_files – FreeRADIUS Module"
---

<p>rlm_files – FreeRADIUS Module</p> <h2>DESCRIPTION</h2>
<p>The <i>rlm_files</i> module uses the 'users' file for accessing authorization information for users. Additionally, it supports a 'users' file syntax to be applied to the accounting and pre-proxy sections.</p>
<p>The main configuration items to be aware of are:</p>
<dl> 
<dt>usersfile</dt> 
<dd>The filename of the 'users' file, which is parsed during the authorization stage of this module.</dd> 
<dt>acctusersfile</dt> 
<dd>The filename of the 'users' file, which is parsed during the accounting stage of this module.</dd> 
<dt>preproxy_usersfile</dt> 
<dd>The filename of the 'users' file, which is parsed during the pre_proxy stage of this module.</dd> 
<dt>compat</dt> 
<dd>This option allows FreeRADIUS to parse an old style Cistron syntax. The default is 'no'. If you need to parse an old style Cistron file, set this option to 'cistron'.</dd> 
<dt>key</dt> 
<dd>This option lets you set the attribute to use as a key to find entries. The default is &quot;%{%{Stripped-User-Name}:-%{User-Name}}&quot;. Note that the key MUST supply real data. Dynamic attributes like &quot;Group&quot; will not work, because the &quot;Group&quot; attribute can only be used as a comparison, to see if a user is in a Unix group. It will not return the name of the Unix group that a user is in.</dd>
</dl>
<p>If you want to use groups as a key, see the <i>rlm_passwd</i>, which will create a real attribute that contains the group name.</p>
<p>This configuration entry enables you to have configurations that perform per-group checks, and return per-group attributes, where the group membership is dynamically defined by a previous module. It also lets you do things like key off of attributes in the reply, and express policies like &quot;when I send replies containing attribute FOO with value BAR, do more checks, and maybe send additional attributes&quot;.</p> <h2>CONFIGURATION</h2> <pre>modules {
  ... stuff here ...
  files {
    usersfile = %{confdir}/users
    acctusersfile = %{confdir}/acct_users
    preproxy_usersfile = %{confdir}/preproxy_users
    compat = no
    key = %{%{Stripped-User-Name}:-%{User-Name}}
  }
  ... stuff here ...
}</pre>  <h2>SECTIONS</h2>
<p><b>authorization,</b> <b>accounting,</b> <b>pre_proxy</b></p> <h2>FILES</h2>
<p><i>/etc/freeradius/3.0/radiusd.conf,</i> <i>/etc/freeradius/3.0/users,</i> <i>/etc/freeradius/3.0/acct_users,</i> <i>/etc/freeradius/3.0/preproxy_users</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-radiusd/">radiusd</a></b>(8), <b><a href="/docs/linux/man/5-radiusd-conf/">radiusd.conf</a></b>(5), <b><a href="/docs/linux/man/5-users/">users</a></b>(5)</p> <h2>AUTHORS</h2>
<p>Chris Parker, cparker@segv.org</p>
