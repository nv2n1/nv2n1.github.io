---
title: "sqitch-rebase(3)"
name: "sqitch-rebase"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-rebase/"
description: "sqitch-rebase – Revert and redeploy database changes"
---

<p>sqitch-rebase - Revert and redeploy database changes</p> <h2>Synopsis</h2>
<pre><code>  sqitch rebase [options] [&lt;database&gt;]
  sqitch rebase [options] [&lt;database&gt;] --onto-change &lt;change&gt;
  sqitch rebase [options] [&lt;database&gt;] --onto-change &lt;change&gt; --upto-change &lt;change&gt;
  sqitch rebase [options] [&lt;database&gt;] &lt;change&gt;
  sqitch rebase [options] [&lt;database&gt;] &lt;change&gt; --upto-change &lt;change&gt;
  sqitch rebase [options] [&lt;database&gt;] &lt;change&gt; &lt;change&gt;
  sqitch rebase [options] [&lt;database&gt;] --modified
  sqitch rebase [options] [&lt;database&gt;] --modified --upto-change &lt;change&gt;</code></pre><h2>Description</h2>
<p>Revert and redeploy changes to the database. It's effectively a shortcut for running &quot;sqitch revert&quot; and &quot;sqitch deploy&quot; in succession.</p>
<p>More specifically, starting from the current deployment state, changes will be reverted in reverse the order of application. All changes will be reverted unless a change is specified, either via &quot;--onto&quot; or with no option flag, in which case changes will be reverted back to that change. If nothing needs to be reverted, a message will be emitted explaining why and nothing will be reverted.</p>
<p>Once the revert finishes, changes will be deployed starting from the deployed state through the rest of the deployment plan. They will run to the latest change in the plan, unless a change is specified, either via &quot;--upto&quot; or with no option flag, in which case changes will be deployed up-to and including that change.</p>
<p>If the database has not been deployed to, or its state already matches the specified change, no reverts will be run. And if, at that point, the database is up-to-date, no deploys will be run.</p>
<p>The &quot;&lt;database&gt;&quot; parameter specifies the database to which to connect, and may also be specified as the &quot;--target&quot; option. It can be target name, a URI, an engine name, or plan file path.</p> <h2>Options</h2>
<dl> 
<dt>&quot;-t&quot;</dt> 
 
<dt>&quot;--target&quot;</dt> 
<dd>The target database to which to connect. This option can be either a URI or the name of a target in the configuration.</dd> 
<dt>&quot;--onto-change&quot;</dt> 
 
<dt>&quot;--onto&quot;</dt> 
<dd>Specify the reversion change. Defaults to reverting all changes. See sqitchchanges for the various ways in which changes can be specified.</dd> 
<dt>&quot;--upto-change&quot;</dt> 
 
<dt>&quot;--upto&quot;</dt> 
<dd>Specify the deployment change. Defaults to the last point in the plan. See sqitchchanges for the various ways in which changes can be specified.</dd> 
<dt>&quot;-m&quot;</dt> 
 
<dt>&quot;--modified&quot;</dt> 
<dd>Finds the change to revert onto based on modifications to deploy scripts. Reverts the change prior to earliest change with a revised deploy script. Handy for quick rebases during iterative development cycles.</dd> 
<dt>&quot;--mode&quot;</dt> 
<dd>Specify the reversion mode to use in case of deploy failure. Possible values are:</dd>
</dl> <dl> 
<dt>&quot;all&quot;</dt> 
<dd>In the event of failure, revert all deployed changes, back to &quot;--onto-change&quot;. This is the default.</dd> 
<dt>&quot;tag&quot;</dt> 
<dd>In the event of failure, revert all deployed changes to the last successfully-applied tag. If no tags were applied, all changes will be reverted to &quot;--onto-change&quot;.</dd> 
<dt>&quot;change&quot;</dt> 
<dd>In the event of failure, no changes will be reverted. This is on the assumption that a change is atomic, and thus may may be deployed again.</dd>
</dl> 
<dl> 
<dt>&quot;--verify&quot;</dt> 
<dd>Verify each change by running its verify script, if there is one, immediate after deploying it. If a verify test fails, the deploy will be considered to have failed and the appropriate reversion will be carried out, depending on the value of &quot;--mode&quot;.</dd> 
<dt>&quot;--no-verify&quot;</dt> 
<dd>Don't verify each change. This is the default.</dd> 
<dt>&quot;-s&quot;</dt> 
 
<dt>&quot;--set&quot;</dt> 
<dd>Set a variable name and value for use by the database engine client, if it supports variables. The format must be &quot;name=value&quot;, e.g., &quot;--set defuser='Homer Simpson'&quot;. Overrides any values loaded from &quot;configuration Variables&quot;.</dd> 
<dt>&quot;-e&quot;</dt> 
 
