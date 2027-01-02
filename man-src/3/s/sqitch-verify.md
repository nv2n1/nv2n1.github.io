---
title: "sqitch-verify(3)"
name: "sqitch-verify"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-verify/"
description: "sqitch-verify – Verify deployed database changes"
---

<p>sqitch-verify - Verify deployed database changes</p> <h2>Synopsis</h2>
<pre><code>  sqitch verify [options] [&lt;database&gt;]
  sqitch verify [options] --from-change &lt;change&gt;
  sqitch verify [options] --to-change &lt;change&gt;
  sqitch verify [options] --from-change &lt;change&gt; --to-change &lt;change&gt;</code></pre><h2>Description</h2>
<p>Verify that a database is valid relative to the plan and the verification scripts for each deployed change.</p>
<p>More specifically, &quot;verify&quot; iterates over all deployed and planned changes (or the subset identified by &quot;--from-change&quot; and/or &quot;--to-change&quot;) and checks that each:</p>
<ul> <li>Is deployed.</li> <li>Is present in the plan.</li> <li>Was deployed in the proper order.</li> <li>Passes its verify test, if one exists and the change has not been reworked.</li>
</ul>
<p>The &quot;&lt;database&gt;&quot; parameter specifies the database to which to connect, and may also be specified as the &quot;--target&quot; option. It can be target name, a URI, an engine name, or plan file path.</p>
<p>Verify tests are scripts that may be associated with each change. If a change has no verify script, a warning is emitted, but it is not considered a failure. If a change has been reworked, only the most recent reworking will have its verify script executed.</p>
<p>Verify scripts should make no assumptions about the contents of the database, as unit tests might. Rather, their job is to ensure that the state of a database is correct after a deploy script has completed. Verify scripts are run through the database engine command-line client, just like deploy and revert scripts. They should cause the client to exit with a non-zero exit code if they fail.</p> <h2>Options</h2>
<dl> 
<dt>&quot;-t&quot;</dt> 
 
<dt>&quot;--target&quot;</dt> 
<dd>The target database to which to connect. This option can be either a URI or the name of a target in the configuration.</dd> 
<dt>&quot;--from-change&quot;</dt> 
 
<dt>&quot;--from&quot;</dt> 
<dd>Specify the change with which to start the verification. Defaults to the earliest deployed change. See sqitchchanges for the various ways in which changes can be specified.</dd> 
<dt>&quot;--to-change&quot;</dt> 
 
<dt>&quot;--to&quot;</dt> 
<dd>Specify the change with which to complete the verification. Defaults to the last deployed change. See sqitchchanges for the various ways in which changes can be specified.</dd> 
<dt>&quot;-s&quot;</dt> 
 
<dt>&quot;--set&quot;</dt> 
<dd>Set a variable name and value for use by the database engine client, if it supports variables. The format must be &quot;name=value&quot;, e.g., &quot;--set defuser='Homer Simpson'&quot;. Overrides any values loaded from &quot;configuration Variables&quot;.</dd> 
<dt>&quot;--registry&quot;</dt> 
<dd> <pre>  sqitch verify --registry registry
    </pre> <p>The name of the Sqitch registry schema or database in which sqitch stores its own data.</p> </dd> 
<dt>&quot;--db-client&quot;</dt> 
 
<dt>&quot;--client&quot;</dt> 
<dd> <pre>  sqitch verify --client /usr/local/pgsql/bin/psql
    </pre> <p>Path to the command-line client for the database engine. Defaults to a client in the current path named appropriately for the database engine.</p> </dd> 
<dt>&quot;-d&quot;</dt> 
 
<dt>&quot;--db-name&quot;</dt> 
<dd> <pre>  sqitch verify --db-name widgets
  sqitch verify -d bricolage
    </pre> <p>Name of the database. In general, targets and URIs are preferred, but this option can be used to override the database name in a target.</p> </dd> 
<dt>&quot;-u&quot;</dt> 
 
<dt>&quot;--db-user&quot;</dt> 
 
<dt>&quot;--db-username&quot;</dt> 
<dd> <pre>  sqitch verify --db-username root
  sqitch verify --db-user postgres
  sqitch verify -u Mom
    </pre> <p>User name to use when connecting to the database. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the user name in a target.</p> </dd> 
<dt>&quot;-h&quot;</dt> 
 
<dt>&quot;--db-host&quot;</dt> 
<dd> <pre>  sqitch verify --db-host db.example.com
  sqitch verify -h appdb.example.net
    </pre> <p>Host name to use when connecting to the database. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the host name in a target.</p> </dd> 
<dt>&quot;-p&quot;</dt> 
 
<dt>&quot;--db-port&quot;</dt> 
<dd> <pre>  sqitch verify --db-port 7654
  sqitch verify -p 5431
    </pre> <p>Port number to connect to. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the port in a target.</p> </dd> 
<dt>&quot;--plan-file&quot;</dt> 
 
<dt>&quot;-f&quot;</dt> 
<dd> <pre>  sqitch verify --plan-file my.plan
    </pre> <p>Path to the deployment plan file. Overrides target, engine, and core configuration values. Defaults to <i>$top_dir</i><i>/sqitch.plan</i>.</p> </dd>
</dl> <h2>Configuration Variables</h2>
<dl> 
<dt>&quot;[deploy.variables]&quot;</dt> 
 
<dt>&quot;[verify.variables]&quot;</dt> 
<dd>A section defining database client variables. The &quot;deploy.variables&quot; configuration is read from the &quot;deploy&quot; command configuration, on the assumption that the values will generally be the same on verify. If they're not, use &quot;verify.variables&quot; to override &quot;deploy.variables&quot;. <p>These variables are useful if your database engine supports variables in scripts, such as PostgreSQL's &quot;psql&quot; variables &lt;https://www.postgresql.org/docs/current/static/app-psql.html#APP-PSQL-INTERPOLATION&gt;, Vertica's &quot;vsql&quot; variables &lt;https://docs.vertica.com/24.2.x/en/connecting-to/using-vsql/variables/&gt;, MySQL's user variables &lt;https://dev.mysql.com/doc/refman/5.6/en/user-variables.html&gt;, SQL*Plus's &quot;DEFINE&quot; variables &lt;https://docs.oracle.com/cd/B19306_01/server.102/b14357/ch12017.htm&gt;, Snowflake's SnowSQL variables &lt;https://docs.snowflake.com/en/user-guide/snowsql-use.html#using-variables&gt;, and ClickHouse's queries with parameters &lt;https://clickhouse.com/docs/interfaces/cli#cli-queries-with-parameters&gt;.</p> <p>May be overridden by &quot;--set&quot; or target and engine configuration. Variables are merged in the following priority order:</p> </dd>
</dl> <dl> 
<dt>&quot;--set&quot;</dt> 
 
<dt>&quot;target.$target.variables&quot;</dt> 
 
<dt>&quot;engine.$engine.variables&quot;</dt> 
 
<dt>&quot;verify.variables&quot;</dt> 
 
<dt>&quot;deploy.variables&quot;</dt> 
 
<dt>&quot;core.variables&quot;</dt> 

</dl>  <h2>Sqitch</h2>
<p>Part of the sqitch suite.</p>
