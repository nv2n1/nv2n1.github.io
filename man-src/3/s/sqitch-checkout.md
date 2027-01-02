---
title: "sqitch-checkout(3)"
name: "sqitch-checkout"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-checkout/"
description: "sqitch-checkout – Revert, checkout another VCS branch, and re-deploy changes"
---

<p>sqitch-checkout - Revert, checkout another VCS branch, and re-deploy changes</p> <h2>Synopsis</h2>
<pre><code>  sqitch checkout [options] [&lt;database&gt;] &lt;branch&gt;</code></pre><h2>Description</h2>
<p>Checkout another branch in your project's VCS (such as git &lt;https://git-scm.org/&gt;), while performing the necessary database changes to update your database for the new branch.</p>
<p>More specifically, the &quot;checkout&quot; command compares the plan in the current branch to that in the branch to check out, identifies the last common changes between them, reverts to that change as if &quot;sqitch revert&quot; was called (unless there have been no changes deployed since that change), checks out the new branch, and then deploys all changes as if &quot;sqitch deploy&quot; had been called.</p>
<p>If the VCS is already on the specified branch, nothing will be done.</p>
<p>The &quot;&lt;database&gt;&quot; parameter specifies the database to which to connect, and may also be specified as the &quot;--target&quot; option. It can be target name, a URI, an engine name, or plan file path.</p> <h2>Options</h2>
<dl> 
<dt>&quot;-t&quot;</dt> 
 
<dt>&quot;--target&quot;</dt> 
<dd>The target database to which to connect. This option can be either a URI or the name of a target in the configuration.</dd> 
<dt>&quot;--mode&quot;</dt> 
<dd>Specify the reversion mode to use in case of failure. Possible values are:</dd>
</dl> <dl> 
<dt>&quot;all&quot;</dt> 
<dd>In the event of failure, revert all deployed changes, back to the point at which deployment started. This is the default.</dd> 
<dt>&quot;tag&quot;</dt> 
<dd>In the event of failure, revert all deployed changes to the last successfully-applied tag. If no tags were applied during this deployment, all changes will be reverted to the point at which deployment began.</dd> 
<dt>&quot;change&quot;</dt> 
<dd>In the event of failure, no changes will be reverted. This is on the assumption that a change is atomic, and thus may may be deployed again.</dd>
</dl> 
<dl> 
<dt>&quot;--verify&quot;</dt> 
<dd>Verify each change by running its verify script, if there is one. If a verify test fails, the deploy will be considered to have failed and the appropriate reversion will be carried out, depending on the value of &quot;--mode&quot;.</dd> 
<dt>&quot;--no-verify&quot;</dt> 
<dd>Don't verify each change. This is the default.</dd> 
<dt>&quot;-s&quot;</dt> 
 
<dt>&quot;--set&quot;</dt> 
<dd>Set a variable name and value for use by the database engine client, if it supports variables. The format must be &quot;name=value&quot;, e.g., &quot;--set defuser='Homer Simpson'&quot;. Overrides any values loaded from &quot;Configuration Variables&quot;.</dd> 
<dt>&quot;-e&quot;</dt> 
 
<dt>&quot;--set-deploy&quot;</dt> 
<dd>Set a variable name and value for use by the database engine client when deploying, if it supports variables. The format must be &quot;name=value&quot;, e.g., &quot;--set defuser='Homer Simpson'&quot;. Overrides any values from &quot;--set&quot; or values loaded from &quot;Configuration Variables&quot;.</dd> 
<dt>&quot;-r&quot;</dt> 
 
<dt>&quot;--set-revert&quot;</dt> 
<dd>Sets a variable name to be used by the database engine client during when reverting, if it supports variables. The format must be &quot;name=value&quot;, e.g., &quot;--set defuser='Homer Simpson'&quot;. Overrides any values from &quot;--set&quot; or values loaded from &quot;Configuration Variables&quot;.</dd> 
<dt>&quot;--log-only&quot;</dt> 
<dd>Log the changes as if they were deployed, but without actually running the deploy scripts. Useful for an existing database that is being converted to Sqitch, and you need to log changes as deployed because they have been deployed by other means in the past.</dd> 
<dt>&quot;--lock-timeout&quot;</dt> 
<dd> <pre>  sqitch checkout --lock-timeout 600
    </pre> <p>Set the number of seconds for Sqitch to wait to get an exclusive advisory lock on the target database, for engines that support such a lock. This lock prevents other instances of Sqitch from working on the target at the same time, but prevents no other database activity. Defaults to 60.</p> </dd> 
<dt>&quot;-y&quot;</dt> 
<dd>Disable the prompt that normally asks whether or not to execute the revert.</dd> 
<dt>&quot;--registry&quot;</dt> 
<dd> <pre>  sqitch checkout --registry registry
    </pre> <p>The name of the Sqitch registry schema or database in which sqitch stores its own data.</p> </dd> 
<dt>&quot;--db-client&quot;</dt> 
 
<dt>&quot;--client&quot;</dt> 
<dd> <pre>  sqitch checkout --client /usr/local/pgsql/bin/psql
    </pre> <p>Path to the command-line client for the database engine. Defaults to a client in the current path named appropriately for the database engine.</p> </dd> 
<dt>&quot;-d&quot;</dt> 
 
<dt>&quot;--db-name&quot;</dt> 
<dd> <pre>  sqitch checkout --db-name widgets
  sqitch checkout -d bricolage
    </pre> <p>Name of the database. In general, targets and URIs are preferred, but this option can be used to override the database name in a target.</p> </dd> 
