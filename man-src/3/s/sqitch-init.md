---
title: "sqitch-init(3)"
name: "sqitch-init"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-init/"
description: "sqitch-init – Create a new Sqitch project"
---

<p>sqitch-init - Create a new Sqitch project</p> <h2>Synopsis</h2>
<pre><code>  sqitch init &lt;project&gt;
  sqitch init &lt;project&gt; --uri &lt;uri&gt;</code></pre><h2>Description</h2>
<p>This command creates an new Sqitch project -- basically a <i>sqitch.conf</i> file, a <i>sqitch.plan</i> file, and <i>deploy</i>, <i>revert</i>, and <i>verify</i> subdirectories.</p>
<p>Running sqitch init in an existing project is safe. It will not overwrite things that are already there.</p> <h2>Options</h2>
<dl> 
<dt>&quot;--uri&quot;</dt> 
<dd> <pre>  sqitch init widgets --uri https://github.com/me/wigets
    </pre> <p>Optional URI to associate with the project. If present, the URI will be written to the project plan and used for added uniqueness in hashed object IDs, as well as to prevent the deployment of another project with the same name but different URI.</p> </dd> 
<dt>&quot;--engine&quot;</dt> 
<dd> <pre>  sqitch init widgets --engine pg
    </pre> <p>Specifies the default database engine to use in the project. Supported engines include:</p> </dd>
</dl> <ul> <li>&quot;pg&quot; - &quot;pg&quot; - PostgreSQL &lt;https://postgresql.org/&gt;, Postgres-XC &lt;https://sourceforge.net/projects/postgres-xc/&gt;, and YugabyteDB &lt;https://www.yugabyte.com/yugabytedb/&gt;</li> <li>&quot;sqlite&quot; - SQLite &lt;https://sqlite.org/&gt;</li> <li>&quot;oracle&quot; - Oracle &lt;https://www.oracle.com/us/products/database/&gt;</li> <li>&quot;mysql&quot; - MySQL &lt;https://dev.mysql.com/&gt; and MariaDB &lt;https://mariadb.com/&gt;</li> <li>&quot;firebird&quot; - Firebird &lt;https://www.firebirdsql.org/&gt;</li> <li>&quot;vertica&quot; - Vertica &lt;https://my.vertica.com/&gt;</li> <li>&quot;exasol&quot; - Exasol &lt;https://www.exasol.com/&gt;</li> <li>&quot;snowflake&quot; - Snowflake &lt;https://www.snowflake.net/&gt;</li> <li>&quot;cockroach&quot; - CockroachDB &lt;https://www.cockroachlabs.com/product/&gt;</li> <li>&quot;clickhouse&quot; - ClickHouse &lt;https://www.clickhouse.com/clickhouse/&gt;</li>
</ul> 
<dl> 
<dt>&quot;--top-dir&quot;</dt> 
<dd> <pre>  sqitch init widgets --top-dir sql
    </pre> <p>Specifies the top directory to use for the project. Typically contains the deployment plan file and the change script directories.</p> </dd> 
<dt>&quot;--plan-file&quot;</dt> 
 
<dt>&quot;-f&quot;</dt> 
<dd> <pre>  sqitch init widgets --plan-file my.plan
    </pre> <p>Specifies the path to the deployment plan file. Defaults to &quot;$top_dir/sqitch.plan&quot;.</p> </dd> 
<dt>&quot;--extension&quot;</dt> 
<dd> <pre>  sqitch init widgets --extension ddl
    </pre> <p>Specifies the file name extension to use for change script file names. Defaults to &quot;sql&quot;.</p> </dd> 
<dt>&quot;--dir&quot;</dt> 
<dd> <pre>  sqitch init widgets --dir deploy=dep --dir revert=rev --dir verify=tst
    </pre> <p>Sets the path to a script directory. May be specified multiple times. Supported keys are:</p> </dd>
</dl> <ul> <li>&quot;deploy&quot;</li> <li>&quot;revert&quot;</li> <li>&quot;verify&quot;</li> <li>&quot;reworked&quot;</li> <li>&quot;reworked_deploy&quot;</li> <li>&quot;reworked_revert&quot;</li> <li>&quot;reworked_verify&quot;</li>
</ul> 
<dl> 
<dt>&quot;--target&quot;</dt> 
<dd> <pre>  sqitch init widgets --target db:pg:widgets
    </pre> <p>Specifies the name or URI &lt;https://github.com/libwww-perl/uri-db/&gt; of the default target database. If specified as a name, the default URI for the target will be &quot;db:$engine:&quot;.</p> </dd> 
<dt>&quot;--registry&quot;</dt> 
<dd> <pre>  sqitch init widgets --registry meta
    </pre> <p>Specifies the name of the database object where Sqitch's state and history data is stored. Typically a schema name (as in PostgreSQL and Oracle) or a database name (as in SQLite and MySQL). Defaults to &quot;sqitch&quot;.</p> </dd> 
