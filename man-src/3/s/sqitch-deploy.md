---
title: "sqitch-deploy(3)"
name: "sqitch-deploy"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-deploy/"
description: "sqitch-deploy – Deploy changes to a database"
---

<p>sqitch-deploy - Deploy changes to a database</p> <h2>Synopsis</h2>
<pre><code>  sqitch deploy [options] [&lt;database&gt;]
  sqitch deploy [options] [&lt;database&gt;] &lt;change&gt;
  sqitch deploy [options] [&lt;database&gt;] --to-change &lt;change&gt;</code></pre><h2>Description</h2>
<p>Deploy changes to the database. Changes will begin from the current deployment state. They will run to the latest change, unless a change is specified, either via &quot;--to&quot; or with no option flag, in which case changes will be deployed up-to and including that change.</p>
<p>If the database it up-to-date or already deployed to the specified change, no changes will be made. If the change appears earlier in the plan than the currently-deployed state, an error will be returned, along with a suggestion to instead use sqitch-revert.</p>
<p>The &quot;&lt;database&gt;&quot; parameter specifies the database to which to connect, and may also be specified as the &quot;--target&quot; option. It can be target name, a URI, an engine name, or plan file path.</p> <h2>Options</h2>
<dl> 
<dt>&quot;-t&quot;</dt> 
 
<dt>&quot;--target&quot;</dt> 
<dd>The target database to which to connect. This option can be either a URI or the name of a target in the configuration.</dd> 
<dt>&quot;--to-change&quot;</dt> 
 
<dt>&quot;--change&quot;</dt> 
 
<dt>&quot;--to&quot;</dt> 
<dd>Specify the deployment change. Defaults to the last point in the plan. See sqitchchanges for the various ways in which changes can be specified.</dd> 
<dt>&quot;--mode&quot;</dt> 
<dd>Specify the reversion mode to use in case of deploy or verify failure. Possible values are:</dd>
</dl> <dl> 
<dt>&quot;all&quot;</dt> 
<dd>In the event of failure, revert all deployed changes, back to the point at which deployment started. This is the default.</dd> 
<dt>&quot;tag&quot;</dt> 
<dd>In the event of failure, revert all deployed changes to the last successfully-applied tag. If no tags were applied during this deployment, all changes will be reverted to the point at which deployment began.</dd> 
<dt>&quot;change&quot;</dt> 
<dd>In the event of deploy failure, no changes will be reverted; for a verify failure, only the failed change will be reverted.</dd>
</dl> <p>Note that Sqitch assumes that each change is atomic. Therefore, when a deploy script fails, it assumes there is nothing to revert. If a verify script fails, it will of course run the revert script for the failed change.</p> <dl> 
<dt>&quot;--verify&quot;</dt> 
<dd>Verify each change by running its verify script, if there is one. If a verify test fails, the deploy will be considered to have failed and the appropriate reversion will be carried out, depending on the value of &quot;--mode&quot;.</dd> 
<dt>&quot;--no-verify&quot;</dt> 
<dd>Don't verify each change. This is the default.</dd> 
<dt>&quot;-s&quot;</dt> 
 
<dt>&quot;--set&quot;</dt> 
<dd>Set a variable name and value for use by the database engine client, if it supports variables. The format must be &quot;name=value&quot;, e.g., &quot;--set defuser='Homer Simpson'&quot;. Overrides any values loaded from &quot;configuration Variables&quot;.</dd> 
<dt>&quot;--log-only&quot;</dt> 
<dd>Log the changes as if they were deployed, but without actually running the deploy scripts. Useful for an existing database that is being converted to Sqitch, and you need to log changes as deployed because they have been deployed by other means in the past.</dd> 
<dt>&quot;--lock-timeout&quot;</dt> 
<dd> <pre>  sqitch deploy --lock-timeout 600
    </pre> <p>Set the number of seconds for Sqitch to wait to get an exclusive advisory lock on the target database, for engines that support such a lock. This lock prevents other instances of Sqitch from working on the target at the same time, but prevents no other database activity. Defaults to 60.</p> </dd> 
