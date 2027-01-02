---
title: "sqitch-upgrade(3)"
name: "sqitch-upgrade"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-upgrade/"
description: "sqitch-upgrade – Upgrade the registry to the current version"
---

<p>sqitch-upgrade - Upgrade the registry to the current version</p> <h2>Synopsis</h2>
<pre><code>  sqitch upgrade [options] [&lt;database&gt;]</code></pre><h2>Description</h2>
<p>Upgrades the Sqitch registry for a database. That is, it makes sure that the schema the Sqitch uses for its registry is up-to-date. This will occasionally be necessary when new features are added to Sqitch that require registry schema changes.</p>
<p>The &quot;&lt;database&gt;&quot; parameter specifies the database to which to connect, and may also be specified as the &quot;--target&quot; option. It can be target name, a URI, an engine name, or plan file path.</p> <h2>Options</h2>
<dl> 
<dt>&quot;-t&quot;</dt> 
 
<dt>&quot;--target&quot;</dt> 
<dd>The target database to which to connect. This option can be either a URI or the name of a target in the configuration.</dd> 
<dt>&quot;--registry&quot;</dt> 
<dd> <pre>  sqitch upgrade --registry registry
    </pre> <p>The name of the Sqitch registry schema or database in which sqitch stores its own data.</p> </dd> 
<dt>&quot;--db-client&quot;</dt> 
 
<dt>&quot;--client&quot;</dt> 
<dd> <pre>  sqitch upgrade --client /usr/local/pgsql/bin/psql
    </pre> <p>Path to the command-line client for the database engine. Defaults to a client in the current path named appropriately for the database engine.</p> </dd> 
<dt>&quot;-d&quot;</dt> 
 
<dt>&quot;--db-name&quot;</dt> 
<dd> <pre>  sqitch upgrade --db-name widgets
  sqitch upgrade -d bricolage
    </pre> <p>Name of the database. In general, targets and URIs are preferred, but this option can be used to override the database name in a target.</p> </dd> 
<dt>&quot;-u&quot;</dt> 
 
<dt>&quot;--db-user&quot;</dt> 
 
<dt>&quot;--db-username&quot;</dt> 
<dd> <pre>  sqitch upgrade --db-username root
  sqitch upgrade --db-user postgres
  sqitch upgrade -u Mom
    </pre> <p>User name to use when connecting to the database. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the user name in a target.</p> </dd> 
<dt>&quot;-h&quot;</dt> 
 
<dt>&quot;--db-host&quot;</dt> 
<dd> <pre>  sqitch upgrade --db-host db.example.com
  sqitch upgrade -h appdb.example.net
    </pre> <p>Host name to use when connecting to the database. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the host name in a target.</p> </dd> 
<dt>&quot;-p&quot;</dt> 
 
<dt>&quot;--db-port&quot;</dt> 
<dd> <pre>  sqitch upgrade --db-port 7654
  sqitch upgrade -p 5431
    </pre> <p>Port number to connect to. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the port in a target.</p> </dd>
</dl> <h2>Sqitch</h2>
<p>Part of the sqitch suite.</p>
