---
title: "Mail::MtPolicyd::Plugin::PostfixMap(3)"
name: "mail-mtpolicyd-plugin-postfixmap"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-postfixmap/"
description: "Mail::MtPolicyd::Plugin::PostfixMap – mtpolicyd plugin for accessing a postfix access map"
---

<p>Mail::MtPolicyd::Plugin::PostfixMap – mtpolicyd plugin for accessing a postfix access map</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>SYNOPSIS</h2>
<pre><code>  &lt;Plugin whitelist&gt;
    module="PostfixMap"
    db_file="/etc/postfix/whitelist.db"
    match_action=dunno
  &lt;/Plugin&gt;
  &lt;Plugin blacklist&gt;
    moduel="PostfixMap"
    db_file="/etc/postfix/blacklist.db"
    match_action="reject you are blacklisted!"
  &lt;/Plugin&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Plugin checks the client_address against a postfix hash table.</p>
<p>It will only check if the IP address matches the list. 'OK' or a numerical value will be interpreted as a 'true' value. All other actions or values will be treaded as 'false'.</p> <h2>EXAMPLE TABLE</h2>
<p>/etc/postfix/whitelist:</p>

<pre>  123.123.123.123 OK
  123.123.122 OK
  123.12 OK
  fe80::250:56ff:fe85:56f5 OK
  fe80::250:56ff:fe83 OK
</pre>
<p>generate whitelist.db:</p>

<pre>  $ postmap whitelist
</pre> <h3>PARAMETERS</h3>
<p>The module takes the following parameters:</p>
<dl> 
<dt>(uc_)enabled (default: &quot;on&quot;)</dt> 
<dd>Could be set to 'off' to deactivate check. Could be used to activate/deactivate check per user.</dd>
</dl>
<p>By default the plugin will do nothing. One of the following actions should be specified:</p>
<dl> 
<dt>match_action (default: empty)</dt> 
<dd>If given this action will be returned to the MTA if the SQL query matched.</dd> 
<dt>not_match_action (default: empty)</dt> 
<dd>If given this action will be returned to the MTA if the SQL query DID NOT matched.</dd> 
<dt>score (default: empty)</dt> 
<dd>If given this score will be applied to the session.</dd>
</dl> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
