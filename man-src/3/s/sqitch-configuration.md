---
title: "sqitch-configuration(3)"
name: "sqitch-configuration"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-configuration/"
description: "sqitch-configuration – Hierarchical engine and target configuration"
---

<p>sqitch-configuration - Hierarchical engine and target configuration</p> <h2>Description</h2>
<p>The specification of database targets is core to Sqitch database change management. A target consists of a database connection URI &lt;https://github.com/libwww-perl/uri-db&gt;, a plan file, change script directories, a registry schema or database name, and the path to a database engine command-line client. Sqitch determines the values for these attributes via a hierarchical evaluation of the runtime configuration, examining and selecting from these values:</p>
<dl> 
<dt>1.</dt> 
<dd>Command-line options</dd> 
<dt>2.</dt> 
<dd>Target-specific configuration</dd> 
<dt>3.</dt> 
<dd>Engine-specific configuration</dd> 
<dt>4.</dt> 
<dd>Core configuration</dd> 
<dt>5.</dt> 
<dd>A reasonable default</dd>
</dl>
<p>This document explains how this evaluation works, and how to use the &quot;init&quot;, &quot;config&quot;, &quot;engine&quot;, and &quot;target&quot; commands to configure these values for various deployment scenarios.</p> <h2>Project Initialization</h2>
<p>Typically, the first thing you do with Sqitch is use the &quot;init&quot; command to start a new project. Now, the most important thing Sqitch needs to know is what database engine you'll be managing, so it's best to use &quot;--engine&quot; to configure the engine right up front to start off on the right foot. Here, we start a project called &quot;widgets&quot; to manage PostgreSQL databases:</p>

<pre>  &gt; sqitch init widgets --engine pg
  Created sqitch.conf
  Created sqitch.plan
  Created deploy/
  Created revert/
  Created verify/
</pre>
<p>This creates a very simple configuration file with most of the settings commented out, like so:</p>

<pre>  &gt; cat sqitch.conf
  [core]
    engine = pg
    # plan_file = sqitch.plan
    # top_dir = .
  # [engine &quot;pg&quot;]
    # target = db:pg:
    # registry = sqitch
    # client = psql
</pre>
<p>The &quot;[core]&quot; section contains default configurations, the most important of which is the default engine, &quot;pg&quot;. Of course, it's the <i>only</i> engine this project supports, and the values of the other configuration variables are reasonable for a single-engine project. If your Sqitch project never needs to manage more than one database engine, this might be all you need: the current directory is the top directory of the project, and it's here you'll find the plan file as well as the deploy, revert, and verify script directories. Once you start using the &quot;add&quot; command to add changes, and the &quot;deploy&quot; command to deploy changes to a database, these variables will be used extensively.</p>
<p>The &quot;[engine &quot;pg&quot;]&quot; section houses the variables specific to the engine. The &quot;target&quot; defines the default database URI &lt;https://github.com/libwww-perl/uri-db&gt; for connecting to a PostgreSQL database. As you can see there isn't much here, but if you were to distribute this project, it's likely that your users would specify a target URI when deploying to their own databases. The &quot;registry&quot; determines where Sqitch will store its own metadata when managing a database; generally the default, &quot;sqitch&quot;, is fine.</p>
<p>More interesting, perhaps, is the &quot;client&quot; setting, which defaults to the appropriate engine-specific client name appropriate for your OS. In this example, sqitch will assume it can find <i>psql</i> in your path.</p> <h2>Global Configuration</h2>
<p>But sometimes that's not the case. Let's say that the &quot;psql&quot; client on your system is not in the path, but instead in <i>/usr/local/pgsql/bin/psql</i>. You could set its location right here in the project configuration file, but that won't do if you end up distributing the project to other users who might have their client somewhere else. For that use case, the default path-specific value is probably best.</p>
<p>A better idea is to tell Sqitch where to find <i>psql</i> for <i>all</i> of your projects. Use the &quot;config&quot; command's &quot;--user&quot; option to set that configuration for yourself:</p>

<pre>  &gt; sqitch config --user engine.pg.client /usr/local/pgsql/bin/psql
</pre>
<p>This won't change the project configuration file at all, but add the value to <i>~/.sqitch/sqitch.conf</i>, which is your personal cross-project Sqitch configuration. In other words, it sets the PostgreSQL client for all Sqitch projects you manage on this host. In fact, it can be a good idea to configure clients not in the path first thing whenever you start working on a new host:</p>

<pre>  &gt; sqitch config --user user.name 'Marge N. O’Vera'
  &gt; sqitch config --user user.email 'marge@example.com'
  &gt; sqitch config --user engine.pg.client /usr/local/pgsql/bin/psql
  &gt; sqitch config --user engine.mysql.client /usr/local/mysql/bin/mysql
  &gt; sqitch config --user engine.sqlite.client /sbin/sqlite3
</pre>
<p>If you'd like to make the configuration global to all accounts on your host, use the &quot;--system&quot; option, instead:</p>