<dt>&quot;--client&quot;</dt> 
<dd> <pre>  sqitch init widgets --client /usr/local/pgsql/bin/psql
    </pre> <p>Specifies the path to the command-line client for the database engine. Defaults to a client in the current path named appropriately for the specified engine.</p> </dd>
</dl> <h2>Configuration</h2>
<p>The most important thing &quot;sqitch init&quot; does is create the project plan file, <i>sqitch.conf</i>. The options determine what gets written to the file:</p>
<dl> 
<dt>&quot;--engine&quot;</dt> 
<dd>Sets the &quot;core.engine&quot; configuration variable.</dd> 
<dt>&quot;--top-dir&quot;</dt> 
<dd>Sets the &quot;core.top_dir&quot; configuration variable.</dd> 
<dt>&quot;--plan-file&quot;</dt> 
 
<dt>&quot;-f&quot;</dt> 
<dd>Sets the &quot;core.plan_file&quot; configuration variable.</dd> 
<dt>&quot;--extension&quot;</dt> 
<dd>Sets the &quot;core.extension&quot; configuration variable.</dd> 
<dt>&quot;--dir&quot;</dt> 
<dd>Sets the following configuration variables:</dd>
</dl> <ul> <li>&quot;deploy&quot; sets &quot;core.deploy_dir&quot;</li> <li>&quot;revert&quot; sets &quot;core.revert_dir&quot;</li> <li>&quot;verify&quot; sets &quot;core.verify_dir&quot;</li> <li>&quot;reworked&quot; sets &quot;core.reworked_dir&quot;</li> <li>&quot;reworked_deploy&quot; sets &quot;core.reworked_deploy_dir&quot;</li> <li>&quot;reworked_deploy&quot; sets &quot;core.reworked_revert_dir&quot;</li> <li>&quot;reworked_deploy&quot; sets &quot;core.reworked_verify_dir&quot;</li>
</ul> 
<dl> 
<dt>&quot;--target&quot;</dt> 
<dd>Sets the &quot;engine.$engine.target&quot; configuration variable if &quot;--engine&quot; is also passed and, if it's a target name, &quot;target.$target.uri&quot;</dd> 
<dt>&quot;--registry&quot;</dt> 
<dd>Sets the &quot;engine.$engine.registry&quot; configuration variable if &quot;--engine&quot; is also passed.</dd> 
<dt>&quot;--client&quot;</dt> 
<dd>Sets the &quot;engine.$engine.client&quot; configuration variable if &quot;--engine&quot; is also passed.</dd> 
<dt>&quot;-s&quot;</dt> 
 
<dt>&quot;--set&quot;</dt> 
<dd>Set a variable name and value for use by the database engine client, if it supports variables. The format must be &quot;name=value&quot;, e.g., &quot;--set defuser='Homer Simpson'&quot;. Variables are set in &quot;core.variables&quot;.</dd>
</dl>
<p>As a general rule, you likely won't need any of these options except for &quot;--engine&quot;, since many commands need to know what engine to use, and specifying it on the command-line forever after would be annoying.</p>
<p>These variables will only be written if their corresponding options are specified. Otherwise, core options get written as comments with user or system configuration settings, or, failing any values from those locations, from their default values. If no defaults are specified, they will still be written, commented out, with a bar &quot;=&quot; and no value. This allows one to know what sorts of things are available to edit.</p> <h2>Examples</h2>
<p>Start a new Sqitch project named &quot;quack&quot; using the SQLite engine, setting the top directory for the project to <i>sqlite</i>:</p>

<pre>  sqitch init --engine sqlite --top-dir sqlite quack
</pre>
<p>Start a new Sqitch project named &quot;bey&quot; using the PostgreSQL engine, setting the top directory to <i>postgres</i>, script extension to &quot;ddl&quot;, reworked directory to &quot;reworked&quot; and a version-specific client:</p>

<pre>  sqitch init --engine  pg \
              --top-dir postgres \
              --client  /opt/pgsql-9.1/bin/psql \
              --extension ddl --dir reworked=reworked \
              bey
</pre> <h2>See Also</h2>
<dl> 
<dt>sqitch-configuration</dt> 
<dd>Describes how Sqitch hierarchical engine and target configuration works.</dd> 
<dt>sqitch-engine</dt> 
<dd>Command to manage database engine configuration.</dd> 
<dt>sqitch-target</dt> 
<dd>Command to manage target database configuration.</dd> 
<dt>sqitch-config</dt> 
<dd>Command to manage all Sqitch configuration.</dd>
</dl> <h2>Sqitch</h2>
<p>Part of the sqitch suite.</p>