<dt>&quot;--registry&quot;</dt> 
<dd> <pre>  sqitch deploy --registry registry
    </pre> <p>The name of the Sqitch registry schema or database in which sqitch stores its own data.</p> </dd> 
<dt>&quot;--db-client&quot;</dt> 
 
<dt>&quot;--client&quot;</dt> 
<dd> <pre>  sqitch deploy --client /usr/local/pgsql/bin/psql
    </pre> <p>Path to the command-line client for the database engine. Defaults to a client in the current path named appropriately for the database engine.</p> </dd> 
<dt>&quot;-d&quot;</dt> 
 
<dt>&quot;--db-name&quot;</dt> 
<dd> <pre>  sqitch deploy --db-name widgets
  sqitch deploy -d bricolage
    </pre> <p>Name of the database. In general, targets and URIs are preferred, but this option can be used to override the database name in a target.</p> </dd> 
<dt>&quot;-u&quot;</dt> 
 
<dt>&quot;--db-user&quot;</dt> 
 
<dt>&quot;--db-username&quot;</dt> 
<dd> <pre>  sqitch deploy --db-username root
  sqitch deploy --db-user postgres
  sqitch deploy -u Mom
    </pre> <p>User name to use when connecting to the database. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the user name in a target.</p> </dd> 
<dt>&quot;-h&quot;</dt> 
 
<dt>&quot;--db-host&quot;</dt> 
<dd> <pre>  sqitch deploy --db-host db.example.com
  sqitch deploy -h appdb.example.net
    </pre> <p>Host name to use when connecting to the database. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the host name in a target.</p> </dd> 
<dt>&quot;-p&quot;</dt> 
 
<dt>&quot;--db-port&quot;</dt> 
<dd> <pre>  sqitch deploy --db-port 7654
  sqitch deploy -p 5431
    </pre> <p>Port number to connect to. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the port in a target.</p> </dd> 
<dt>&quot;--plan-file&quot;</dt> 
 
<dt>&quot;-f&quot;</dt> 
<dd> <pre>  sqitch deploy --plan-file my.plan
    </pre> <p>Path to the deployment plan file. Overrides target, engine, and core configuration values. Defaults to <i>$top_dir</i><i>/sqitch.plan</i>.</p> </dd>
</dl> <h2>Configuration Variables</h2>
<dl> 
<dt>&quot;deploy.mode&quot;</dt> 
<dd>Deploy mode. The supported values are the same as for the &quot;--mode&quot; option.</dd> 
<dt>&quot;deploy.verify&quot;</dt> 
<dd>Boolean indicating whether or not to verify each change.</dd> 
<dt>&quot;[deploy.variables]&quot;</dt> 
<dd>A section defining database client variables. Useful if your database engine supports variables in scripts, such as PostgreSQL's &quot;psql&quot; variables &lt;https://www.postgresql.org/docs/current/static/app-psql.html#APP-PSQL-INTERPOLATION&gt;, Vertica's &quot;vsql&quot; variables &lt;https://docs.vertica.com/24.2.x/en/connecting-to/using-vsql/variables/&gt;, MySQL's user variables &lt;https://dev.mysql.com/doc/refman/5.6/en/user-variables.html&gt;, SQL*Plus's &quot;DEFINE&quot; variables &lt;https://docs.oracle.com/cd/B19306_01/server.102/b14357/ch12017.htm&gt;, Snowflake's SnowSQL variables &lt;https://docs.snowflake.com/en/user-guide/snowsql-use.html#using-variables&gt;, and ClickHouse's queries with parameters &lt;https://clickhouse.com/docs/interfaces/cli#cli-queries-with-parameters&gt;. <p>May be overridden by &quot;--set&quot; or target and engine configuration. Variables are merged in the following priority order:</p> </dd>
</dl> <dl> 
<dt>&quot;--set&quot;</dt> 
 
<dt>&quot;target.$target.variables&quot;</dt> 
 
<dt>&quot;engine.$engine.variables&quot;</dt> 
 
<dt>&quot;deploy.variables&quot;</dt> 
 
<dt>&quot;core.variables&quot;</dt> 

</dl>  <h2>Sqitch</h2>
<p>Part of the sqitch suite.</p>