<pre>  &gt; sudo sqitch config --system engine.pg.client /usr/local/pgsql/bin/psql
  &gt; sudo sqitch config --system engine.mysql.client /usr/local/mysql/bin/mysql
  &gt; sudo sqitch config --system engine.sqlite.client /sbin/sqlite3
</pre>
<p>That will put the values into the global Sqitch configuration file, which is in &quot;`sqitch --etc-path`/sqitch.conf&quot;.</p> <h2>Engine Configuration</h2>
<p>So you've got the widgets project well developed, and now you've been asked to port it to SQLite. Fundamentally, that means porting all of your deploy, revert, and verify scripts. The simplest way to organize files for this configuration is with top-level directories for each engine. First, let's move the existing PostgreSQL stuff to a subdirectory.</p>

<pre>  &gt; mkdir pg
  &gt; mv deploy revert verify sqitch.plan pg
  &gt; ls  pg
  deploy/ revert/ sqitch.plan verify/
</pre>
<p>Now we need to tell Sqitch where things are. To create an engine-specific configuration, use the &quot;engine&quot; command's &quot;add&quot; action:</p>

<pre>  sqitch engine add pg --top-dir pg
</pre>
<p>The &quot;add&quot; action adds the &quot;pg&quot; engine to the configuration, setting the top directory to our newly-created &quot;pg&quot; directory. The configuration looks like this (with comments removed for clarity):</p>

<pre>  [core]
    engine = pg
  [engine &quot;pg&quot;]
    target = db:pg:
    top_dir = pg
</pre>
<p>Curious about all the other settings for the engine? Let &quot;sqitch engine show&quot; show you:</p>

<pre>  &gt; sqitch engine show pg
  * pg
      Target:        db:pg:
      Registry:      sqitch
      Client:        psql
      Top Directory: pg
      Plan File:     pg/sqitch.plan
      Extension:     sql
      Script Directories:
        Deploy:      pg/deploy
        Revert:      pg/revert
        Verify:      pg/verify
      Reworked Script Directories:
        Reworked:    pg
        Deploy:      pg/deploy
        Revert:      pg/revert
        Verify:      pg/verify
      No Variables
</pre>
<p>The &quot;show&quot; action nicely presents the result of the fully-evaluated configuration, even though only the top directory and client have been set. Nice, right?</p>
<p>Now, to add the SQLite support. There are two basic ways to go about it. We'll start with the more obvious one.</p> <h3>Separate Plans</h3>
<p>The first approach is to create an entirely independent SQLite project with its own plan and scripts. This is <i>almost</i> like starting from scratch: just create a new directory and add the Sqitch engine using it for its top directory: add initialize it as a new Sqitch project:</p>

<pre>  &gt; sqitch engine add sqlite --top-dir sqlite
  Created sqlite/
  Created sqlite/sqitch.plan
  Created sqlite/deploy/
  Created sqlite/revert/
  Created sqlite/verify/
</pre>
<p>Note the creation of a new <i>sqlite/sqitch.conf</i> file. It will have copied the project name and URI from the existing plan file. The SQLite configuration is now added to the configuration file:</p>

<pre>  &gt; sqitch engine show sqlite
  * sqlite
      Target:        db:sqlite:
      Registry:      sqitch
      Client:        sqlite3
      Top Directory: sqlite
      Plan File:     sqlite/sqitch.plan
      Extension:     sql
      Script Directories:
        Deploy:      sqlite/deploy
        Revert:      sqlite/revert
        Verify:      sqlite/verify
      Reworked Script Directories:
        Reworked:    sqlite
        Deploy:      sqlite/deploy
        Revert:      sqlite/revert
        Verify:      sqlite/verify
      No Variables
</pre>
<p>Good, everything's in the right place. Start adding changes to the SQLite plan by passing the engine name to the &quot;add&quot; command:</p>

<pre>  &gt; sqitch add users sqlite -m 'Creates users table.'
  Created sqlite/deploy/users.sql
  Created sqlite/revert/users.sql
  Created sqlite/verify/users.sql
  Added &quot;users&quot; to sqlite/sqitch.plan
</pre>
<p>Pass &quot;pg&quot; when adding PostgreSQL changes, or omit it, in which case Sqitch will fall back on the default engine, defined by the &quot;core.engine&quot; variable set when we created the PostgreSQL project. Want to add a change with the same name to both engines? Simply pass them both, or use the &quot;--all&quot; option:</p>

<pre>  &gt; sqitch add users --all -m 'Creates users table.'
  Created pg/deploy/users.sql
  Created pg/revert/users.sql
  Created pg/test/users.sql
  Created pg/verify/users.sql
  Added &quot;users&quot; to pg/sqitch.plan
  Created sqlite/deploy/users.sql
  Created sqlite/revert/users.sql
  Created sqlite/test/users.sql
  Created sqlite/verify/users.sql
  Added &quot;users&quot; to sqlite/sqitch.plan
</pre> <h3>Shared Plan</h3>
<p>The other approach is to have both the PostgreSQL and the SQLite projects share the same plan. In that case, we should move the plan file out of the PostgreSQL directory:</p>

