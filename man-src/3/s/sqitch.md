---
title: "sqitch(3)"
name: "sqitch"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch/"
description: "sqitch – Sensible database change management"
---

<p>sqitch - Sensible database change management</p> <h2>Synopsis</h2>
<pre><code>  sqitch &lt;command&gt; [options] [command-options] [args]</code></pre><h2>Description</h2>
<p>Sqitch is a database change management application. It currently supports:</p>
<ul> <li>PostgreSQL &lt;https://postgresql.org/&gt; 8.4+</li> <li>YugabyteDB &lt;https://www.yugabyte.com/yugabytedb/&gt; 2.6+</li> <li>CockroachDB &lt;https://www.cockroachlabs.com/product/&gt; 21+</li> <li>SQLite &lt;https://sqlite.org/&gt; 3.8.6+</li> <li>MySQL &lt;https://dev.mysql.com/&gt; 5.1+</li> <li>MariaDB &lt;https://mariadb.org&gt; 10.0+</li> <li>Oracle &lt;https://www.oracle.com/database/&gt; 10g+,</li> <li>Firebird &lt;https://www.firebirdsql.org/&gt; 2.0+</li> <li>Vertica &lt;https://www.vertica.com/&gt; 7.2+</li> <li>Exasol &lt;https://www.exasol.com/&gt; 6.0+</li> <li>Snowflake &lt;https://www.snowflake.net/&gt;</li> <li>ClickHouse &lt;https://www.clickhouse.com/clickhouse/&gt; 24+</li>
</ul>
<p>What makes it different from your typical migration-style approaches? A few things:</p>
<dl> 
<dt>No opinions</dt> 
<dd>Sqitch is not tied to any framework, ORM, or platform. Rather, it is a standalone change management system with no opinions about your database engine, application framework, or development environment.</dd> 
<dt>Native scripting</dt> 
<dd>Changes are implemented as scripts native to your selected database engine. Writing a PostgreSQL &lt;https://postgresql.org/&gt; application? Write SQL scripts for &quot;psql&quot; &lt;https://www.postgresql.org/docs/current/static/app-psql.html&gt;. Writing an Oracle &lt;https://www.oracle.com/us/products/database/&gt;-backed app? Write SQL scripts for SQL*Plus &lt;https://www.orafaq.com/wiki/SQL*Plus&gt;.</dd> 
<dt>Dependency resolution</dt> 
<dd>Database changes may declare dependencies on other changes -- even on changes from other Sqitch projects. This ensures proper order of execution, even when you've committed changes to your VCS out-of-order.</dd> 
<dt>Deployment integrity</dt> 
<dd>Sqitch manages changes and dependencies via a plan file, and employs a Merkle tree &lt;https://en.wikipedia.org/wiki/Merkle_tree&gt; pattern similar to Git &lt;https://stackoverflow.com/a/18589734/&gt; and Blockchain &lt;https://medium.com/byzantine-studio/blockchain-fundamentals-what-is-a-merkle-tree-d44c529391d7&gt; to ensure deployment integrity. As such, there is no need to number your changes, although you can if you want. Sqitch doesn't much care how you name your changes.</dd> 
<dt>Iterative Development</dt> 
<dd>Up until you tag and release your project, you can modify your change deployment scripts as often as you like. They're not locked in just because they've been committed to your VCS. This allows you to take an iterative approach to developing your database schema. Or, better, you can do test-driven database development.</dd>
</dl>
<p>Ready to get started? Here's where:</p>
<dl> 
<dt>Sqitch Tutorials</dt> 
<dd>Detailed tutorials demonstrating the creation, development, and maintenance of a database with Sqitch.</dd>
</dl> <ul> <li>PostgreSQL, YugabyteDB, CockroachDB Tutorial</li> <li>SQLite Tutorial</li> <li>MySQL Tutorial</li> <li>Oracle Tutorial</li> <li>Firebird Tutorial</li> <li>Vertica Tutorial</li> <li>Exasol Tutorial</li> <li>Snowflake Tutorial</li>
</ul> 
<dl> 
<dt>PDX.pm Presentation &lt;https://speakerdeck.com/theory/sane-database-change-management-with-sqitch&gt;</dt> 
<dd>Slides from &quot;Sane Database Management with Sqitch&quot;, presented to the Portland Perl Mongers in January, 2013.</dd> 
<dt>PDXPUG Presentation &lt;https://vimeo.com/50104469&gt;</dt> 
<dd>Movie of &quot;Sane Database Management with Sqitch&quot;, presented to the Portland PostgreSQL Users Group in September, 2012.</dd> 
<dt>Agile Database Development &lt;https://speakerdeck.com/theory/agile-database-development-2ed&gt;</dt> 
<dd>Three-hour tutorial session on using Git &lt;https://git-scm.org/&gt;, test-driven development with pgTAP &lt;https://pgtap.org&gt;, and change management with Sqitch.</dd>
</dl> <h3>Terminology</h3>
<dl> 
<dt>&quot;change&quot;</dt> 
<dd>A named unit of change. A change name must be used in the file names of its deploy and a revert scripts. It may also be used in a verify script file name.</dd> 
<dt>&quot;tag&quot;</dt> 
<dd>A known deployment state, pointing to a single change, typically corresponding to a release. Think of it is a version number or VCS revision. A given point in the plan may have any number of tags.</dd> 
<dt>&quot;state&quot;</dt> 
<dd>The current state of the database. This is represented by the most recently-deployed change. If the state of the database is the same as the most recent change, then it is considered &quot;up-to-date&quot;.</dd> 
<dt>&quot;plan&quot;</dt> 
<dd>A list of one or more changes and their dependencies that define the order of deployment execution. The plan is stored in a &quot;plan file,&quot; usually named <i>sqitch.plan</i>. Sqitch reads the plan file to determine what changes to execute to change the database from one state to another.</dd> 
<dt>&quot;target&quot;</dt> 
<dd>A named database to which to deploy changes. Always has an associated connection URI, and may also have an associated command-line client and registry name.</dd> 
<dt>&quot;registry&quot;</dt> 
<dd>The name of the database object where Sqitch's state and history data is stored. Typically a schema name (as in PostgreSQL and Oracle) or a database name (as in SQLite and MySQL).</dd> 
<dt>&quot;add&quot;</dt> 
<dd>The act of adding a change to the plan. Sqitch will generate scripts for the change, which you then may modify with the necessary code (typically DDLs) to actually deploy, revert, and verify the change.</dd> 
<dt>&quot;deploy&quot;</dt> 
<dd>The act of deploying changes to a database. Sqitch reads the plan, checks the current state of the database, and applies all the changes necessary to either bring the database up-to-date or to a requested state (a change name or tag).</dd> 
<dt>&quot;revert&quot;</dt> 
<dd>The act of reverting database changes to reach an earlier deployment state. Sqitch reads the list of deployed changes from the database and reverts them in the reverse of the order in which they were applied. All changes may be reverted, or changes may be reverted to a requested state (a change name or tag).</dd> 
<dt>&quot;committer&quot;</dt> 
<dd>User who commits or reverts changes to a database.</dd> 
<dt>&quot;planner&quot;</dt> 
<dd>User who adds a change to the plan.</dd>
</dl> <h2>Options</h2>
<pre>  -C --chdir --cd DIR       Change to directory before performing any actions.
     --etc-path             Print path to etc directory and exit.
     --no-pager             Do not pipe output into a pager.
     --quiet                Quiet mode with non-error output suppressed.
  -V --verbose              Increment verbosity.
     --version              Print version number and exit.
     --help                 Show a list of commands and exit.
     --man                  Print introductory documentation and exit.
