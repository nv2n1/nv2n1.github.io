---
title: "sqitch-engine(3)"
name: "sqitch-engine"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-engine/"
description: "sqitch-engine – Manage database engine configuration"
---

<p>sqitch-engine - Manage database engine configuration</p> <h2>Synopsis</h2>
<pre><code>  sqitch engine
  sqitch engine [-v | --verbose]
  sqitch engine add &lt;name&gt; [engine-options]
  sqitch engine alter &lt;name&gt; [engine-options]
  sqitch engine remove &lt;name&gt;
  sqitch engine show &lt;name&gt;</code></pre><h2>Description</h2>
<p>Manage the database engines you deploy to. The list of supported engines includes:</p>
<ul> <li>&quot;firebird&quot;</li> <li>&quot;mysql&quot;</li> <li>&quot;oracle&quot;</li> <li>&quot;pg&quot;</li> <li>&quot;sqlite&quot;</li> <li>&quot;vertica&quot;</li> <li>&quot;exasol&quot;</li> <li>&quot;snowflake&quot;</li> <li>&quot;cockroach&quot;</li> <li>&quot;clickhouse&quot;</li>
</ul>
<p>Each engine may have a number of properties:</p>
<dl> 
<dt>&quot;target&quot;</dt> 
<dd>The name or URI of the database target. Note that if the value is a URI, the engine in the URI must match the engine being added or altered. The default is &quot;db:$engine&quot;. See sqitch-target for details on target configuration.</dd> 
<dt>&quot;registry&quot;</dt> 
<dd>The name of the registry schema or database. The default is &quot;sqitch&quot;.</dd> 
<dt>&quot;client&quot;</dt> 
<dd>The command-line client to use. If not specified, each engine looks in the OS Path for an appropriate client.</dd> 
<dt>&quot;top_dir&quot;</dt> 
<dd>The path to the top directory for the engine. This directory generally contains the plan file and subdirectories for deploy, revert, and verify scripts, as well as reworked instances of those scripts. The default is <i>.</i>, the current directory.</dd> 
<dt>&quot;plan_file&quot;</dt> 
<dd>The plan file to use for this engine. The default is &quot;$top_dir/sqitch.plan&quot;.</dd> 
<dt>&quot;deploy_dir&quot;</dt> 
<dd>The path to the deploy directory for the engine. This directory contains all of the deploy scripts referenced by changes in the &quot;plan_file&quot;. The default is &quot;$top_dir/deploy&quot;.</dd> 
<dt>&quot;revert_dir&quot;</dt> 
<dd>The path to the revert directory for the engine. This directory contains all of the revert scripts referenced by changes in the &quot;plan_file&quot;. The default is &quot;$top_dir/revert&quot;.</dd> 
<dt>&quot;verify_dir&quot;</dt> 
<dd>The path to the verify directory for the engine. This directory contains all of the verify scripts referenced by changes in the &quot;plan_file&quot;. The default is &quot;$top_dir/verify&quot;.</dd> 
<dt>&quot;reworked_dir&quot;</dt> 
<dd>The path to the reworked directory for the engine. This directory contains all subdirectories for all reworked scripts referenced by changes in the &quot;plan_file&quot;. The default is $top_dir.</dd> 
<dt>&quot;reworked_deploy_dir&quot;</dt> 
<dd>The path to the reworked deploy directory for the engine. This directory contains all of the reworked deploy scripts referenced by changes in the &quot;plan_file&quot;. The default is &quot;$reworked_dir/deploy&quot;.</dd> 
<dt>&quot;reworked_revert_dir&quot;</dt> 
<dd>The path to the reworked revert directory for the engine. This directory contains all of the reworked revert scripts referenced by changes in the &quot;plan_file&quot;. The default is &quot;$reworked_dir/revert&quot;.</dd> 
<dt>&quot;reworked_verify_dir&quot;</dt> 
<dd>The path to the reworked verify directory for the engine. This directory contains all of the reworked verify scripts referenced by changes in the &quot;plan_file&quot;. The default is &quot;$reworked_dir/verify&quot;.</dd> 
<dt>&quot;extension&quot;</dt> 
<dd>The file name extension to append to change names to create script file names. The default is &quot;sql&quot;.</dd>
</dl>
<p>Each of these overrides the corresponding core configuration -- for example, the &quot;core.target&quot;, &quot;core.plan_file&quot;, &quot;core.registry&quot;, and &quot;core.client&quot; config options.</p> <h2>Options</h2>
<dl> 
<dt>List Option</dt> 