<dt>&quot;-u&quot;</dt> 
 
<dt>&quot;--db-user&quot;</dt> 
 
<dt>&quot;--db-username&quot;</dt> 
<dd> <pre>  sqitch checkout --db-username root
  sqitch checkout --db-user postgres
  sqitch checkout -u Mom
    </pre> <p>User name to use when connecting to the database. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the user name in a target.</p> </dd> 
<dt>&quot;-h&quot;</dt> 
 
<dt>&quot;--db-host&quot;</dt> 
<dd> <pre>  sqitch checkout --db-host db.example.com
  sqitch checkout -h appdb.example.net
    </pre> <p>Host name to use when connecting to the database. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the host name in a target.</p> </dd> 
<dt>&quot;-p&quot;</dt> 
 
<dt>&quot;--db-port&quot;</dt> 
<dd> <pre>  sqitch checkout --db-port 7654
  sqitch checkout -p 5431
    </pre> <p>Port number to connect to. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the port in a target.</p> </dd> 
<dt>&quot;--plan-file&quot;</dt> 
 
<dt>&quot;-f&quot;</dt> 
<dd> <pre>  sqitch checkout --plan-file my.plan
    </pre> <p>Path to the deployment plan file. Overrides target, engine, and core configuration values. Defaults to <i>$top_dir</i><i>/sqitch.plan</i>.</p> </dd>
</dl> <h2>Configuration Variables</h2>
<dl> 
<dt>&quot;[deploy.variables]&quot;</dt> 
 
<dt>&quot;[revert.variables]&quot;</dt> 
<dd>A section defining database client variables. These variables are useful if your database engine supports variables in scripts, such as PostgreSQL's &quot;psql&quot; variables &lt;https://www.postgresql.org/docs/current/static/app-psql.html#APP-PSQL-INTERPOLATION&gt;, Vertica's &quot;vsql&quot; variables &lt;https://docs.vertica.com/24.2.x/en/connecting-to/using-vsql/variables/&gt;, MySQL's user variables &lt;https://dev.mysql.com/doc/refman/5.6/en/user-variables.html&gt;, SQL*Plus's &quot;DEFINE&quot; variables &lt;https://docs.oracle.com/cd/B19306_01/server.102/b14357/ch12017.htm&gt;, Snowflake's SnowSQL variables &lt;https://docs.snowflake.com/en/user-guide/snowsql-use.html#using-variables&gt;, and ClickHouse's queries with parameters &lt;https://clickhouse.com/docs/interfaces/cli#cli-queries-with-parameters&gt;. <p>May be overridden by &quot;--set&quot;, &quot;--set-deploy&quot;, &quot;--set-revert&quot;, or target and engine configuration. Variables are merged in the following priority order:</p> </dd>
</dl> <dl> 
<dt>&quot;--set-revert&quot;</dt> 
<dd>Used only while reverting changes.</dd> 
<dt>&quot;--set-deploy&quot;</dt> 
<dd>Used only while deploying changes.</dd> 
<dt>&quot;--set&quot;</dt> 
<dd>Used while reverting and deploying changes.</dd> 
<dt>&quot;target.$target.variables&quot;</dt> 
<dd>Used while reverting and deploying changes.</dd> 
<dt>&quot;engine.$engine.variables&quot;</dt> 
<dd>Used while reverting and deploying changes.</dd> 
<dt>&quot;revert.variables&quot;</dt> 
<dd>Used only while reverting changes.</dd> 
<dt>&quot;deploy.variables&quot;</dt> 
<dd>Used while reverting and deploying changes.</dd> 
<dt>&quot;core.variables&quot;</dt> 
<dd>Used while reverting and deploying changes.</dd>
</dl> 
<dl> 
<dt>&quot;checkout.verify&quot;</dt> 
 
<dt>&quot;deploy.verify&quot;</dt> 
<dd>Boolean indicating whether or not to verify each change after deploying it.</dd> 
<dt>&quot;checkout.mode&quot;</dt> 
 
<dt>&quot;deploy.mode&quot;</dt> 
<dd>Deploy mode. The supported values are the same as for the &quot;--mode&quot; option.</dd> 
<dt>&quot;checkout.no_prompt&quot;</dt> 
 
<dt>&quot;revert.no_prompt&quot;</dt> 
<dd>A boolean value indicating whether or not to disable the prompt before executing the revert. The &quot;checkout.no_prompt&quot; variable takes precedence over &quot;revert.no_prompt&quot;, and both may of course be overridden by &quot;-y&quot;.</dd> 
<dt>&quot;checkout.prompt_accept&quot;</dt> 
 
<dt>&quot;revert.prompt_accept&quot;</dt> 
<dd>A boolean value indicating whether default reply to the prompt before executing the revert should be &quot;yes&quot; or &quot;no&quot;. The &quot;checkout.prompt_accept&quot; variable takes precedence over &quot;revert.prompt_accept&quot;, and both default to true, meaning to accept the revert.</dd> 
<dt>&quot;checkout.strict&quot;</dt> 
 
<dt>&quot;revert.strict&quot;</dt> 
<dd>A boolean value that, when true, disables the &quot;checkout&quot; command. The &quot;checkout.strict&quot; variable takes precedence over &quot;revert.strict&quot;. <p>When the checkout command is disabled, use the &quot;deploy&quot; and &quot;revert&quot; commands directly.</p> </dd>
</dl> <h2>Sqitch</h2>
<p>Part of the sqitch suite.</p>