</pre> <h2>Options Details</h2>
<dl> 
<dt>&quot;--chdir&quot;</dt> 
 
<dt>&quot;--cd&quot;</dt> 
 
<dt>&quot;-C&quot;</dt> 
<dd> <pre>  sqitch --chdir dbproject
  sqitch --cd /usr/local/somedb
  sqitch -C dbcheckout
    </pre> <p>Change to the specified directory before performing any actions. Effectively the same as:</p>  <pre>  (cd somedir &amp;&amp; sqitch ...)
    </pre> <p>But a bit friendlier when managing multiple projects.</p> </dd> 
<dt>&quot;--etc-path&quot;</dt> 
<dd> <pre>  sqitch --etc-path
    </pre> <p>Print out the path to the Sqitch <i>etc</i> directory and exit. This is the directory where the system-wide configuration file lives, as well as change script templates.</p> </dd> 
<dt>&quot;--no-pager&quot;</dt> 
<dd> <pre>  sqitch --no-pager
    </pre> <p>Do not pipe Sqitch output into a pager. Currently limited to the &quot;log&quot; and &quot;plan&quot; commands.</p> </dd> 
<dt>&quot;--quiet&quot;</dt> 
<dd> <pre>  sqitch --quiet
    </pre> <p>Suppress normal output messages. Error messages will still be emitted to &quot;STDERR&quot;. Overrides any value specified by &quot;--verbose&quot;.</p> </dd> 
<dt>&quot;-V&quot;</dt> 
 
<dt>&quot;--verbose&quot;</dt> 
<dd> <pre>  sqitch --verbose
  sqitch -VVV
    </pre> <p>Pass multiple times to specify a value between 0 and 3 to determine how verbose Sqitch should be. Unless &quot;--quiet&quot; is specified, the default is 1, meaning that Sqitch will output basic status messages as it does its thing. Values of 2 and 3 each cause greater verbosity. Ignored if &quot;--quiet&quot; is specified.</p> </dd> 
<dt>&quot;--help&quot;</dt> 
<dd> <pre>  sqitch --help
    </pre> <p>Outputs a brief description all known Sqitch commands and exits.</p> </dd> 
<dt>&quot;--man&quot;</dt> 
<dd> <pre>  sqitch --man
    </pre> <p>Outputs this documentation and exits.</p> </dd> 