</dl> <dl> 
<dt>&quot;-v&quot;</dt> 
 
<dt>&quot;--verbose&quot;</dt> 
<dd> <pre>  sqitch engine --verbose
    </pre> <p>Be more verbose when listing engines.</p> </dd>
</dl> 
<dl> 
<dt>Add and Alter Options</dt> 

</dl> <dl> 
<dt>&quot;--top-dir&quot;</dt> 
<dd> <pre>  sqitch engine add pg --top-dir sql
    </pre> <p>Specifies the top directory to use for the engine. Typically contains the deployment plan file and the change script directories.</p> </dd> 
<dt>&quot;--plan-file&quot;</dt> 
 
<dt>&quot;-f&quot;</dt> 
<dd> <pre>  sqitch engine add pg --plan-file my.plan
    </pre> <p>Specifies the path to the deployment plan file. Defaults to &quot;$top_dir/sqitch.plan&quot;.</p> </dd> 
<dt>&quot;--extension&quot;</dt> 
<dd> <pre>  sqitch engine add pg --extension ddl
    </pre> <p>Specifies the file name extension to use for change script file names. Defaults to &quot;sql&quot;.</p> </dd> 
<dt>&quot;--dir&quot;</dt> 
<dd> <pre>  sqitch engine add pg --dir deploy=dep --dir revert=rev --dir verify=tst
    </pre> <p>Sets the path to a script directory. May be specified multiple times. Supported keys are:</p> </dd>
</dl> <ul> <li>&quot;deploy&quot;</li> <li>&quot;revert&quot;</li> <li>&quot;verify&quot;</li> <li>&quot;reworked&quot;</li> <li>&quot;reworked_deploy&quot;</li> <li>&quot;reworked_revert&quot;</li> <li>&quot;reworked_verify&quot;</li>
</ul> 
<dl> 
<dt>&quot;--target&quot;</dt> 
<dd> <pre>  sqitch engine add pg --target db:pg:widgets
    </pre> <p>Specifies the name or URI &lt;https://github.com/libwww-perl/uri-db/&gt; of the target database for the engine.</p> </dd> 
<dt>&quot;--registry&quot;</dt> 
<dd> <pre>  sqitch engine add pg --registry meta
    </pre> <p>Specifies the name of the database object where Sqitch's state and history data is stored. Typically a schema name (as in PostgreSQL and Oracle) or a database name (as in SQLite and MySQL). Defaults to &quot;sqitch&quot;.</p> </dd> 
<dt>&quot;--client&quot;</dt> 
<dd> <pre>  sqitch engine add pg --client /usr/local/pgsql/bin/psql
    </pre> <p>Specifies the path to the command-line client for the engine. Defaults to a client in the current path named appropriately for the engine.</p> </dd> 
<dt>&quot;-s&quot;</dt> 
 
<dt>&quot;--set&quot;</dt> 
<dd>Set a variable name and value for use by the database engine client, if it supports variables. The format must be &quot;name=value&quot;, e.g., &quot;--set defuser='Homer Simpson'&quot;.</dd>
</dl>  <h2>Actions</h2>
<p>With no arguments, shows a list of existing engines. Several actions are available to perform operations on the engines.</p> <h3>&quot;add&quot;</h3>
<p>Add an engine named &quot;&lt;name&gt;&quot; for the database at &quot;&lt;uri&gt;&quot;. The &quot;--set&quot; option specifies engine-specific properties. A new plan file and new script script directories will be created if they don't already exist.</p> <h3>&quot;alter&quot;</h3>
<p>Alter an engine named &quot;&lt;name&gt;&quot;. The &quot;--set&quot; option specifies engine-specific properties to set. New script script directories will be created if they don't already exist.</p> <h3>&quot;remove&quot;, &quot;rm&quot;</h3>
<p>Remove the engine named &quot;&lt;name&gt;&quot; from the configuration. The plan file and script directories will not be affected.</p> <h3>&quot;show&quot;</h3>
<p>Gives some information about the engine &quot;&lt;name&gt;&quot;, including the associated properties. Specify multiple engine names to see information for each.</p> <h2>Configuration Variables</h2>
<p>The engines are stored in the configuration file, but the command itself currently relies on no configuration variables.</p> <h2>Sqitch</h2>
<p>Part of the sqitch suite.</p>
