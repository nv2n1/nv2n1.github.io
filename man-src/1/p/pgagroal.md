---
title: "pgagroal(1)"
name: "pgagroal"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pgagroal/"
description: "pgagroal – High-performance connection pool for PostgreSQL"
---

<p>pgagroal - High-performance connection pool for PostgreSQL</p> <h2>SYNOPSIS</h2>
<pre><code>pgagroal [ -c CONFIG_FILE ] [ -a HBA_FILE ] [ -d ]</code></pre><h2>DESCRIPTION</h2>
<p>pgagroal is a high-performance protocol-native connection pool for PostgreSQL.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-c,<b></b></b><i><b>--config</b></i><b><b> CONFIG_FILE</b></b></dt> 
<dd>Set the path to the pgagroal.conf file</dd> 
<dt><b>-a<b>,</b><b></b></b><i><b>--hba</b></i><b><b> HBA_FILE</b></b></dt> 
<dd>Set the path to the pgagroal_hba.conf file</dd> 
<dt><b>-l<b>,</b><b></b></b><i><b>--limit</b></i><b><b> LIMIT_FILE</b></b></dt> 
<dd>Set the path to the pgagroal_databases.conf file</dd> 
<dt><b>-u<b>,</b><b></b></b><i><b>--users</b></i><b><b> USERS_FILE</b></b></dt> 
<dd>Set the path to the pgagroal_users.conf file</dd> 
<dt><b>-A<b>,</b><b></b></b><i><b>--admins</b></i><b><b> ADMINS_FILE</b></b></dt> 
<dd>Set the path to the pgagroal_admins.conf file</dd> 
<dt><b>-S<b>,</b><b></b></b><i><b>--superuser</b></i><b><b> SUPERUSER_FILE</b></b></dt> 
<dd>Set the path to the pgagroal_superuser.conf file</dd> 
<dt><b>-D<b>,</b><b></b></b><i><b>--directory</b></i><b><b> DIRECTORY_PATH</b></b></dt> 
<dd>Set the path to load configuration files</dd> 
<dt><b>-d<b>,</b><b> --daemon</b></b></dt> 
<dd>Run as a daemon</dd> 
<dt><b>-V<b>,</b><b> --version</b></b></dt> 
<dd>Display version information</dd>
</dl><dl> 
<dt><b>-?, --help</b></dt> 
<dd>Display help</dd>
</dl><h2>REPORTING BUGS</h2>
<p>pgagroal is maintained on GitHub at &lt;https://github.com/pgagroal/pgagroal&gt;</p> <h2>COPYRIGHT</h2>
<p>pgagroal is licensed under the 3-clause BSD License.</p> <h2>SEE ALSO</h2>
<p>pgagroal.conf(5), pgagroal_hba.conf(5), pgagroal_databases.conf(5), pgagroal_vault.conf(5), pgagroal-cli(1), pgagroal-admin(1), pgagroal-vault(1)</p>