<pre>  &gt; mv pg/sqitch.plan .
  &gt; sqitch engine alter pg --plan-file sqitch.plan
  &gt; sqitch engine show pg
  * pg
      Target:        db:pg:
      Registry:      sqitch
      Client:        psql
      Top Directory: pg
      Plan File:     sqitch.plan
      Extension:     sql
      Script Directories:
        Deploy:      pg/deploy
        Revert:      pg/revert
        Verify:      pg/verify
      Reworked Script Directories:
        Reworked:    pg
        Deploy:      pg/deploy
        Revert:      pg/revert
        Verify:      pg/verify
      No Variables
</pre>
<p>Good, it's now using <i>./sqitch.plan</i>. Now let's start the SQLite project. Since we're going to use the same plan, we'll need to port all the scripts from PostgreSQL. Let's just copy them, and then configure the SQLite engine to use the shared plan file:</p>

<pre>  &gt; cp -rf pg sqlite
  &gt; sqitch engine add sqlite --plan-file sqitch.plan --top-dir sqlite
  &gt; sqitch engine show sqlite
  * sqlite
      Target:           db:sqlite:
      Registry:         sqitch
      Client:           sqlite3
      Top Directory:    sqlite
      Plan File:        sqitch.plan
      Extension:        sql
      Script Directories:
        Deploy:      sqlite/deploy
        Revert:      sqlite/revert
        Verify:      sqlite/verify
      Reworked Script Directories:
        Reworked:    sqlite
        Deploy:      sqlite/deploy
        Revert:      sqlite/revert
        Verify:      sqlite/verify
      No Variables
</pre>
<p>Looks good! Now port all the scripts in the <i>sqlite</i> directory from PostgreSQL to SQLite and you're ready to go.</p>
<p>Later, when you want to add a new change to both projects, just pass the &quot;--all&quot; option to the &quot;add&quot; command:</p>

<pre>  &gt; sqitch add users --all -n 'Creates users table.'
  Created pg/deploy/users.sql
  Created pg/revert/users.sql
  Created pg/verify/users.sql
  Created sqlite/deploy/users.sql
  Created sqlite/revert/users.sql
  Created sqlite/verify/users.sql
  Added &quot;users&quot; to sqitch.plan
</pre>
<p>This option also works for the &quot;tag&quot;, &quot;rework&quot;, and &quot;bundle&quot; commands. If you know you always want to act on all plans, set the &quot;all&quot; configuration variable for each command:</p>

<pre>  sqitch config --bool add.all 1
  sqitch config --bool tag.all 1
  sqitch config --bool rework.all 1
  sqitch config --bool bundle.all 1
</pre> <h3>Database Interactions</h3>
<p>With either of these two approaches, you can manage database interactions by passing an engine name or a database URI &lt;https://github.com/libwww-perl/uri-db&gt; to the database commands. For example, to deploy to a PostgreSQL database to the default PostgreSQL database:</p>

<pre>  sqitch deploy pg
</pre>
<p>You usually won't want to use the default database in production, though. Here's how to deploy to a PostgreSQL database named &quot;widgets&quot; on host &quot;db.example.com&quot;:</p>

<pre>  sqitch deploy db:pg://db.example.com/widgets
</pre>
<p>Sqitch is smart enough to pick out the proper engine from the URI. If you pass a &quot;db:pg:&quot; URI, rest assured that Sqitch won't try to deploy the SQLite changes. Use a &quot;db:sqlite:&quot; URI to interact with an SQLite database:</p>

<pre>  sqitch log db:sqlite:/var/db/widgets.db
</pre>
<p>The commands that take engine and target URI arguments include:</p>
<ul> <li>&quot;status&quot;</li> <li>&quot;log&quot;</li> <li>&quot;deploy&quot;</li> <li>&quot;revert&quot;</li> <li>&quot;rebase&quot;</li> <li>&quot;checkout&quot;</li> <li>&quot;verify&quot;</li> <li>&quot;upgrade&quot;</li>
</ul> <h2>Target Configuration</h2>
<p>Great, now we can easily manage changes for multiple database engines. But what about multiple databases for the same engine? For example, you might want to deploy your database to two hosts in a primary/standby configuration. To make things as simple as possible for your IT organization, set up named targets for those servers:</p>

<pre>  &gt; sqitch target add prod-primary db:pg://sqitch@db1.example.com/widgets
  &gt; sqitch target add prod-standby db:pg://sqitch@db2.example.com/widgets
</pre>
<p>Targets inherit configuration from engines, based on the engine specified in the URI. Thus the configuration all comes together:</p>

<pre>  &gt; sqitch target show prod-primary prod-standby
  * prod-primary
      URI:           db:pg://sqitch@db1.example.com/widgets
      Registry:      sqitch
      Client:        psql
      Top Directory: pg
      Plan File:     sqitch.plan
      Extension:     sql
      Script Directories:
        Deploy:      pg/deploy
        Revert:      pg/revert
        Verify:      pg/verify
      Reworked Script Directories:
        Reworked:    pg
        Deploy:      pg/deploy
        Revert:      pg/revert
        Verify:      pg/verify
      No Variables
  * prod-standby
      URI:           db:pg://sqitch@db2.example.com/widgets
      Registry:      sqitch
      Client:        psql
      Top Directory: pg
      Plan File:     sqitch.plan
      Extension:     sql
      Script Directories:
        Deploy:      pg/deploy
        Revert:      pg/revert
        Verify:      pg/verify
      Reworked Script Directories:
        Reworked:    pg
        Deploy:      pg/deploy
        Revert:      pg/revert
        Verify:      pg/verify
      No Variables
