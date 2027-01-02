---
title: "sqitch-target(3)"
name: "sqitch-target"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-target/"
description: "sqitch-target – Manage target database configuration"
---

<p>sqitch-target - Manage target database configuration</p> <h2>Synopsis</h2>
<pre><code>  sqitch target
  sqitch target [-v | --verbose]
  sqitch target add &lt;name&gt; &lt;uri&gt; [-s &lt;property&gt;=&lt;value&gt; ...]
  sqitch target alter &lt;name&gt; [-s &lt;property&gt;=&lt;value&gt; ...]
  sqitch target remove &lt;name&gt;
  sqitch target rename &lt;old&gt; &lt;new&gt;
  sqitch target show &lt;name&gt; [...]</code></pre><h2>Description</h2>
<p>Manage the set of databases (&quot;targets&quot;) you deploy to. Each target may have a number of properties:</p>
<dl> 
<dt>&quot;uri&quot;</dt> 
<dd>The database connection URI for the target. Required. Its format is:  <pre>  db:engine:[dbname]
  db:engine:[//[user[:password]@][host][:port]/][dbname][?params][#fragment]
    </pre> <p>Some examples:</p> </dd>
</dl> <dl> 
<dt>&quot;db:sqlite:widgets.db&quot;</dt> 
 
<dt>&quot;db:pg://dba@example.net/blanket&quot;</dt> 
 
<dt>&quot;db:mysql://db.example.com/&quot;</dt> 
 
<dt>&quot;db:firebird://localhost//tmp/test.fdb&quot;</dt> 
 
<dt>&quot;db:clickhouse://default@localhost/default?Driver=ClickHouse&quot;</dt> 

</dl> <p>Note that, as with any URI or URL, special characters must be URL encoded &lt;https://en.wikipedia.org/wiki/URL_encoding&gt;. For example, when a username contains a reserved character, such as the &quot;|&quot; in &quot;ro|michelle&quot;, it must be percent-encoded as %7c:</p>

<pre>  db:pg://ro%7Cmichelle@examle.org/inventory
</pre>
<p>The rules are even more strict for query parameters, as often used by for ODBC connections. For example, when using a Snowflake identifier &lt;https://docs.snowflake.com/en/sql-reference/identifiers-syntax#double-quoted-identifiers&gt; with special characters, such as a warehouse name with a &quot;.&quot;, such as &quot;sqitch.dev&quot;, the identifier must be double-quoted --- and double quote are reserved characters in URIs, so must be encoded as %22.</p>

<pre>  db:snowflake://example/flipr?Driver=Snowflake;warehouse=%22sqitch.dev%22
</pre>
<p>See URL encoding &lt;https://en.wikipedia.org/wiki/URL_encoding&gt; for details. and the DB URI Draft &lt;https://github.com/libwww-perl/uri-db&gt; for in-depth information on database URIs in general.</p> <dl> 
<dt>&quot;registry&quot;</dt> 
<dd>The name of the registry schema or database. The default is &quot;sqitch&quot;.</dd> 
<dt>&quot;client&quot;</dt> 
<dd>The command-line client to use. If not specified, each engine looks in the OS Path for an appropriate client.</dd> 
<dt>&quot;top_dir&quot;</dt> 
<dd>The path to the top directory for the target. This directory generally contains the plan file and subdirectories for deploy, revert, and verify scripts, as well as reworked instances of those scripts. The default is <i>.</i>, the current directory.</dd> 
<dt>&quot;plan_file&quot;</dt> 
<dd>The plan file to use for this target. The default is &quot;$top_dir/sqitch.plan&quot;.</dd> 
<dt>&quot;deploy_dir&quot;</dt> 
<dd>The path to the deploy directory for the target. This directory contains all of the deploy scripts referenced by changes in the &quot;plan_file&quot;. The default is &quot;$top_dir/deploy&quot;.</dd> 
<dt>&quot;revert_dir&quot;</dt> 
<dd>The path to the revert directory for the target. This directory contains all of the revert scripts referenced by changes in the &quot;plan_file&quot;. The default is &quot;$top_dir/revert&quot;.</dd> 
<dt>&quot;verify_dir&quot;</dt> 
<dd>The path to the verify directory for the target. This directory contains all of the verify scripts referenced by changes in the &quot;plan_file&quot;. The default is &quot;$top_dir/verify&quot;.</dd> 
<dt>&quot;reworked_dir&quot;</dt> 
<dd>The path to the reworked directory for the target. This directory contains all subdirectories for all reworked scripts referenced by changes in the &quot;plan_file&quot;. The default is $top_dir.</dd> 
<dt>&quot;reworked_deploy_dir&quot;</dt> 
<dd>The path to the reworked deploy directory for the target. This directory contains all of the reworked deploy scripts referenced by changes in the &quot;plan_file&quot;. The default is &quot;$reworked_dir/deploy&quot;.</dd> 
<dt>&quot;reworked_revert_dir&quot;</dt> 
<dd>The path to the reworked revert directory for the target. This directory contains all of the reworked revert scripts referenced by changes in the &quot;plan_file&quot;. The default is &quot;$reworked_dir/revert&quot;.</dd> 
<dt>&quot;reworked_verify_dir&quot;</dt> 
<dd>The path to the reworked verify directory for the target. This directory contains all of the reworked verify scripts referenced by changes in the &quot;plan_file&quot;. The default is &quot;$reworked_dir/verify&quot;.</dd> 
<dt>&quot;extension&quot;</dt> 
<dd>The file name extension to append to change names to create script file names. The default is &quot;sql&quot;.</dd>
</dl>
<p>Each of these overrides the corresponding engine-specific configuration managed by engine.</p> <h2>Options</h2>
<dl> 
<dt>List Option</dt> 

</dl> <dl> 
<dt>&quot;-v&quot;</dt> 
 
<dt>&quot;--verbose&quot;</dt> 
<dd> <pre>  sqitch target --verbose
    </pre> <p>Be more verbose when listing targets.</p> </dd>
</dl> 
<dl> 
<dt>Add and Alter Options</dt> 

</dl> <dl> 
<dt>&quot;--uri&quot;</dt> 
<dd> <pre>  sqitch target add devwidgets --uri db:pg:widgets
    </pre> <p>Specifies the URI &lt;https://github.com/libwww-perl/uri-db/&gt; of the target database.</p> </dd> 
<dt>&quot;--top-dir&quot;</dt> 
<dd> <pre>  sqitch target add devwidgets --top-dir sql
    </pre> <p>Specifies the top directory to use for the target. Typically contains the deployment plan file and the change script directories.</p> </dd> 
<dt>&quot;--plan-file&quot;</dt> 
 
<dt>&quot;-f&quot;</dt> 
<dd> <pre>  sqitch target add devwidgets --plan-file my.plan
    </pre> <p>Specifies the path to the deployment plan file. Defaults to &quot;$top_dir/sqitch.plan&quot;.</p> </dd> 
<dt>&quot;--extension&quot;</dt> 
<dd> <pre>  sqitch target add devwidgets --extension ddl
    </pre> <p>Specifies the file name extension to use for change script file names. Defaults to &quot;sql&quot;.</p> </dd> 
<dt>&quot;--dir&quot;</dt> 
<dd> <pre>  sqitch target add devwidgets --dir deploy=dep --dir revert=rev --dir verify=tst
    </pre> <p>Sets the path to a script directory. May be specified multiple times. Supported keys are:</p> </dd>
</dl> <ul> <li>&quot;deploy&quot;</li> <li>&quot;revert&quot;</li> <li>&quot;verify&quot;</li> <li>&quot;reworked&quot;</li> <li>&quot;reworked_deploy&quot;</li> <li>&quot;reworked_revert&quot;</li> <li>&quot;reworked_verify&quot;</li>
</ul> 
<dl> 
<dt>&quot;--registry&quot;</dt> 
<dd> <pre>  sqitch target add devwidgets --registry meta
    </pre> <p>Specifies the name of the database object where Sqitch's state and history data is stored. Typically a schema name (as in PostgreSQL and Oracle) or a database name (as in SQLite and MySQL). Defaults to &quot;sqitch&quot;.</p> </dd> 
<dt>&quot;--client&quot;</dt> 
<dd> <pre>  sqitch target add devwidgets --client /usr/local/pgsql/bin/psql
    </pre> <p>Specifies the path to the command-line client for the target. Defaults to a client in the current path named appropriately for the engine specified by the URI.</p> </dd> 
<dt>&quot;-s&quot;</dt> 
 
<dt>&quot;--set&quot;</dt> 
<dd>Set a variable name and value for use by the database engine client, if it supports variables. The format must be &quot;name=value&quot;, e.g., &quot;--set defuser='Homer Simpson'&quot;.</dd>
</dl>  <h2>Actions</h2>
<p>With no arguments, shows a list of existing targets. Several actions are available to perform operations on the targets.</p> <h3>&quot;add&quot;</h3>
<p>Add a target named &quot;&lt;name&gt;&quot; for the database at &quot;&lt;uri&gt;&quot;. The &quot;--set&quot; option specifies target-specific properties. A new plan file and new script script directories will be created if they don't already exist.</p> <h3>&quot;alter&quot;</h3>
<p>Alter target named &quot;&lt;name&gt;&quot;. The &quot;--set&quot; option specifies engine-specific properties to set. New script script directories will be created if they don't already exist.</p> <h3>&quot;remove&quot;, &quot;rm&quot;</h3>
<p>Remove the target named &quot;&lt;name&gt;&quot;. The plan file and script directories will not be affected.</p> <h3>&quot;rename&quot;</h3>
<p>Rename the target named &quot;&lt;old&gt;&quot; to &quot;&lt;new&gt;&quot;.</p> <h3>&quot;show&quot;</h3>
<p>Gives some information about the target &quot;&lt;name&gt;&quot;, including the associated properties. Specify multiple target names to see information for each.</p> <h2>Configuration Variables</h2>
<p>The targets are stored in the configuration file, but the command itself currently relies on no configuration variables.</p> <h2>Sqitch</h2>
<p>Part of the sqitch suite.</p>