<dt>&quot;--set-deploy&quot;</dt> 
<dd>Set a variable name and value for use by the database engine client when deploying, if it supports variables. The format must be &quot;name=value&quot;, e.g., &quot;--set defuser='Homer Simpson'&quot;. Overrides any values from &quot;--set&quot; or values loaded from &quot;configuration Variables&quot;.</dd> 
<dt>&quot;-r&quot;</dt> 
 
<dt>&quot;--set-revert&quot;</dt> 
<dd>Sets a variable name to be used by the database engine client during when reverting, if it supports variables. The format must be &quot;name=value&quot;, e.g., &quot;--set defuser='Homer Simpson'&quot;. Overrides any values from &quot;--set&quot; or values loaded from &quot;configuration Variables&quot;.</dd> 
<dt>&quot;--log-only&quot;</dt> 
<dd>Log the changes as if they were deployed and reverted, but without actually running the deploy and revert scripts.</dd> 
<dt>&quot;--lock-timeout&quot;</dt> 
<dd> <pre>  sqitch rebase --lock-timeout 600
    </pre> <p>Set the number of seconds for Sqitch to wait to get an exclusive advisory lock on the target database, for engines that support such a lock. This lock prevents other instances of Sqitch from working on the target at the same time, but prevents no other database activity. Defaults to 60.</p> </dd> 
<dt>&quot;-y&quot;</dt> 
<dd>Disable the prompt that normally asks whether or not to execute the revert.</dd> 
<dt>&quot;--registry&quot;</dt> 
<dd> <pre>  sqitch rebase --registry registry
    </pre> <p>The name of the Sqitch registry schema or database in which sqitch stores its own data.</p> </dd> 
<dt>&quot;--db-client&quot;</dt> 
 
<dt>&quot;--client&quot;</dt> 
<dd> <pre>  sqitch rebase --client /usr/local/pgsql/bin/psql
    </pre> <p>Path to the command-line client for the database engine. Defaults to a client in the current path named appropriately for the database engine.</p> </dd> 
<dt>&quot;-d&quot;</dt> 
 
<dt>&quot;--db-name&quot;</dt> 
<dd> <pre>  sqitch rebase --db-name widgets
  sqitch rebase -d bricolage
    </pre> <p>Name of the database. In general, targets and URIs are preferred, but this option can be used to override the database name in a target.</p> </dd> 
<dt>&quot;-u&quot;</dt> 
 
<dt>&quot;--db-user&quot;</dt> 
 
<dt>&quot;--db-username&quot;</dt> 
<dd> <pre>  sqitch rebase --db-username root
  sqitch rebase --db-user postgres
  sqitch rebase -u Mom
    </pre> <p>User name to use when connecting to the database. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the user name in a target.</p> </dd> 
<dt>&quot;-h&quot;</dt> 
 
<dt>&quot;--db-host&quot;</dt> 
<dd> <pre>  sqitch rebase --db-host db.example.com
  sqitch rebase -h appdb.example.net
    </pre> <p>Host name to use when connecting to the database. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the host name in a target.</p> </dd> 
<dt>&quot;-p&quot;</dt> 
 
<dt>&quot;--db-port&quot;</dt> 
<dd> <pre>  sqitch rebase --db-port 7654
  sqitch rebase -p 5431
    </pre> <p>Port number to connect to. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the port in a target.</p> </dd> 
<dt>&quot;--plan-file&quot;</dt> 
 
<dt>&quot;-f&quot;</dt> 
<dd> <pre>  sqitch rebase --plan-file my.plan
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
<dt>&quot;rebase.verify&quot;</dt> 
 
<dt>&quot;deploy.verify&quot;</dt> 
<dd>Boolean indicating whether or not to verify each change after deploying it.</dd> 
<dt>&quot;rebase.mode&quot;</dt> 
 
<dt>&quot;deploy.mode&quot;</dt> 
<dd>Deploy mode. The supported values are the same as for the &quot;--mode&quot; option.</dd> 
<dt>&quot;rebase.no_prompt&quot;</dt> 
 
<dt>&quot;revert.no_prompt&quot;</dt> 
<dd>A boolean value indicating whether or not to disable the prompt before executing the revert. The &quot;rebase.no_prompt&quot; variable takes precedence over &quot;revert.no_prompt&quot;, and both may of course be overridden by &quot;-y&quot;.</dd> 
<dt>&quot;rebase.prompt_accept&quot;</dt> 
 
<dt>&quot;revert.prompt_accept&quot;</dt> 
<dd>A boolean value indicating whether default reply to the prompt before executing the revert should be &quot;yes&quot; or &quot;no&quot;. The &quot;rebase.prompt_accept&quot; variable takes precedence over &quot;revert.prompt_accept&quot;, and both default to true, meaning to accept the revert by default.</dd> 
<dt>&quot;rebase.strict&quot;</dt> 
 
<dt>&quot;revert.strict&quot;</dt> 
<dd>A boolean value that, when true, disables the &quot;revert&quot; command. The &quot;revert.strict&quot; variable takes precedence over &quot;revert.strict&quot;.</dd>
</dl> <h2>Sqitch</h2>
<p>Part of the sqitch suite.</p>