</pre>
<p>Note the use of the shared plan and the <i>pg</i> directory for scripts. We can add a target for our SQLite database, too. Maybe it's used for development?</p>

<pre>  &gt; sqitch target add dev-sqlite db:sqlite:/var/db/widgets_dev.db
  &gt; sqitch target show dev-sqlite
  * dev-sqlite
      URI:           db:sqlite:/var/db/widgets_dev.db
      Registry:      sqitch
      Client:        sqlite3
      Top Directory: sqlite
      Plan File:     sqitch.plan
      Extension:     sql
      Script Directories:
        Deploy:      sqlite/deploy
        Revert:      sqlite/revert
        Verify:      sqlite/verify
      Reworked Script Directories:
        Reworked:    sqlite
        Deploy:      sqlite/deploy
        Revert:      sqlite/revert
        Verify:      sqlite/verify
      No Variables
</pre>
<p>Now deploying any of these databases is as simple as specifying the target name when executing the &quot;deploy&quot; command (assuming the &quot;sqitch&quot; user is configured to authenticate to PostgreSQL without prompting for a password):</p>

<pre>  &gt; sqitch deploy prod-primary
  &gt; sqitch deploy prod-standby
</pre>
<p>Want them all? Just query the targets and pass each in turn:</p>

<pre>  for target in `sqitch target | grep prod-`; do
      sqitch deploy $target
  done
</pre>
<p>The commands that accept a target name are identical to those that take an engine name or target URI, as described in &quot;Database Interactions&quot;.</p> <h3>Different Target, Different Plan</h3>
<p>What about a project that manages different -- but related -- schemas on the same engine? For example, say you have two plans for PostgreSQL, one for a canonical data store, and one for a read-only copy that will have a subset of data replicated to it. Maybe your billing database just needs an up-to-date copy of the &quot;customers&quot; and &quot;users&quot; tables.</p>
<p>Targets can help us here, too. Just create the new plan file. It might use some of the same change scripts as the canonical plan, or its own scripts, or some of each. Just be sure all of its scripts are in the same top directory. Then add targets for the specific servers and plans:</p>

<pre>  &gt; sqitch target add prod-primary db:pg://db1.example.com/widgets
  &gt; sqitch target add prod-billing db:pg://cpa.example.com/billing --plan-file target.plan
  &gt; sqitch target show prod-billing
  * prod-billing
      URI:           db:pg://cpa.example.com/billing
      Registry:      sqitch
      Client:        psql
      Top Directory: pg
      Plan File:     target.plan
      Extension:     sql
      Script Directories:
        Deploy:      pg/deploy
        Revert:      pg/revert
        Verify:      pg/verify
      Reworked Script Directories:
        Reworked:    pg
        Deploy:      pg/deploy
        Revert:      pg/revert
        Verify:      pg/verify
      No Variables
</pre>
<p>Now, any management of the &quot;prod-billing&quot; target will use the <i>target.plan</i> plan file. Want to add changes to that plan? specify the plan file. Here's an example that re-uses the existing change scripts:</p>

<pre>  &gt; sqitch add users target.plan -n 'Creates users table.'
  Skipped pg/deploy/users.sql: already exists
  Skipped pg/revert/users.sql: already exists
  Skipped pg/test/users.sql: already exists
  Skipped pg/verify/users.sql: already exists
  Added &quot;users&quot; to target.plan
