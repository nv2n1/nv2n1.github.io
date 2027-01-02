---
title: "Mail::MtPolicyd::Plugin::SqlList(3)"
name: "mail-mtpolicyd-plugin-sqllist"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-sqllist/"
description: "Mail::MtPolicyd::Plugin::SqlList – mtpolicyd plugin for accessing a SQL white/black/access list"
---

<p>Mail::MtPolicyd::Plugin::SqlList – mtpolicyd plugin for accessing a SQL white/black/access list</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>SYNOPSIS</h2>
<pre><code>  &lt;Plugin whitelist&gt;
    module="SqlList"
    sql_query="SELECT client_ip FROM whitelist WHERE client_ip=?"
    match_action=dunno
  &lt;/Plugin&gt;
  &lt;Plugin blacklist&gt;
    module="SqlList"
    sql_query="SELECT client_ip FROM blacklist WHERE client_ip=?"
    match_action="reject you are blacklisted!"
  &lt;/Plugin&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Plugin checks a field against a SQL table/query.</p>
<p>Depending on whether a supplied SQL query matched actions can be taken.</p> <h3>PARAMETERS</h3>
<p>The module takes the following parameters:</p>
<dl> 
<dt>(uc_)enabled (default: &quot;on&quot;)</dt> 
<dd>Could be set to 'off' to deactivate check. Could be used to activate/deactivate check per user.</dd> 
<dt>sql_query (default: &quot;SELECT client_ip FROM whitelist WHERE client_ip=INET_ATON(?)&quot;)</dt> 
<dd>Prepared SQL statement to use for checking an IP address. <p>? will be replaced by the IP address.</p> <p>The module will match if the statement returns one or more rows.</p> </dd>
</dl>
<p>By default the plugin will do nothing. One of the following actions should be specified:</p>
<dl> 
<dt>match_action (default: empty)</dt> 
<dd>If given this action will be returned to the MTA if the SQL query matched.</dd> 
<dt>not_match_action (default: empty)</dt> 
<dd>If given this action will be returned to the MTA if the SQL query DID NOT matched.</dd> 
<dt>score (default: empty)</dt> 
<dd>If given this score will be applied to the session.</dd> 
<dt>field (default: client_address)</dt> 
<dd>The field the query parameter will be taken from.</dd>
</dl> <h2>EXAMPLE WITH A MYSQL TABLE</h2>
<p>You may use the following table for storing IPv4 addresses in MySQL:</p>

<pre>  CREATE TABLE `whitelist` (
    `id` int(11) NOT NULL AUTO_INCREMENT,
    `client_ip` INT UNSIGNED NOT NULL,
    PRIMARY KEY (`id`),
    UNIQUE KEY `client_ip` (`client_ip`)
  ) ENGINE=MyISAM  DEFAULT CHARSET=latin1
  INSERT INTO whitelist VALUES(NULL, INET_ATON('127.0.0.1'));
</pre>
<p>And use it as a whitelist in mtpolicyd:</p>

<pre>  &lt;VirtualHost 12345&gt;
    name=&quot;reputation&quot;
    &lt;Plugin whitelist&gt;
      module=&quot;SqlList&quot;
      sql_query=&quot;SELECT client_ip FROM whitelist WHERE client_ip=INET_ATON(?)&quot;
      match_action=&quot;dunno&quot;
    &lt;/Plugin&gt;
    &lt;Plugin trigger-greylisting&gt;
    ...
  &lt;/VirtualHost&gt;
</pre> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
