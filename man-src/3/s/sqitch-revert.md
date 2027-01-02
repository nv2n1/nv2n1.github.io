---
title: "sqitch-revert(3)"
name: "sqitch-revert"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-revert/"
description: "sqitch-revert – Revert changes to a database"
---

<p>sqitch-revert - Revert changes to a database</p> <h2>Synopsis</h2>
<pre><code>  sqitch revert [options] [&lt;database&gt;]
  sqitch revert [options] [&lt;database&gt;] &lt;change&gt;
  sqitch revert [options] [&lt;database&gt;] --to-change &lt;change&gt;
  sqitch revert [options] [&lt;database&gt;] --modified</code></pre><h2>Description</h2>
<p>Revert changes to the database. Starting from the current deployment state, changes will be reverted in reverse the order of application. All changes will be reverted unless a change is specified, either via &quot;--to&quot; or with no option flag, in which case changes will be reverted back to that change.</p>
<p>If the database has not been deployed to, or its state already matches the specified change, no changes will be made. If the change appears later in the plan than the currently-deployed state, an error will be returned, along with a suggestion to instead use sqitch-deploy.</p>
<p>The &quot;&lt;database&gt;&quot; parameter specifies the database to which to connect, and may also be specified as the &quot;--target&quot; option. It can be target name, a URI, an engine name, or plan file path.</p> <h3>Attention Git Users</h3>
<p>If you're a git user thinking this is like &quot;git revert&quot;, it's not. &quot;sqitch revert&quot; is more like time travel. It takes your database back to the state it had just after applying the target change. It feels like magic, but it's actually all the time you spent writing revert scripts that finally pays off. Starting from the last change currently deployed, &quot;sqitch revert&quot; runs each revert script in turn until the target change is reached and becomes the last change deployed.</p> <h2>Options</h2>
<dl> 
<dt>&quot;-t&quot;</dt> 
 
<dt>&quot;--target&quot;</dt> 
<dd>The target database to which to connect. This option can be either a URI or the name of a target in the configuration.</dd> 
<dt>&quot;--to-change&quot;</dt> 
 
<dt>&quot;--change&quot;</dt> 
 
<dt>&quot;--to&quot;</dt> 
<dd>Specify the reversion change. Defaults to reverting all changes. See sqitchchanges for the various ways in which changes can be specified.</dd> 
<dt>&quot;-m&quot;</dt> 
 
<dt>&quot;--modified&quot;</dt> 
<dd>Finds the change to revert onto based on modifications to deploy scripts. Reverts the change prior to earliest change with a revised deploy script.</dd> 
<dt>&quot;-s&quot;</dt> 
 
<dt>&quot;--set&quot;</dt> 
<dd>Set a variable name and value for use by the database engine client, if it supports variables. The format must be &quot;name=value&quot;, e.g., &quot;--set defuser='Homer Simpson'&quot;. Overrides any values loaded from &quot;configuration Variables&quot;.</dd> 
<dt>&quot;--log-only&quot;</dt> 
<dd>Log the changes as if they were reverted, but without actually running the revert scripts.</dd> 
<dt>&quot;--lock-timeout&quot;</dt> 
<dd> <pre>  sqitch deploy --lock-timeout 600
    </pre> <p>Set the number of seconds for Sqitch to wait to get an exclusive advisory lock on the target database, for engines that support such a lock. This lock prevents other instances of Sqitch from deploying to the target at the same time, but prevents no other database activity. Defaults to 60.</p> </dd> 
<dt>&quot;-y&quot;</dt> 
<dd>Disable the prompt that normally asks whether or not to execute the revert.</dd> 
<dt>&quot;--registry&quot;</dt> 
<dd> <pre>  sqitch revert --registry registry
    </pre> <p>The name of the Sqitch registry schema or database in which sqitch stores its own data.</p> </dd> 
<dt>&quot;--db-client&quot;</dt> 
 
<dt>&quot;--client&quot;</dt> 
<dd> <pre>  sqitch revert --client /usr/local/pgsql/bin/psql
    </pre> <p>Path to the command-line client for the database engine. Defaults to a client in the current path named appropriately for the database engine.</p> </dd> 
<dt>&quot;-d&quot;</dt> 
 
