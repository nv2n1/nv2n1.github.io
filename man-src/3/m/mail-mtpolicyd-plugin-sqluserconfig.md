---
title: "Mail::MtPolicyd::Plugin::SqlUserConfig(3)"
name: "mail-mtpolicyd-plugin-sqluserconfig"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-sqluserconfig/"
description: "Mail::MtPolicyd::Plugin::SqlUserConfig – mtpolicyd plugin for retrieving the user config of a user"
---

<p>Mail::MtPolicyd::Plugin::SqlUserConfig – mtpolicyd plugin for retrieving the user config of a user</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>This plugin will retrieve a JSON string from an SQL database and will merge the data structure into the current session.</p>
<p>This could be used to retrieve configuration values for users from a database.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>sql_query (default: SELECT config FROM user_config WHERE address=?)</dt> 
<dd>The SQL query to retrieve the JSON configuration string. <p>The content of the first row/column is used.</p> </dd> 
<dt>field (default: recipient)</dt> 
<dd>The request field used in the sql query to retrieve the user configuration.</dd>
</dl> <h2>EXAMPLE USER SPECIFIC GREYLISTING</h2>
<p>Create the following table in the SQL database:</p>

<pre> CREATE TABLE `user_config` (
   `id` int(11) NOT NULL AUTO_INCREMENT,
   `address` varchar(255) DEFAULT NULL,
   `config` TEXT NOT NULL,
   PRIMARY KEY (`id`),
   UNIQUE KEY `address` (`address`)
 ) ENGINE=MyISAM  DEFAULT CHARSET=latin1
 INSERT INTO TABLE `user_config` VALUES( NULL, 'karlson@vomdach.de', '{&quot;greylisting&quot;:&quot;on&quot;}' );
</pre>
<p>In mtpolicyd.conf:</p>

<pre>  db_dsn=&quot;dbi:mysql:mail&quot;
  db_user=mail
  db_password=password
  &lt;Plugin user-config&gt;
    module = &quot;SqlUserConfig&quot;
    sql_query = &quot;SELECT config FROM user_config WHERE address=?&quot;
  &lt;/Plugin&gt;
  &lt;Plugin greylist&gt;
    enabled = &quot;off&quot; # off by default
    uc_enabled = &quot;greylisting&quot; # override with value of key 'greylisting' is set in session
    module = &quot;Greylist&quot;
    score = -5
    mode = &quot;passive&quot;
  &lt;/Plugin&gt;
</pre> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
