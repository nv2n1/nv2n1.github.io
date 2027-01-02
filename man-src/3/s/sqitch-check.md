---
title: "sqitch-check(3)"
name: "sqitch-check"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-check/"
description: "sqitch-check – Checks for divergences between planned and deployed changes."
---

<p>sqitch-check - Checks for divergences between planned and deployed changes.</p> <h2>Synopsis</h2>
<pre><code>  sqitch check [options] [&lt;database&gt;]</code></pre><h2>Description</h2>
<p>Compares the state of the working directory and the database by comparing the SHA1 hashes of the deploy scripts. Fails and reports divergence for all changes with non-matching hashes, indicating that the project deploy scripts differ from the scripts that were used to deploy to the database.</p>
<p>The &quot;&lt;database&gt;&quot; parameter specifies the database to which to connect, and may also be specified as the &quot;--target&quot; option. It can be target name, a URI, an engine name, or plan file path.</p> <h2>Options</h2>
<dl> 
<dt>&quot;-t&quot;</dt> 
 
<dt>&quot;--target&quot;</dt> 
<dd>The target database to which to connect. This option can be either a URI or the name of a target in the configuration.</dd> 
<dt>&quot;--project&quot;</dt> 
<dd>Project for which to retrieve the status. Defaults to the status of the current project, if a plan can be found.</dd> 
<dt>&quot;--registry&quot;</dt> 
<dd> <pre>  sqitch check --registry registry
    </pre> <p>The name of the Sqitch registry schema or database in which sqitch stores its own data.</p> </dd> 
<dt>&quot;--db-client&quot;</dt> 
 
<dt>&quot;--client&quot;</dt> 
<dd> <pre>  sqitch check --client /usr/local/pgsql/bin/psql
    </pre> <p>Path to the command-line client for the database engine. Defaults to a client in the current path named appropriately for the database engine.</p> </dd> 
<dt>&quot;-d&quot;</dt> 
 
<dt>&quot;--db-name&quot;</dt> 
<dd> <pre>  sqitch check --db-name widgets
  sqitch check -d bricolage
    </pre> <p>Name of the database. In general, targets and URIs are preferred, but this option can be used to override the database name in a target.</p> </dd> 
<dt>&quot;-u&quot;</dt> 
 
<dt>&quot;--db-user&quot;</dt> 
 
<dt>&quot;--db-username&quot;</dt> 
<dd> <pre>  sqitch check --db-username root
  sqitch check --db-user postgres
  sqitch check -u Mom
    </pre> <p>User name to use when connecting to the database. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the user name in a target.</p> </dd> 
<dt>&quot;-h&quot;</dt> 
 
<dt>&quot;--db-host&quot;</dt> 
<dd> <pre>  sqitch check --db-host db.example.com
  sqitch check -h appdb.example.net
    </pre> <p>Host name to use when connecting to the database. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the host name in a target.</p> </dd> 
<dt>&quot;-p&quot;</dt> 
 
<dt>&quot;--db-port&quot;</dt> 
<dd> <pre>  sqitch check --db-port 7654
  sqitch check -p 5431
    </pre> <p>Port number to connect to. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the port in a target.</p> </dd> 
<dt>&quot;--plan-file&quot;</dt> 
 
<dt>&quot;-f&quot;</dt> 
<dd> <pre>  sqitch check --plan-file my.plan
    </pre> <p>Path to the deployment plan file. Overrides target, engine, and core configuration values. Defaults to <i>$top_dir</i><i>/sqitch.plan</i>.</p> </dd>
</dl> <h2>Sqitch</h2>
<p>Part of the sqitch suite.</p>