<dt>&quot;--db-name&quot;</dt> 
<dd> <pre>  sqitch revert --db-name widgets
  sqitch revert -d bricolage
    </pre> <p>Name of the database. In general, targets and URIs are preferred, but this option can be used to override the database name in a target.</p> </dd> 
<dt>&quot;-u&quot;</dt> 
 
<dt>&quot;--db-user&quot;</dt> 
 
<dt>&quot;--db-username&quot;</dt> 
<dd> <pre>  sqitch revert --db-username root
  sqitch revert --db-user postgres
  sqitch revert -u Mom
    </pre> <p>User name to use when connecting to the database. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the user name in a target.</p> </dd> 
<dt>&quot;-h&quot;</dt> 
 
<dt>&quot;--db-host&quot;</dt> 
<dd> <pre>  sqitch revert --db-host db.example.com
  sqitch revert -h appdb.example.net
    </pre> <p>Host name to use when connecting to the database. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the host name in a target.</p> </dd> 
<dt>&quot;-p&quot;</dt> 
 
<dt>&quot;--db-port&quot;</dt> 
<dd> <pre>  sqitch revert --db-port 7654
  sqitch revert -p 5431
    </pre> <p>Port number to connect to. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the port in a target.</p> </dd> 
<dt>&quot;--plan-file&quot;</dt> 
 
<dt>&quot;-f&quot;</dt> 
<dd> <pre>  sqitch revert --plan-file my.plan
    </pre> <p>Path to the deployment plan file. Overrides target, engine, and core configuration values. Defaults to <i>$top_dir</i><i>/sqitch.plan</i>.</p> </dd>
</dl> <h2>Configuration Variables</h2>
<dl> 
<dt>&quot;[deploy.variables]&quot;</dt> 
 
<dt>&quot;[revert.variables]&quot;</dt> 
<dd>A section defining database client variables. The &quot;deploy.variables&quot; configuration is read from the &quot;deploy&quot; command configuration, on the assumption that the values will generally be the same on revert. If they're not, use &quot;revert.variables&quot; to override &quot;deploy.variables&quot;. <p>These variables are useful if your database engine supports variables in scripts, such as PostgreSQL's &quot;psql&quot; variables &lt;https://www.postgresql.org/docs/current/static/app-psql.html#APP-PSQL-INTERPOLATION&gt;, Vertica's &quot;vsql&quot; variables &lt;https://docs.vertica.com/24.2.x/en/connecting-to/using-vsql/variables/&gt;, MySQL's user variables &lt;https://dev.mysql.com/doc/refman/5.6/en/user-variables.html&gt;, SQL*Plus's &quot;DEFINE&quot; variables &lt;https://docs.oracle.com/cd/B19306_01/server.102/b14357/ch12017.htm&gt;, Snowflake's SnowSQL variables &lt;https://docs.snowflake.com/en/user-guide/snowsql-use.html#using-variables&gt;, and ClickHouse's queries with parameters &lt;https://clickhouse.com/docs/interfaces/cli#cli-queries-with-parameters&gt;.</p> <p>May be overridden by &quot;--set&quot; or target and engine configuration. Variables are merged in the following priority order:</p> </dd>
</dl> <dl> 
<dt>&quot;--set&quot;</dt> 
 
<dt>&quot;target.$target.variables&quot;</dt> 
 
<dt>&quot;engine.$engine.variables&quot;</dt> 
 
<dt>&quot;revert.variables&quot;</dt> 
 
<dt>&quot;deploy.variables&quot;</dt> 
 
<dt>&quot;core.variables&quot;</dt> 

</dl> 
<dl> 
<dt>&quot;revert.strict&quot;</dt> 
<dd>A boolean value indicating whether or not the change to revert to must be specified.</dd> 
<dt>&quot;revert.no_prompt&quot;</dt> 
<dd>A boolean value indicating whether or not to disable the prompt before executing the revert. May be overridden by &quot;-y&quot;.</dd> 
<dt>&quot;revert.prompt_accept&quot;</dt> 
<dd>A boolean value indicating whether default reply to the prompt before executing the revert should be &quot;yes&quot; or &quot;no&quot;. Defaults to true, meaning to accept the revert.</dd>
</dl> <h2>Sqitch</h2>
<p>Part of the sqitch suite.</p>
