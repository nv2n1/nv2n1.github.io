---
title: "pgagroal_databases.conf(5)"
name: "pgagroal_databases-conf"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pgagroal_databases-conf/"
description: "pgagroal_databases.conf – Limits for databases, users or both for pgagroal"
---

<p>pgagroal_databases.conf - Limits for databases, users or both for pgagroal</p> <h2>DESCRIPTION</h2>
<p>The pgagroal_databases.conf configuration file defines limits for a database or a user or both. It also supports database aliases, allowing clients to connect using alternative names for configured databases.</p> <h2>FORMAT</h2> <dl> 
<dt><b>DATABASE</b></dt> 
<dd>Specifies the database for the rule. Either specific name or all for all databases. Can include aliases using the format: database_name=alias1,alias2,alias3</dd> 
<dt><b>USER</b></dt> 
<dd>Specifies the user for the rule. Either specific name or all for all users</dd> 
<dt><b>MAX_SIZE</b></dt> 
<dd>Specifies the maximum pool size for the entry. all for all connections</dd> 
<dt><b>INITIAL_SIZE</b></dt> 
<dd>Specifies the initial pool size for the entry. Default is 0. Requires a pgagroal_users.conf configuration</dd> 
<dt><b>MIN_SIZE</b></dt> 
<dd>Specifies the minimum pool size for the entry. Default is 0. Requires a pgagroal_users.conf configuration</dd>
</dl><h2>DATABASE ALIASES</h2>
<p>Database aliases allow clients to connect using alternative names for a configured database. This is useful for application migrations, multi-tenancy, or providing user-friendly names.</p>
<p>Aliases are specified in the DATABASE field using the format: database_name=alias1,alias2,alias3</p> <dl> 
<dt><b>ALIAS RULES:</b></dt> 

</dl> <ul> <li>Maximum 8 aliases per database</li> <li>Aliases must be globally unique across all database entries</li> <li>Alias names cannot conflict with any real database name</li> <li>Database names cannot conflict with any alias name</li> <li>The special database name &quot;all&quot; cannot have aliases</li> <li>Empty alias names are not allowed</li>
</ul>
<p>When a client connects using an alias, pgagroal transparently maps it to the real database name for all backend operations.</p> <h2>EXAMPLE</h2> 
<pre>#
# DATABASE [=alias, alias, ...]     USER         MAX_SIZE  INITIAL_SIZE  MIN_SIZE
#
all                                  all            all
production_db=prod,main              myuser         10       5            2
development_db=dev,test,qa           devuser        5        2            1
legacy_db                            legacyuser     8        3            1
</pre>
<p>In this example: - Clients can connect to &quot;production_db&quot;, &quot;prod&quot;, or &quot;main&quot; - all will use the same backend database - The development database has three aliases: &quot;dev&quot;, &quot;test&quot;, and &quot;qa&quot; - The legacy database has no aliases and uses the standard format</p> <h2>REPORTING BUGS</h2>
<p>pgagroal is maintained on GitHub at &lt;https://github.com/pgagroal/pgagroal&gt;</p> <h2>COPYRIGHT</h2>
<p>pgagroal is licensed under the 3-clause BSD License.</p> <h2>SEE ALSO</h2>
<p>pgagroal.conf(5), pgagroal_hba.conf(5), pgagroal_vault.conf(5), pgagroal(1), pgagroal-cli(1), pgagroal-admin(1), pgagroal-vault(1)</p>