<dt>&quot;--version&quot;</dt> 
<dd> <pre>  sqitch --version
    </pre> <p>Outputs the program name and version and exits.</p> </dd>
</dl> <h2>Sqitch Commands</h2>
<dl> 
<dt>&quot;init&quot;</dt> 
<dd>Create the plan file and directories for deploy, revert, and verify scripts if they do not already exist. This command is useful for starting a new Sqitch project.</dd> 
<dt>&quot;status&quot;</dt> 
<dd>Output information about the current deployment state of a database, including the name of the last deployed change, as well as any tags applied to it. If any changes in the plan have not been deployed, they will be listed separately.</dd> 
<dt>&quot;log&quot;</dt> 
<dd>Search and Output the complete change history of a database. Provides information about when changes were deployed, reverted, or failed, as well as who planned and committed the changes, and when.</dd> 
<dt>&quot;add&quot;</dt> 
<dd>Add a new change.</dd> 
<dt>&quot;tag&quot;</dt> 
<dd>List tags or tag the latest change.</dd> 
<dt>&quot;rework&quot;</dt> 
<dd>Rework an existing change.</dd> 
<dt>&quot;target&quot;</dt> 
<dd>Manage target databases.</dd> 
<dt>&quot;deploy&quot;</dt> 
<dd>Deploy changes to a database</dd> 
<dt>&quot;revert&quot;</dt> 
<dd>Revert changes from a database.</dd> 
<dt>&quot;verify&quot;</dt> 
<dd>Verify changes deployed to a database.</dd> 
<dt>&quot;config&quot;</dt> 
<dd>Get and set project, user, or system Sqitch options.</dd> 
<dt>&quot;bundle&quot;</dt> 
<dd>Bundle a Sqitch project for distribution. This command copies the Sqitch configuration, plan, and deploy, revert, and verify scripts to a directory, so that it can be packaged up for distribution, such as in an RPM or tarball.</dd> 
<dt>&quot;help&quot;</dt> 
<dd>Show help for a specific command or, if no command is specified, show the same documentation as &quot;--help&quot;.</dd>
</dl> <h2>Configuration</h2>
<p>Sqitch configuration can be set up on a project, user, or system-wide basis. The format of the configuration file, named <i>sqitch.conf</i>, is the same as for git.</p>
<p>Here's an example of a configuration file that might be useful checked into a VCS for a project that deploys to PostgreSQL and stores its deployment scripts with the extension <i>ddl</i> under the &quot;migrations&quot; directory. It also wants bundle to be created in the <i>_build/sql</i> directory, and to deploy starting with the &quot;gamma&quot; tag:</p>

<pre>  [core]
      engine    = pg
      top_dir   = migrations
      extension = ddl
  [engine &quot;pg&quot;]
      target    = widgetopolis
  [revert]
      to        = gamma
  [bundle]
      from      = gamma
      tags_only = yes
      dest_dir  = _build/sql
  [target &quot;widgetopolis&quot;]
      uri       = db:pg:widgetopolis
</pre>
<p>And here's an example of useful configuration in <i>~/.sqitch/sqitch.conf</i>, to point to system-specific engine information:</p>

<pre>  [user]
      name      = Marge N. O’Vera
      email     = marge@example.com
  [engine &quot;pg&quot;]
      client    = /usr/local/pgsql/bin/psql
  [engine &quot;mysql&quot;]
      client    = /usr/local/mysql/bin/mysql
  [engine &quot;oracle&quot;]
      client    = /usr/local/instantclient_11_2/sqlplus
  [engine &quot;sqlite&quot;]
      client    = /usr/local/bin/sqlite3
</pre>
<p>Various commands read from the configuration file and adjust their operation accordingly. See sqitch-config for a list.</p> <h2>See Also</h2>
<p>The original design for Sqitch was sketched out in a number of blog posts:</p>
<ul> <li>Simple SQL Change Management &lt;https://justatheory.com/computers/databases/simple-sql-change-management.html&gt;</li> <li>VCS-Enabled SQL Change Management &lt;https://justatheory.com/computers/databases/vcs-sql-change-management.html&gt;</li> <li>SQL Change Management Sans Duplication &lt;https://justatheory.com/computers/databases/sql-change-management-sans-redundancy.html&gt;</li>
</ul>
<p>Other tools that do database change management include:</p>
<dl> 
<dt>Rails migrations &lt;https://guides.rubyonrails.org/migrations.html&gt;</dt> 
<dd>Numbered migrations for Ruby on Rails &lt;https://rubyonrails.org/&gt;.</dd> 
<dt>Module::Build::DB</dt> 
<dd>Numbered changes in pure SQL, integrated with Perl's Module::Build build system. Does not support reversion.</dd> 
<dt>DBIx::Migration</dt> 
<dd>Numbered migrations in pure SQL.</dd> 
<dt>Versioning &lt;https://www.depesz.com/2010/08/22/versioning/&gt;</dt> 
<dd>PostgreSQL-specific dependency-tracking solution by depesz &lt;https://www.depesz.com/&gt;.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