</pre> <h2>Overworked</h2>
<p>Say you've been working on your project for some time, and now you have a slew of changes you've reworked. (You really only do that with procedures and views, right? Because it's silly to use for &quot;ALTER&quot; statements; just add new changes in those cases.) As a result, your deploy, revert, and verify directories are full of files representing older versions of the changes, all containing the &quot;@&quot; symbol, and they're starting to get in the way (in general you'll never modify them). Here's an example adapted from a real project:</p>

<pre>  &gt; find pg -name '*@*'
  pg/deploy/extensions@v2.9.0.sql
  pg/deploy/jobs/func_enabler@v2.6.1.sql
  pg/deploy/stem/func_check_all_widgets@v2.11.0.sql
  pg/deploy/stem/func_check_all_widgets@v2.12.2.sql
  pg/deploy/stem/func_check_all_widgets@v2.12.3.sql
  pg/deploy/crank/func_update_jobs@v2.12.0.sql
  pg/deploy/crank/func_update_jobs@v2.8.0.sql
  pg/deploy/utility/func_get_sleepercell@v2.9.0.sql
  pg/deploy/utility/func_update_connection@v2.10.0.sql
  pg/deploy/utility/func_update_connection@v2.10.1.sql
  pg/deploy/utility/func_update_connection@v2.11.0.sql
  pg/revert/extensions@v2.9.0.sql
  pg/revert/jobs/func_enabler@v2.6.1.sql
  pg/revert/stem/func_check_all_widgets@v2.11.0.sql
  pg/revert/stem/func_check_all_widgets@v2.12.2.sql
  pg/revert/stem/func_check_all_widgets@v2.12.3.sql
  pg/revert/crank/func_update_jobs@v2.12.0.sql
  pg/revert/crank/func_update_jobs@v2.8.0.sql
  pg/revert/utility/func_get_sleepercell@v2.9.0.sql
  pg/revert/utility/func_update_connection@v2.10.0.sql
  pg/revert/utility/func_update_connection@v2.10.1.sql
  pg/revert/utility/func_update_connection@v2.11.0.sql
  pg/verify/extensions@v2.9.0.sql
  pg/verify/jobs/func_enabler@v2.6.1.sql
  pg/verify/stem/func_check_all_widgets@v2.11.0.sql
  pg/verify/stem/func_check_all_widgets@v2.12.2.sql
  pg/verify/stem/func_check_all_widgets@v2.12.3.sql
  pg/verify/crank/func_update_jobs@v2.12.0.sql
  pg/verify/crank/func_update_jobs@v2.8.0.sql
  pg/verify/utility/func_get_sleepercell@v2.9.0.sql
  pg/verify/utility/func_update_connection@v2.10.0.sql
  pg/verify/utility/func_update_connection@v2.10.1.sql
  pg/verify/utility/func_update_connection@v2.11.0.sql
</pre>
<p>Ugh. Wouldn't it be nice to move them out of the way? Of course it would! So let's do that. We want all of the PostgreSQL engine's reworked scripts all to go into to a new directory named &quot;reworked&quot;, so tell Sqitch where to find them:</p>

<pre>  &gt; sqitch engine alter pg --dir reworked=pg/reworked
  Created pg/reworked/deploy/
  Created pg/reworked/revert/
  Created pg/reworked/verify/
</pre>
<p>Great, it created the new directories. Note that if you wanted the directories to have different names or locations, you can use the &quot;reworked_deploy&quot;, &quot;reworked_revert&quot;, and &quot;reworked_verify&quot; options.</p>
<p>Now all we have to do is move the files:</p>

<pre>  cd pg
  for file in `find . -name '*@*'`
  do
      mkdir -p reworked/`dirname $file`
      mv $file reworked/`dirname $file`
  done
  cd ..
</pre>
<p>Now all the reworked deploy files are in <i>pg/reworked/deploy</i>, the reworked revert files are in <i>pg/reworked/revert</i>, and the reworked verify files are in <i>pg/reworked/verify</i>. And you're good to go! From here on in Sqitch always knows to find the reworked scripts when doing a deploy, revert, or bundle. And meanwhile, they're tucked out of the way, less likely to break your brain or your IDE.</p> <h2>Other Options</h2>
<p>You can see by the output of the &quot;init&quot;, &quot;engine&quot;, and &quot;target&quot; commands that there are quite a few other properties that can be set on a per-engine or per-target database. To determine the value of each, Sqitch looks at a combination of command-line options and configuration variables. Here's a complete list, including specification of their values and how to set them.</p>
<dl> 
<dt>&quot;target&quot;</dt> 
<dd>The target database. May be a database URI &lt;https://github.com/libwww-perl/uri-db&gt; or a named target managed by the &quot;target&quot; commands. On each run, its value will be determined by examining each of the following in turn:</dd>
</dl> <dl> 
<dt>Command target argument or option</dt> 
<dd> <pre>  sqitch deploy $target
  sqitch revert --target $target
    </pre> </dd> 
<dt>$SQITCH_TARGET environment variable</dt> 
<dd> <pre>  env SQITCH_TARGET=$target sqitch deploy
  env SQITCH_TARGET=$target sqitch revert
    </pre> </dd> 
<dt>&quot;engine.$engine.target&quot;</dt> 
<dd> <pre>  sqitch init $project --engine $engine --target $target
  sqitch engine add $engine --target $target
  sqitch engine alter $engine --target target
    </pre> </dd> 
<dt>&quot;core.target&quot;</dt> 
<dd> <pre>  sqitch config core.target $target
    </pre> </dd>
</dl> 
<dl> 
<dt>&quot;uri&quot;</dt> 
<dd>The database URI &lt;https://github.com/libwww-perl/uri-db&gt; to which to connect. May only be specified as a target argument or via a named target:</dd>
</dl> <dl> 
<dt>Command target argument or option</dt> 
<dd> <pre>  sqitch deploy $uri
  sqitch revert --target $uri
    </pre> </dd> 
<dt>$SQITCH_TARGET environment variable</dt> 
<dd> <pre>  env SQITCH_TARGET=$uri sqitch deploy
  env SQITCH_TARGET=$uri sqitch revert
    </pre> </dd> 
<dt>&quot;target.$target.uri&quot;</dt> 
<dd> <pre>  sqitch init $project --engine $engine --target $uri
  sqitch target add $target --uri $uri
  sqitch target alter $target --uri $uri
    </pre> </dd>
</dl> 
<dl> 
<dt>&quot;client&quot;</dt> 
<dd>The path to the engine client. The default is engine- and OS-specific, which will generally work for clients in the path. If you need a custom client, you can specify it via the following:</dd>
</dl> <dl> 
<dt>&quot;--client&quot;</dt> 
<dd> <pre>  sqitch deploy --client $client
    </pre> </dd> 
<dt>&quot;target.$target.client&quot;</dt> 
<dd> <pre>  sqitch target add $target --client $client
  sqitch target alter $target --client $client
  sqitch config --user target.$target.client $client
    </pre> </dd> 
<dt>&quot;engine.$engine.client&quot;</dt> 
<dd> <pre>  sqitch init $project --engine $engine --client client
  sqitch engine add $engine --client $client
  sqitch engine alter $engine --client $client
  sqitch config --user engine.$engine.client $client
    </pre> </dd> 
<dt>&quot;core.client&quot;</dt> 
<dd> <pre>  sqitch config core.client $client
  sqitch config --user core.client $client
    </pre> </dd>
</dl> 
<dl> 
<dt>&quot;registry&quot;</dt> 
<dd>The name of the Sqitch registry schema or database. The default is &quot;sqitch&quot;, which should work for most uses. If you need a custom registry, specify it via the following:</dd>
</dl> <dl> 
<dt>&quot;--registry&quot;</dt> 
<dd> <pre>  sqitch deploy --registry $registry
    </pre> </dd> 
<dt>&quot;target.$target.registry&quot;</dt> 
<dd> <pre>  sqitch target add $target --registry $registry
  sqitch target alter $target --registry $registry
    </pre> </dd> 
<dt>&quot;engine.$engine.registry&quot;</dt> 
<dd> <pre>  sqitch init $project --engine $engine --registry $registry
  sqitch engine add $engine --registry $registry
  sqitch engine alter $engine --registry $registry
    </pre> </dd> 
<dt>&quot;core.registry&quot;</dt> 
<dd> <pre>  sqitch config core.registry $registry
    </pre> </dd>
</dl> 
<dl> 
<dt>&quot;top_dir&quot;</dt> 
<dd>The directory in which project files an subdirectories can be found, including the plan file and script directories. The default is the current directory. If you need a custom directory, specify it via the following:</dd>
</dl> <dl> 
<dt>&quot;target.$target.top_dir&quot;</dt> 
<dd> <pre>  sqitch target add $target --top-dir $top_dir
  sqitch target alter $target --top-dir $top_dir
    </pre> </dd> 
<dt>&quot;engine.$engine.top_dir&quot;</dt> 
<dd> <pre>  sqitch engine add $engine --top-dir $top_dir
  sqitch engine alter $engine --top-dir $top_dir
    </pre> </dd> 
<dt>&quot;core.top_dir&quot;</dt> 
<dd> <pre>  sqitch init $project --top-dir $top_dir
  sqitch config core.top_dir $top_dir
    </pre> </dd>
</dl> 
<dl> 
<dt>&quot;plan_file&quot;</dt> 
<dd>The project deployment plan file, which defaults to <i>&quot;$top_dir/sqitch.plan&quot;</i><i></i>. If you need a different file, specify it via the following:</dd>
</dl> <dl> 
<dt>&quot;--plan-file&quot;</dt> 
 
<dt>&quot;-f&quot;</dt> 
<dd> <pre>  sqitch $command --plan-file $plan_file
    </pre> </dd> 
<dt>&quot;target.$target.plan_file&quot;</dt> 
<dd> <pre>  sqitch target add $target --plan-file $plan_file
  sqitch target alter $target --plan-file $plan_file
    </pre> </dd> 
<dt>&quot;engine.$engine.plan_file&quot;</dt> 
<dd> <pre>  sqitch engine add $engine --plan-file $plan_file
  sqitch engine alter $engine --plan-file $plan_file
    </pre> </dd> 
<dt>&quot;core.plan_file&quot;</dt> 
<dd> <pre>  sqitch init $project --plan-file $plan_file
  sqitch config core.plan_file $plan_file
    </pre> </dd>
</dl> 
<dl> 
<dt>&quot;extension&quot;</dt> 
<dd>The file name extension to append to change names for change script file names. Defaults to &quot;sql&quot;. If you need a custom extension, specify it via the following:</dd>
</dl> <dl> 
<dt>&quot;target.$target.extension&quot;</dt> 
<dd> <pre>  sqitch target add $target --extension $extension
  sqitch target alter $target --extension $extension
    </pre> </dd> 
<dt>&quot;engine.$engine.extension&quot;</dt> 
<dd> <pre>  sqitch engine add $engine --extension $extension
  sqitch engine alter $engine --extension $extension
    </pre> </dd> 
<dt>&quot;core.extension&quot;</dt> 
<dd> <pre>  sqitch init $project --extension $extension
  sqitch config core.extension $extension
    </pre> </dd>
</dl> 
<dl> 
<dt>&quot;variables&quot;</dt> 
<dd>Database client variables. Useful if your database engine supports variables in scripts, such as PostgreSQL's &quot;psql&quot; variables &lt;https://www.postgresql.org/docs/current/static/app-psql.html#APP-PSQL-INTERPOLATION&gt;, Vertica's &quot;vsql&quot; variables &lt;https://docs.vertica.com/24.2.x/en/connecting-to/using-vsql/variables/&gt;, MySQL's user variables &lt;https://dev.mysql.com/doc/refman/5.6/en/user-variables.html&gt;, SQL*Plus's &quot;DEFINE&quot; variables &lt;https://docs.oracle.com/cd/B19306_01/server.102/b14357/ch12017.htm&gt;, Snowflake's SnowSQL variables &lt;https://docs.snowflake.com/en/user-guide/snowsql-use.html#using-variables&gt;, and ClickHouse's queries with parameters &lt;https://clickhouse.com/docs/interfaces/cli#cli-queries-with-parameters&gt;.</dd>
</dl> <dl> 
<dt>Command variable option</dt> 
<dd> <pre>  sqitch deploy --set $key=$val -s $key2=$val2
  sqitch revert --set $key=$val -s $key2=$val2
  sqitch verify --set $key=$val -s $key2=$val2
  sqitch rework --set $key=$val -s $key2=$val2
  sqitch rework --set-deploy $key=$val --set-revert $key=$val
  sqitch checkout --set $key=$val -s $key2=$val2
  sqitch checkout --set-deploy $key=$val --set-revert $key=$val
    </pre> </dd> 
<dt>&quot;target.$target.variables&quot;</dt> 
<dd> <pre>  sqitch target add $target --set $key=$val -s $key2=$val2
  sqitch target alter $target --set $key=$val -s $key2=$val2
    </pre> </dd> 
<dt>&quot;engine.$engine.variables&quot;</dt> 
<dd> <pre>  sqitch engine add $engine --set $key=$val -s $key2=$val2
  sqitch engine alter $engine --set $key=$val -s $key2=$val2
    </pre> </dd> 
<dt>&quot;$command.variables&quot;</dt> 
<dd> <pre>  sqitch config deploy.variables.$key $val
  sqitch config revert.variables.$key $val
  sqitch config verify.variables.$key $val
    </pre> </dd> 
<dt>&quot;core.variables&quot;</dt> 
<dd> <pre>  sqitch init $project --set $key=$val -s $key2=$val2
  sqitch config core.variables.$key $val
  sqitch config core.variables.$key2 $val2
    </pre> </dd>
</dl> 
<dl> 
<dt>&quot;deploy_dir&quot;</dt> 
<dd>The directory in which project deploy scripts can be found. Defaults to <i>&quot;$top_dir/deploy&quot;</i><i></i>. If you need a different directory, specify it via the following:</dd>
</dl> <dl> 
<dt>&quot;target.$target.deploy_dir&quot;</dt> 
<dd> <pre>  sqitch target add $target --dir deploy=$deploy_dir
  sqitch target alter $target --dir deploy=$deploy_dir
    </pre> </dd> 
<dt>&quot;engine.$engine.deploy_dir&quot;</dt> 
<dd> <pre>  sqitch engine add $engine --dir deploy=$deploy_dir
  sqitch engine alter --dir deploy=$deploy_dir
    </pre> </dd> 
<dt>&quot;core.deploy_dir&quot;</dt> 
<dd> <pre>  sqitch init $project --dir deploy=$deploy_dir
  sqitch config core.deploy_dir $deploy_dir
    </pre> </dd>
</dl> 
<dl> 
<dt>&quot;revert_dir&quot;</dt> 
 
<dt><i>&quot;$top_dir/deploy&quot;</i><i></i></dt> 
<dd>The directory in which project revert scripts can be found. Defaults to <i>&quot;$top_dir/revert&quot;</i><i></i>. If you need a different directory, specify it via the following:</dd>
</dl> <dl> 
<dt>&quot;target.$target.revert_dir&quot;</dt> 
<dd> <pre>  sqitch target add $target --dir revert=$revert_dir
  sqitch target alter $target --dir revert=$revert_dir
    </pre> </dd> 
<dt>&quot;engine.$engine.revert_dir&quot;</dt> 
<dd> <pre>  sqitch engine add $engine --dir revert=$revert_dir
  sqitch engine alter --dir revert=$revert_dir
    </pre> </dd> 
<dt>&quot;core.revert_dir&quot;</dt> 
<dd> <pre>  sqitch init $project --dir revert=$revert_dir
  sqitch config core.revert_dir $revert_dir
    </pre> </dd>
</dl> 
<dl> 
<dt>&quot;verify_dir&quot;</dt> 
<dd>The directory in which project verify scripts can be found. Defaults to <i>&quot;$top_dir/verify&quot;</i><i></i>. If you need a different directory, specify it via the following:</dd>
</dl> <dl> 
<dt>&quot;target.$target.verify_dir&quot;</dt> 
<dd> <pre>  sqitch target add $target --dir verify=$verify_dir
  sqitch target alter $target --dir verify=$verify_dir
    </pre> </dd> 
<dt>&quot;engine.$engine.verify_dir&quot;</dt> 
<dd> <pre>  sqitch engine add $engine --dir verify=$verify_dir
  sqitch engine alter $engine --dir verify=$verify_dir
    </pre> </dd> 
<dt>&quot;core.verify_dir&quot;</dt> 
<dd> <pre>  sqitch init $project --dir verify=$verify_dir
  sqitch config core.verify_dir $verify_dir
    </pre> </dd>
</dl> 
<dl> 
<dt>&quot;reworked_dir&quot;</dt> 
<dd>The directory in which subdirectories for reworked scripts can be found. Defaults to <i>$top_dir</i><i></i>. If you need a different directory, specify it via the following:</dd>
</dl> <dl> 
<dt>&quot;target.$target.reworked_dir&quot;</dt> 
<dd> <pre>  sqitch target add $target --dir reworked=$reworked_dir
  sqitch target alter $target --dir reworked=$reworked_dir
    </pre> </dd> 
<dt>&quot;engine.$engine.reworked_dir&quot;</dt> 
<dd> <pre>  sqitch engine add $engine --dir reworked=$reworked_dir
  sqitch engine alter $engine --dir reworked=$reworked_dir
    </pre> </dd> 
<dt>&quot;core.reworked_dir&quot;</dt> 
<dd> <pre>  sqitch init $project --dir reworked=$reworked_dir
  sqitch config core.reworked_dir $reworked_dir
    </pre> </dd>
</dl> 
<dl> 
<dt>&quot;reworked_deploy_dir&quot;</dt> 
<dd>The directory in which project deploy scripts can be found. Defaults to <i>&quot;reworked_dir/deploy&quot;</i><i></i>. If you need a different directory, specify it via the following:</dd>
</dl> <dl> 
<dt>&quot;target.$target.reworked_deploy_dir&quot;</dt> 
<dd> <pre>  sqitch target add $target --dir deploy=$reworked_deploy_dir
  sqitch target alter $target --dir deploy=$reworked_deploy_dir
    </pre> </dd> 
<dt>&quot;engine.$engine.reworked_deploy_dir&quot;</dt> 
<dd> <pre>  sqitch engine add $engine --dir deploy=$reworked_deploy_dir
  sqitch engine alter --dir deploy=$reworked_deploy_dir
    </pre> </dd> 
<dt>&quot;core.reworked_deploy_dir&quot;</dt> 
<dd> <pre>  sqitch init $project --dir deploy=$reworked_deploy_dir
  sqitch config core.reworked_deploy_dir $reworked_deploy_dir
    </pre> </dd>
</dl> 
<dl> 
<dt>&quot;reworked_revert_dir&quot;</dt> 
<dd>The directory in which project revert scripts can be found. Defaults to <i>&quot;reworked_dir/revert&quot;</i><i></i>. If you need a different directory, specify it via the following:</dd>
</dl> <dl> 
<dt>&quot;target.$target.reworked_revert_dir&quot;</dt> 
<dd> <pre>  sqitch target add $target --dir revert=$reworked_revert_dir
  sqitch target alter $target --dir revert=$reworked_revert_dir
    </pre> </dd> 
<dt>&quot;engine.$engine.reworked_revert_dir&quot;</dt> 
<dd> <pre>  sqitch engine add $engine --dir revert=$reworked_revert_dir
  sqitch engine alter --dir revert=$reworked_revert_dir
    </pre> </dd> 
<dt>&quot;core.reworked_revert_dir&quot;</dt> 
<dd> <pre>  sqitch init $project --dir revert=$reworked_revert_dir
  sqitch config core.reworked_revert_dir $reworked_revert_dir
    </pre> </dd>
</dl> 
<dl> 
<dt>&quot;reworked_verify_dir&quot;</dt> 
<dd>The directory in which project verify scripts can be found. Defaults to <i>&quot;reworked_dir/verify&quot;</i><i></i>. If you need a different directory, specify it via the following:</dd>
</dl> <dl> 
<dt>&quot;target.$target.reworked_verify_dir&quot;</dt> 
<dd> <pre>  sqitch target add $target --dir verify=$reworked_verify_dir
  sqitch target alter $target --dir verify=$reworked_verify_dir
    </pre> </dd> 
<dt>&quot;engine.$engine.reworked_verify_dir&quot;</dt> 
<dd> <pre>  sqitch engine add $engine --dir verify=$reworked_verify_dir
  sqitch engine alter $engine --dir verify=$reworked_verify_dir
    </pre> </dd> 
<dt>&quot;core.reworked_verify_dir&quot;</dt> 
<dd> <pre>  sqitch init $project --dir verify=$reworked_verify_dir
  sqitch config core.reworked_verify_dir $reworked_verify_dir
    </pre> </dd>
</dl>  <h2>See Also</h2>
<ul> <li>sqitch-init</li> <li>sqitch-target</li> <li>sqitch-engine</li> <li>sqitch-config</li>
</ul> <h2>Sqitch</h2>
<p>Part of the sqitch suite.</p>
