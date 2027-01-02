---
title: "sqitchtutorial(3)"
name: "sqitchtutorial"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitchtutorial/"
description: "sqitchtutorial – A tutorial introduction to Sqitch change management on PostgreSQL"
---

<p>sqitchtutorial - A tutorial introduction to Sqitch change management on PostgreSQL</p> <h2>Synopsis</h2>
<pre><code>  sqitch *</code></pre><h2>Description</h2>
<p>This tutorial explains how to create a sqitch-enabled PostgreSQL project, use a VCS for deployment planning, and work with other developers to make sure changes remain in sync and in the proper order.</p>
<p>We'll start by creating a new project from scratch, a fictional antisocial networking site called Flipr. All examples use Git &lt;https://git-scm.com/&gt; as the VCS and PostgreSQL &lt;https://www.postgresql.org/&gt; as the storage engine, though YugabyteDB &lt;https://www.yugabyte.com/yugabytedb/&gt; and CockroachDB &lt;https://www.cockroachlabs.com/product/&gt; should work just as well. For the most part you can substitute other VCSes and database engines in the examples as appropriate.</p>
<p>If you'd like to manage a database with a different database engine, see one of the following other tutorials:</p>
<dl> 
<dt>SQLite Tutorial</dt> 
 
<dt>Oracle Tutorial</dt> 
 
<dt>MySQL and MariaDB Tutorial</dt> 
 
<dt>Firebird Tutorial</dt> 
 
<dt>Vertica Tutorial</dt> 
 
<dt>Exasol Tutorial</dt> 
 
<dt>Snowflake Tutorial</dt> 
 
<dt>ClickHouse Tutorial</dt> 

</dl> <h2>Starting a New Project</h2>
<p>Usually the first thing to do when starting a new project is to create a source code repository. So let's do that with Git:</p>

<pre>  &gt; mkdir flipr
  &gt; cd flipr
  &gt; git init .
  Initialized empty Git repository in /flipr/.git/
  &gt; touch README.md
  &gt; git add .
  &gt; git commit -am 'Initialize project, add README.'
</pre>
<p>If you're a Git user and want to follow along the history, the repository used in these examples is on GitHub &lt;https://github.com/sqitchers/sqitch-intro&gt;.</p>
<p>Now that we have a repository, let's get started with Sqitch. Every Sqitch project must have a name associated with it, and, optionally, a unique URI. We recommend including the URI, as it increases the uniqueness of object identifiers internally, and will prevent the deployment of a different project with the same name. So let's specify one when we initialize Sqitch:</p>

<pre>  &gt; sqitch init flipr --uri https://github.com/sqitchers/sqitch-intro/ --engine pg
  Created sqitch.conf
  Created sqitch.plan
  Created deploy/
  Created revert/
  Created verify/
</pre>
<p>Let's have a look at <i>sqitch.conf</i>:</p>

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
<p>Good, it picked up on the fact that we're creating changes for the PostgreSQL engine, thanks to the &quot;--engine pg&quot; option, and saved it to the file. Furthermore, it wrote a commented-out &quot;[engine &quot;pg&quot;]&quot; section with all the available PostgreSQL engine-specific settings commented out and ready to be edited as appropriate. This configuration will also fork for YugabyteDB &lt;https://www.yugabyte.com/yugabytedb/&gt; databases, too. For CockroachDB &lt;https://www.cockroachlabs.com/product/&gt;, use &quot;--engine cockroach&quot;, instead, and replace any instance of &quot;pg&quot; with &quot;cockroach&quot; in the rest of this document.</p>
<p>By default, Sqitch will read <i>sqitch.conf</i> in the current directory for settings. But it will also read <i>~/.sqitch/sqitch.conf</i> for user-specific settings. Since PostgreSQL's &quot;psql&quot; client is not in the path on my system, let's go ahead and tell it where to find the client on our computer (don't <br/> bother if you're using the Docker image &lt;https://hub.docker.com/r/sqitch/sqitch/&gt; because it uses the client inside the container, not on your host machine):</p>

<pre>  &gt; sqitch config --user engine.pg.client /opt/local/pgsql/bin/psql
</pre>
<p>And let's also tell it who we are, since this data will be used in all of our projects:</p>

<pre>  &gt; sqitch config --user user.name 'Marge N. O’Vera'
  &gt; sqitch config --user user.email 'marge@example.com'
</pre>
<p>Have a look at <i>~/.sqitch/sqitch.conf</i> and you'll see this:</p>

<pre>  &gt; cat ~/.sqitch/sqitch.conf
  [engine &quot;pg&quot;]
        client = /opt/local/pgsql/bin/psql
  [user]
        name = Marge N. O’Vera
        email = marge@example.com
</pre>
<p>Which means that Sqitch should be able to find &quot;psql&quot; for any project, and that it will always properly identify us when planning and committing changes.</p>
<p>Back to the repository. Have a look at the plan file, <i>sqitch.plan</i>:</p>

<pre>  &gt; cat sqitch.plan
  %syntax-version=1.0.0
  %project=flipr
  %uri=https://github.com/sqitchers/sqitch-intro/
</pre>
<p>Note that it has picked up on the name and URI of the app we're building. Sqitch uses this data to manage cross-project dependencies. The &quot;%syntax-version&quot; pragma is always set by Sqitch, so that it always knows how to parse the plan, even if the format changes in the future.</p>
<p>Let's commit these changes and start creating the database changes.</p>

<pre>  &gt; git add .
  &gt; git commit -am 'Initialize Sqitch configuration.'
  [main 85e8d7c] Initialize Sqitch configuration.
   2 files changed, 19 insertions(+)
   create mode 100644 sqitch.conf
   create mode 100644 sqitch.plan
</pre> <h2>Our First Change</h2>
<p>First, our project will need a schema. This creates a nice namespace for all of the objects that will be part of the flipr app. Run this command:</p>

<pre>  &gt; sqitch add appschema -n 'Add schema for all flipr objects.'
  Created deploy/appschema.sql
  Created revert/appschema.sql
  Created verify/appschema.sql
  Added &quot;appschema&quot; to sqitch.plan
</pre>
<p>The &quot;add&quot; command adds a database change to the plan and writes deploy, revert, and verify scripts that represent the change. Now we edit these files. The &quot;deploy&quot; script's job is to create the schema. So we add this to <i>deploy/appschema.sql</i>:</p>

<pre>  CREATE SCHEMA flipr;
</pre>
<p>The &quot;revert&quot; script's job is to precisely revert the change to the deploy script, so we add this to <i>revert/appschema.sql</i>:</p>

<pre>  DROP SCHEMA flipr;
</pre>
<p>Now we can try deploying this change. First, we need to create a database to deploy to:</p>

<pre>  &gt; createdb flipr_test
</pre>
<p>Now we tell Sqitch where to send the change via a database URI &lt;https://github.com/libwww-perl/uri-db/&gt;. The examples here use &quot;db:pg:flipr_test&quot;, assuming a passwordless connection on a local socket. If you need to specify a username and hostname, it would be more like &quot;db:pg://postgres@localhost/flipr_test&quot;. For YugabyteDB, you might also need the port, as in &quot;db:pg://postgres@localhost:5433/flipr_test&quot;. For CockroachDB, use &quot;db:cockroach:&quot;, as in &quot;db:cockroach://root@localhost:26257/flipr_test&quot;.</p>
<p>Sticking with simply &quot;db:pg:flipr_test&quot; for these examples, we use the &quot;deploy&quot; command to deploy the change:</p>

<pre>  &gt; sqitch deploy db:pg:flipr_test
  Adding registry tables to db:pg:flipr_test
  Deploying to db:pg:flipr_test
    + appschema .. ok
</pre>
<p>First Sqitch created registry tables used to track database changes. The structure and name of the registry varies between databases (PostgreSQL uses a schema to namespace its registry, while SQLite and MySQL use separate databases). Next, Sqitch deploys changes. We only have one so far; the &quot;+&quot; reinforces the idea that the change is being &quot;added&quot; to the database.</p>
<p>With this change deployed, if you connect to the database, you'll be able to see the schema:</p>

<pre>  &gt; psql -d flipr_test -c '\dn flipr'
  List of schemas
   Name  | Owner 
  -------+-------
   flipr | marge
</pre> <h3>Trust, But Verify</h3>
<p>But that's too much work. Do you really want to do something like that after every deploy?</p>
<p>Here's where the &quot;verify&quot; script comes in. Its job is to test that the deploy did what it was supposed to. It should do so without regard to any data that might be in the database, and should throw an error if the deploy was not successful. In PostgreSQL, the simplest way to do so for non-queryable objects such as schemas is to take advantage the access privilege inquiry functions &lt;https://www.postgresql.org/docs/current/static/functions-info.html#FUNCTIONS-INFO-ACCESS-TABLE&gt;. These functions conveniently throw exceptions if the object being inquired does not exist. For our new schema, has_schema_privilege() will do very nicely. Put this query into <i>verify/appschema.sql</i>:</p>

<pre>  SELECT pg_catalog.has_schema_privilege('flipr', 'usage');
</pre>
<p><b>Important!</b> This query isn't verifying that the user has &quot;usage&quot; privilege on schema &quot;flipr&quot;. The verification will pass even if the current user has no usage rights.</p>
<p><b>Important!</b> Both &quot;SELECT false;&quot; and &quot;SELECT true;&quot; queries will successfully pass &quot;verify&quot; step. Only queries that raise an exception will fail.</p>
<p>Such functionality may not be available to other databases, but you can use <i>any</i> query that will throw an exception if the schema doesn't exist. One handy way to do that is to divide by zero if an object doesn't exist. So for other databases, assuming division by zero is fatal, you could do something like this:</p>

<pre>  SELECT 1/COUNT(*) FROM information_schema.schemata WHERE schema_name = 'flipr';
</pre>
<p>In Postgres 9.5+ you can use &quot;PL/pgSQL&quot; anonymous functions with &quot;ASSERT&quot; / &quot;RAISE&quot; statements.</p>

<pre>  DO $$
  BEGIN
     ASSERT (SELECT has_schema_privilege('flipr', 'usage'));
  END $$;
</pre>
<p>You can use variables to perform more complex checks:</p>

<pre>  DO $$
  DECLARE
      result varchar;
  BEGIN
     result := (SELECT name FROM flipr.pipelines WHERE id = 1);
     ASSERT result = 'Example';
  END $$;
</pre>
<p>This example ensures the record with &quot;id=1&quot; in &quot;pipelines&quot; table has &quot;name&quot; field equals 'Example'.</p>
<p>Either way, run the &quot;verify&quot; script with the &quot;verify&quot; command:</p>

<pre>  &gt; sqitch verify db:pg:flipr_test
  Verifying db:pg:flipr_test
    * appschema .. ok
  Verify successful
</pre>
<p>Looks good! If you want to make sure that the verify script correctly dies if the schema doesn't exist, temporarily change the schema name in the script to something that doesn't exist, something like:</p>

<pre>  SELECT pg_catalog.has_schema_privilege('nonesuch', 'usage');
</pre>
<p>Then &quot;verify&quot; again:</p>

<pre>  &gt; sqitch verify db:pg:flipr_test
  Verifying db:pg:flipr_test
    * appschema .. psql:verify/appschema.sql:5: ERROR:  schema &quot;nonesuch&quot; does not exist
  # Verify script &quot;verify/appschema.sql&quot; failed.
  not ok
  
  Verify Summary Report
  ---------------------
  Changes: 1
  Errors:  1
  Verify failed
</pre>
<p>It's even nice enough to tell us what the problem is. Or, for the divide-by-zero example, change the schema name:</p>

<pre>  SELECT 1/COUNT(*) FROM information_schema.schemata WHERE schema_name = 'nonesuch';
</pre>
<p>Then the verify will look something like:</p>

<pre>  &gt; sqitch verify db:pg:flipr_test
  Verifying db:pg:flipr_test
    * appschema .. psql:verify/appschema.sql:5: ERROR:  division by zero
  # Verify script &quot;verify/appschema.sql&quot; failed.
  not ok
  Verify Summary Report
  ---------------------
  Changes: 1
  Errors:  1
  Verify failed
</pre>
<p>Less useful error output, but enough to alert us that something has gone wrong.</p>
<p>Don't forget to change the schema name back before continuing!</p> <h3>Status, Revert, Log, Repeat</h3>
<p>For purely informational purposes, we can always see how a deployment was recorded via the &quot;status&quot; command, which reads the registry tables from the database:</p>

<pre>  &gt; sqitch status db:pg:flipr_test
  # On database db:pg:flipr_test
  # Project:  flipr
  # Change:   c7981df861183412b01be706889e508a63d445ca
  # Name:     appschema
  # Deployed: 2013-12-30 15:27:15 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Let's make sure that we can revert the change:</p>

<pre>  &gt; sqitch revert db:pg:flipr_test
  Revert all changes from db:pg:flipr_test? [Yes]
    - appschema .. ok
</pre>
<p>The &quot;revert&quot; command first prompts to make sure that we really do want to revert. This is to prevent unnecessary accidents. You can pass the &quot;-y&quot; option to disable the prompt. Also, notice the &quot;-&quot; before the change name in the output, which reinforces that the change is being <i>removed</i> from the database. And now the schema should be gone:</p>

<pre>  &gt; psql -d flipr_test -c '\dn flipr'
  List of schemas
   Name | Owner 
  ------+-------
</pre>
<p>And the status message should reflect as much:</p>

<pre>  &gt; sqitch status db:pg:flipr_test
  # On database db:pg:flipr_test
  No changes deployed
</pre>
<p>Of course, since nothing is deployed, the &quot;verify&quot; command has nothing to verify:</p>

<pre>  &gt; sqitch verify db:pg:flipr_test
  Verifying db:pg:flipr_test
  No changes deployed
</pre>
<p>However, we still have a record that the change happened, visible via the &quot;log&quot; command:</p>

<pre>  &gt; sqitch log db:pg:flipr_test
  On database db:pg:flipr_test
  Revert c7981df861183412b01be706889e508a63d445ca
  Name:      appschema
  Committer: Marge N. O’Vera &lt;marge@example.com&gt;
  Date:      2013-12-30 15:38:17 -0800
      Add schema for all flipr objects.
  Deploy c7981df861183412b01be706889e508a63d445ca
  Name:      appschema
  Committer: Marge N. O’Vera &lt;marge@example.com&gt;
  Date:      2013-12-30 15:27:15 -0800
      Add schema for all flipr objects.
</pre>
<p>Note that the actions we took are shown in reverse chronological order, with the revert first and then the deploy.</p>
<p>Cool. Now let's commit it.</p>

<pre>  &gt; git add .
  &gt; git commit -m 'Add flipr schema.'
  [main d812132] Add flipr schema.
   4 files changed, 22 insertions(+)
   create mode 100644 deploy/appschema.sql
   create mode 100644 revert/appschema.sql
   create mode 100644 verify/appschema.sql
</pre>
<p>And then deploy again. This time, let's use the &quot;--verify&quot; option, so that the &quot;verify&quot; script is applied when the change is deployed:</p>

<pre>  &gt; sqitch deploy --verify db:pg:flipr_test
  Deploying changes to db:pg:flipr_test
    + appschema .. ok
</pre>
<p>And now the schema should be back:</p>

<pre>  &gt; psql -d flipr_test -c '\dn flipr'
  List of schemas
   Name  | Owner 
  -------+-------
   flipr | marge
</pre>
<p>When we look at the status, the deployment will be there:</p>

<pre>  &gt; sqitch status db:pg:flipr_test
  # On database db:pg:flipr_test
  # Project:  flipr
  # Change:   c7981df861183412b01be706889e508a63d445ca
  # Name:     appschema
  # Deployed: 2013-12-30 15:40:53 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre> <h2>On Target</h2>
<p>I'm getting a little tired of always having to type &quot;db:pg:flipr_test&quot;, aren't you? This database connection URI &lt;https://github.com/libwww-perl/uri-db/&gt; tells Sqitch how to connect to the deployment target, but we don't have to keep using the URI. We can name the target:</p>

<pre>  &gt; sqitch target add flipr_test db:pg:flipr_test
</pre>
<p>The &quot;target&quot; command, inspired by &quot;git-remote&quot; &lt;https://git-scm.com/docs/git-remote&gt;, allows management of one or more named deployment targets. We've just added a target named &quot;flipr_test&quot;, which means we can use the string &quot;flipr_test&quot; for the target, rather than the URI. But since we're doing so much testing, we can also use the &quot;engine&quot; command to tell Sqitch to deploy to the &quot;flipr_test&quot; target by default:</p>

<pre>  &gt; sqitch engine add pg flipr_test
</pre>
<p>Now we can omit the target argument altogether, unless we need to deploy to another database. Which we will, eventually, but at least our examples will be simpler from here on in, e.g.:</p>

<pre>  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   c7981df861183412b01be706889e508a63d445ca
  # Name:     appschema
  # Deployed: 2013-12-30 15:40:53 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Yay, that allows things to be a little more concise. Let's also make sure that changes are verified after deploying them:</p>

<pre>  &gt; sqitch config --bool deploy.verify true
  &gt; sqitch config --bool rebase.verify true
</pre>
<p>We'll see the &quot;rebase&quot; command a bit later. In the meantime, let's commit the new configuration and and make some more changes!</p>

<pre>  &gt; git commit -am 'Set default deployment target and always verify.'
  [main a6267d3] Set default deployment target and always verify.
   1 file changed, 8 insertions(+)
</pre> <h2>Deploy with Dependency</h2>
<p>Let's add another change, this time to create a table. Our app will need users, of course, so we'll create a table for them. First, add the new change:</p>

<pre>  &gt; sqitch add users --requires appschema -n 'Creates table to track our users.'
  Created deploy/users.sql
  Created revert/users.sql
  Created verify/users.sql
  Added &quot;users [appschema]&quot; to sqitch.plan
</pre>
<p>Note that we're requiring the &quot;appschema&quot; change as a dependency of the new &quot;users&quot; change. Although that change has already been added to the plan and therefore should always be applied before the &quot;users&quot; change, it's a good idea to be explicit about dependencies.</p>
<p>Now edit the scripts. When you're done, <i>deploy/users.sql</i> should look like this:</p>

<pre>  -- Deploy flipr:users to pg
  -- requires: appschema
  BEGIN;
  SET client_min_messages = 'warning';
  CREATE TABLE flipr.users (
      nickname  TEXT        PRIMARY KEY,
      password  TEXT        NOT NULL,
      timestamp TIMESTAMPTZ NOT NULL DEFAULT NOW()
  );
  COMMIT;
</pre>
<p>A few things to notice here. On the second line, the dependence on the &quot;appschema&quot; change has been listed. This doesn't do anything, but the default &quot;deploy&quot; PostgreSQL template lists it here for your reference while editing the file. Useful, right?</p>
<p>Notice that all of the SQL code is wrapped in a transaction. This is handy for PostgreSQL deployments, because PostgreSQL DDLs are transactional. The upshot is that if any part of this deploy script fails, the whole change fails. Such may work less-well for database engines that don't support transactional DDLs.</p>
<p>The table itself will be created in the &quot;flipr&quot; schema. This is why we need to require the &quot;appschema&quot; change.</p>
<p>Now for the verify script. The simplest way to check that the table was created and has the expected columns without touching the data? Just select from the table with a false &quot;WHERE&quot; clause. Add this to <i>verify/users.sql</i>:</p>

<pre>  SELECT nickname, password, timestamp
    FROM flipr.users
   WHERE FALSE;
</pre>
<p>Now for the revert script: all we have to do is drop the table. Add this to <i>revert/users.sql</i>:</p>

<pre>  DROP TABLE flipr.users;
</pre>
<p>Couldn't be much simpler, right? Let's deploy this bad boy:</p>

<pre>  &gt; sqitch deploy
  Deploying changes to flipr_test
    + users .. ok
</pre>
<p>We know, since verification is enabled, that the table must have been created. But for the purposes of visibility, let's have a quick look:</p>

<pre>  &gt; psql -d flipr_test -c '\d flipr.users'
                        Table &quot;flipr.users&quot;
    Column   |           Type           |       Modifiers        
  -----------+--------------------------+------------------------
   nickname  | text                     | not null
   password  | text                     | not null
   timestamp | timestamp with time zone | not null default now()
  Indexes:
      &quot;users_pkey&quot; PRIMARY KEY, btree (nickname)
</pre>
<p>We can also verify all currently deployed changes with the &quot;verify&quot; command:</p>

<pre>  &gt; sqitch verify
  Verifying flipr_test
    * appschema .. ok
    * users ...... ok
  Verify successful
</pre>
<p>Now have a look at the status:</p>

<pre>  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   77398e1dbc5fbce58b05eb67d201f15774718727
  # Name:     users
  # Deployed: 2013-12-30 15:51:09 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Success! Let's make sure we can revert the change, as well:</p>

<pre>  &gt; sqitch revert --to @HEAD^ -y
  Reverting changes to appschema from flipr_test
    - users .. ok
</pre>
<p>Note that we've used the &quot;--to&quot; option to specify the change to revert to. And what do we revert to? The symbolic tag @HEAD, when passed to &quot;revert&quot;, always refers to the last change deployed to the database. (For other commands, it refers to the last change in the plan.) Appending the caret (&quot;^&quot;) tells Sqitch to select the change <i>prior</i> to the last deployed change. So we revert to &quot;appschema&quot;, the penultimate change. The other potentially useful symbolic tag is @ROOT, which refers to the first change deployed to the database (or in the plan, depending on the command).</p>
<p>Back to the database. The &quot;users&quot; table should be gone but the &quot;flipr&quot; schema should still be around:</p>

<pre>  &gt; psql -d flipr_test -c '\d flipr.users'
  Did not find any relation named &quot;flipr.users&quot;.
</pre>
<p>The &quot;status&quot; command politely informs us that we have undeployed changes:</p>

<pre>  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   c7981df861183412b01be706889e508a63d445ca
  # Name:     appschema
  # Deployed: 2013-12-30 15:40:53 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Undeployed change:
    * users
</pre>
<p>As does the &quot;verify&quot; command:</p>

<pre>  &gt; sqitch verify
  Verifying flipr_test
    * appschema .. ok
  Undeployed change:
    * users
  Verify successful
</pre>
<p>Note that the verify is successful, because all currently-deployed changes are verified. The list of undeployed changes (just &quot;users&quot; here) reminds us about the current state.</p>
<p>Okay, let's commit and deploy again:</p>

<pre>  &gt; git add .
  &gt; git commit -am 'Add users table.'
  [main d58ea2f] Add users table.
   4 files changed, 31 insertions(+)
   create mode 100644 deploy/users.sql
   create mode 100644 revert/users.sql
   create mode 100644 verify/users.sql
  &gt; sqitch deploy
  Deploying changes to flipr_test
    + users .. ok
</pre>
<p>Looks good. Check the status:</p>

<pre>  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   77398e1dbc5fbce58b05eb67d201f15774718727
  # Name:     users
  # Deployed: 2013-12-30 15:57:14 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Excellent. Let's do some more!</p> <h2>Add Two at Once</h2>
<p>Let's add a couple more changes to add functions for managing users.</p>

<pre>  &gt; sqitch add insert_user --requires users --requires appschema \
    -n 'Creates a function to insert a user.'
  Created deploy/insert_user.sql
  Created revert/insert_user.sql
  Created verify/insert_user.sql
  Added &quot;insert_user [users appschema]&quot; to sqitch.plan
  &gt; sqitch add change_pass --requires users --requires appschema \
    -n 'Creates a function to change a user password.'
  Created deploy/change_pass.sql
  Created revert/change_pass.sql
  Created verify/change_pass.sql
  Added &quot;change_pass [users appschema]&quot; to sqitch.plan
</pre>
<p>Now might be a good time to have a look at the deployment plan:</p>

<pre>  &gt; cat sqitch.plan
  %syntax-version=1.0.0
  %project=flipr
  %uri=https://github.com/sqitchers/sqitch-intro/
  appschema 2013-12-30T23:19:45Z Marge N. O’Vera &lt;marge@example.com&gt; # Add schema for all flipr objects.
  users [appschema] 2013-12-30T23:49:00Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates table to track our users.
  insert_user [users appschema] 2013-12-30T23:57:36Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to insert a user.
  change_pass [users appschema] 2013-12-30T23:57:45Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to change a user password.
</pre>
<p>Each change appears on a single line with the name of the change, a bracketed list of dependencies, a timestamp, the name and email address of the user who planned the change, and a note.</p>
<p>Let's write the code for the new changes. Here's what <i>deploy/insert_user.sql</i> should look like:</p>

<pre>  -- Deploy flipr:insert_user to pg
  -- requires: users
  -- requires: appschema
  
  BEGIN;
  CREATE OR REPLACE FUNCTION flipr.insert_user(
      nickname TEXT,
      password TEXT
  ) RETURNS VOID LANGUAGE SQL SECURITY DEFINER AS $$
      INSERT INTO flipr.users VALUES($1, md5($2));
  $$;
  COMMIT;
</pre>
<p>Here's what <i>verify/insert_user.sql</i> might look like:</p>

<pre>  BEGIN;
  SELECT has_function_privilege('flipr.insert_user(text, text)', 'execute');
  ROLLBACK;
</pre>
<p>We simply take advantage of the fact that has_function_privilege() throws an exception if the specified function does not exist.</p>
<p>And <i>revert/insert_user.sql</i> should look something like this:</p>

<pre>  -- Revert flipr:insert_user from pg
  BEGIN;
  DROP FUNCTION flipr.insert_user(TEXT, TEXT);
  COMMIT;
</pre>
<p>Now for &quot;change_pass&quot;; <i>deploy/change_pass.sql</i> might look like this:</p>

<pre>  -- Deploy flipr:change_pass to pg
  -- requires: users
  -- requires: appschema
  BEGIN;
  CREATE OR REPLACE FUNCTION flipr.change_pass(
      nick    TEXT,
      oldpass TEXT,
      newpass TEXT
  ) RETURNS BOOLEAN LANGUAGE plpgsql SECURITY DEFINER AS $$
  BEGIN
      UPDATE flipr.users
         SET password = md5($3)
       WHERE nickname = $1
         AND password = md5($2);
      RETURN FOUND;
  END;
  $$;
  COMMIT;
</pre>
<p>Use has_function_privilege() in <i>verify/change_pass.sql</i> again:</p>

<pre>  BEGIN;
  SELECT has_function_privilege('flipr.change_pass(text, text, text)', 'execute');
  ROLLBACK;
</pre>
<p>And of course, its &quot;revert&quot; script, <i>revert/change_pass.sql</i>, should look something like:</p>

<pre>  -- Revert flipr:change_pass from pg
  BEGIN;
  DROP FUNCTION flipr.change_pass(TEXT, TEXT, TEXT);
  COMMIT;
</pre>
<p>Try em out!</p>

<pre>  &gt; sqitch deploy
  Deploying changes to flipr_test
    + insert_user .. ok
    + change_pass .. ok
</pre>
<p>Do we have the functions? Of course we do, they were verified. Still, have a look:</p>

<pre>  &gt; psql -d flipr_test -c '\df flipr.*'
                                      List of functions
   Schema |    Name     | Result data type |          Argument data types          |  Type  
  --------+-------------+------------------+---------------------------------------+--------
   flipr  | change_pass | boolean          | nick text, oldpass text, newpass text | normal
   flipr  | insert_user | void             | nickname text, password text          | normal
</pre>
<p>And what's the status?</p>

<pre>  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   01a4f6964b89284525cb5877d222df8be70d1647
  # Name:     change_pass
  # Deployed: 2013-12-30 15:59:44 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Looks good. Let's make sure revert works:</p>

<pre>  &gt; sqitch revert -y --to @HEAD^^
  Reverting changes to users from flipr_test
    - change_pass .. ok
    - insert_user .. ok
  &gt; psql -d flipr_test -c '\df flipr.*'
                         List of functions
   Schema | Name | Result data type | Argument data types | Type 
  --------+------+------------------+---------------------+------
</pre>
<p>Note the use of &quot;@HEAD^^&quot; to specify that the revert be to two changes prior the last deployed change. Looks good. Let's do the commit and re-deploy dance:</p>

<pre>  &gt; git add .
  &gt; git commit -m 'Add `insert_user()` and `change_pass()`.'
  [main c9b4d68] Add `insert_user()` and `change_pass()`.
   7 files changed, 65 insertions(+)
   create mode 100644 deploy/change_pass.sql
   create mode 100644 deploy/insert_user.sql
   create mode 100644 revert/change_pass.sql
   create mode 100644 revert/insert_user.sql
   create mode 100644 verify/change_pass.sql
   create mode 100644 verify/insert_user.sql
 
  &gt; sqitch deploy
  Deploying changes to flipr_test
    + insert_user .. ok
    + change_pass .. ok
  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   01a4f6964b89284525cb5877d222df8be70d1647
  # Name:     change_pass
  # Deployed: 2013-12-30 16:00:50 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
  
  &gt; sqitch verify
  Verifying flipr_test
    * appschema .... ok
    * users ........ ok
    * insert_user .. ok
    * change_pass .. ok
  Verify successful
</pre>
<p>Great, we're fully up-to-date!</p> <h2>Ship It!</h2>
<p>Let's do a first release of our app. Let's call it &quot;1.0.0-dev1&quot; Since we want to have it go out with deployments tied to the release, let's tag it:</p>

<pre>  &gt; sqitch tag v1.0.0-dev1 -n 'Tag v1.0.0-dev1.'
  Tagged &quot;change_pass&quot; with @v1.0.0-dev1
  &gt; git commit -am 'Tag the database with v1.0.0-dev1.'
  [main 0acef3e] Tag the database with v1.0.0-dev1.
   1 file changed, 1 insertion(+)
  &gt; git tag v1.0.0-dev1 -am 'Tag v1.0.0-dev1'
</pre>
<p>We can try deploying to make sure the tag gets picked up like so:</p>

<pre>  &gt; createdb flipr_dev
  &gt; sqitch deploy db:pg:flipr_dev
  Adding registry tables to db:pg:flipr_dev
  Deploying changes to db:pg:flipr_dev
    + appschema ................. ok
    + users ..................... ok
    + insert_user ............... ok
    + change_pass @v1.0.0-dev1 .. ok
</pre>
<p>Great, all four changes were deployed and &quot;change_pass&quot; was tagged with &quot;@v1.0.0-dev1&quot;. Let's have a look at the status:</p>

<pre>  &gt; sqitch status db:pg:flipr_dev
  # On database db:pg:flipr_dev
  # Project:  flipr
  # Change:   01a4f6964b89284525cb5877d222df8be70d1647
  # Name:     change_pass
  # Tag:      @v1.0.0-dev1
  # Deployed: 2013-12-30 16:02:19 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Note the listing of the tag as part of the status message. Now let's bundle everything up for release:</p>

<pre>  &gt; sqitch bundle
  Bundling into bundle/
  Writing config
  Writing plan
  Writing scripts
    + appschema
    + users
    + insert_user
    + change_pass @v1.0.0-dev1
</pre>
<p>Now we can package the <i>bundle</i> directory and distribute it. When it gets installed somewhere, users can use Sqitch to deploy to the database. Let's try deploying it:</p>

<pre>  &gt; cd bundle
  &gt; createdb flipr_prod
  &gt; sqitch deploy db:pg:flipr_prod
  Adding registry tables to db:pg:flipr_prod
  Deploying changes to db:pg:flipr_prod
    + appschema ................. ok
    + users ..................... ok
    + insert_user ............... ok
    + change_pass @v1.0.0-dev1 .. ok
</pre>
<p>Looks much the same as before, eh? Package it up and ship it!</p>

<pre>  &gt; cd ..
  &gt; mv bundle flipr-v1.0.0-dev1
  &gt; tar -czf flipr-v1.0.0-dev1.tgz flipr-v1.0.0-dev1
</pre> <h2>Flip Out</h2>
<p>Now that we've got the basics of user management done, let's get to work on the core of our product, the &quot;flip.&quot; Since other folks are working on other tasks in the repository, we'll work on a branch, so we can all stay out of each other's way. So let's branch:</p>

<pre>  &gt; git checkout -b flips
  Switched to a new branch 'flips'
</pre>
<p>Now we can add a new change to create a table for our flips.</p>

<pre>  &gt; sqitch add flips -r appschema -r users -n 'Adds table for storing flips.'
  Created deploy/flips.sql
  Created revert/flips.sql
  Created verify/flips.sql
  Added &quot;flips [appschema users]&quot; to sqitch.plan
</pre>
<p>You know the drill by now. Edit <i>deploy/flips.sql</i>:</p>

<pre>  -- Deploy flipr:flips to pg
  -- requires: appschema
  -- requires: users
  BEGIN;
  SET client_min_messages = 'warning';
  CREATE TABLE flipr.flips (
      id        BIGSERIAL   PRIMARY KEY,
      nickname  TEXT        NOT NULL REFERENCES flipr.users(nickname),
      body      TEXT        NOT NULL DEFAULT '' CHECK ( length(body) &lt;= 180 ),
      timestamp TIMESTAMPTZ NOT NULL DEFAULT clock_timestamp()
  );
  COMMIT;
</pre>
<p>Edit <i>verify/flips.sql</i>:</p>

<pre>  -- Verify flipr:flips on pg
  BEGIN;
  SELECT id
       , nickname
       , body
       , timestamp
    FROM flipr.flips
   WHERE FALSE;
  ROLLBACK;
</pre>
<p>And edit <i>revert/flips.sql</i>:</p>

<pre>  -- Revert flipr:flips from pg
  BEGIN;
  DROP TABLE flipr.flips;
  COMMIT;
</pre>
<p>And give it a whirl:</p>

<pre>  &gt; sqitch deploy
  Deploying changes to flipr_test
    + flips .. ok
</pre>
<p>Look good?</p>

<pre>  &gt; sqitch status --show-tags
  # On database flipr_test
  # Project:  flipr
  # Change:   4d164ef5986450f00a565735518b1d126f8ee69d
  # Name:     flips
  # Deployed: 2013-12-30 16:34:38 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  # Tag:
  #   @v1.0.0-dev1 - 2013-12-30 16:34:38 -0800 - Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Note the use of &quot;--show-tags&quot; to show all the deployed tags. Now make it so:</p>

<pre>  &gt; git add .
  [flips e8f4655] Add flips table.
  &gt; git commit -am 'Add flips table.'
   4 files changed, 37 insertions(+)
   create mode 100644 deploy/flips.sql
   create mode 100644 revert/flips.sql
   create mode 100644 verify/flips.sql
</pre> <h2>Wash, Rinse, Repeat</h2>
<p>Now comes the time to add functions to manage flips. I'm sure you have things nailed down now. Go ahead and add &quot;insert_flip&quot; and &quot;delete_flip&quot; changes and commit them. The &quot;insert_flip&quot; deploy script might look something like:</p>

<pre>  -- Deploy flipr:insert_flip to pg
  -- requires: flips
  -- requires: appschema
  -- requires: users
  BEGIN;
  CREATE OR REPLACE FUNCTION flipr.insert_flip(
     nickname TEXT,
     body     TEXT
  ) RETURNS BIGINT LANGUAGE sql SECURITY DEFINER AS $$
      INSERT INTO flipr.flips (nickname, body)
      VALUES ($1, $2)
      RETURNING id;
  $$;
  COMMIT;
</pre>
<p>And the &quot;delete_flip&quot; deploy script might look something like:</p>

<pre>  -- Deploy flipr:delete_flip to pg
  -- requires: flips
  -- requires: appschema
  -- requires: users
  BEGIN;
  CREATE OR REPLACE FUNCTION flipr.delete_flip(
     flip_id BIGINT
  ) RETURNS BOOLEAN LANGUAGE plpgsql SECURITY DEFINER AS $$
  BEGIN
      DELETE FROM flipr.flips WHERE id = flip_id;
      RETURN FOUND;
  END;
  $$;
  COMMIT;
</pre>
<p>The &quot;verify&quot; scripts are:</p>

<pre>  -- Verify flipr:insert_flip on pg
  BEGIN;
  SELECT has_function_privilege('flipr.insert_flip(text, text)', 'execute');
  ROLLBACK;
</pre>
<p>And:</p>

<pre>  -- Verify flipr:delete_flip on pg
  BEGIN;
  SELECT has_function_privilege('flipr.delete_flip(bigint)', 'execute');
  ROLLBACK;
</pre>
<p>The &quot;revert&quot; scripts are:</p>

<pre>  -- Revert flipr:insert_flip from pg
  BEGIN;
  DROP FUNCTION flipr.insert_flip(TEXT, TEXT);
  COMMIT;
</pre>
<p>And:</p>

<pre>  -- Revert flipr:delete_flip from pg
  BEGIN;
  DROP FUNCTION flipr.delete_flip(BIGINT);
  COMMIT;
</pre>
<p>Check the example git repository &lt;https://github.com/sqitchers/sqitch-intro&gt; for the complete details. Test &quot;deploy&quot; and &quot;revert&quot;, then commit it to the repository. The status should end up looking something like this:</p>

<pre>  &gt; sqitch status --show-tags
  # On database flipr_test
  # Project:  flipr
  # Change:   9a645034b35fa46df37a3725c480982628cc64ec
  # Name:     delete_flip
  # Deployed: 2013-12-30 16:37:51 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  # Tag:
  #   @v1.0.0-dev1 - 2013-12-30 16:34:38 -0800 - Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Good, we've finished this feature. Time to merge back into &quot;main&quot;.</p> <h3>Emergency</h3>
<p>Let's do it:</p>

<pre>  &gt; git checkout main
  Switched to branch 'main'
  &gt; git pull
  Updating 0acef3e..d4cbd7d
  Fast-forward
   deploy/delete_list.sql | 20 ++++++++++++++++++++
   deploy/insert_list.sql | 17 +++++++++++++++++
   deploy/lists.sql       | 16 ++++++++++++++++
   revert/delete_list.sql |  7 +++++++
   revert/insert_list.sql |  7 +++++++
   revert/lists.sql       |  7 +++++++
   sqitch.plan            |  4 ++++
   verify/delete_list.sql |  7 +++++++
   verify/insert_list.sql |  7 +++++++
   verify/lists.sql       |  9 +++++++++
   10 files changed, 101 insertions(+)
   create mode 100644 deploy/delete_list.sql
   create mode 100644 deploy/insert_list.sql
   create mode 100644 deploy/lists.sql
   create mode 100644 revert/delete_list.sql
   create mode 100644 revert/insert_list.sql
   create mode 100644 revert/lists.sql
   create mode 100644 verify/delete_list.sql
   create mode 100644 verify/insert_list.sql
   create mode 100644 verify/lists.sql
</pre>
<p>Hrm, that's interesting. Looks like someone made some changes to &quot;main&quot;. They added list support. Well, let's see what happens when we merge our changes.</p>

<pre>  &gt; git merge --no-ff flips
  Auto-merging sqitch.plan
  CONFLICT (content): Merge conflict in sqitch.plan
  Automatic merge failed; fix conflicts and then commit the result.
</pre>
<p>Oh, a conflict in <i>sqitch.plan</i>. Not too surprising, since both the merged &quot;lists&quot; branch and our &quot;flips&quot; branch added changes to the plan. Let's try a different approach.</p>
<p>The truth is, we got lazy. Those changes when we pulled main from the origin should have raised a red flag. It's considered a bad practice not to look at what's changed in &quot;main&quot; before merging in a branch. What one <i>should</i> do is either:</p>
<ul> <li>Rebase the <i>flips</i> branch from main before merging. This &quot;rewinds&quot; the branch changes, pulls from &quot;main&quot;, and then replays the changes back on top of the pulled changes.</li> <li>Create a patch and apply <i>that</i> to main. This is the sort of thing you might have to do if you're sending changes to another user, especially if the VCS is not Git.</li>
</ul>
<p>So let's restore things to how they were at main:</p>

<pre>  &gt; git reset --hard HEAD
  HEAD is now at ff60b9b Merge branch 'lists'
</pre>
<p>That throws out our botched merge. Now let's go back to our branch and rebase it on &quot;main&quot;:</p>

<pre>  &gt; git checkout flips
  Switched to branch 'flips'
  &gt; git rebase main
  First, rewinding head to replay your work on top of it...
  Applying: Add flips table.
  Using index info to reconstruct a base tree...
  M     sqitch.plan
  Falling back to patching base and 3-way merge...
  Auto-merging sqitch.plan
  CONFLICT (content): Merge conflict in sqitch.plan
  Failed to merge in the changes.
  Patch failed at 0001 Add flips table.
  The copy of the patch that failed is found in:
     .git/rebase-apply/patch
  When you have resolved this problem, run &quot;git rebase --continue&quot;.
  If you prefer to skip this patch, run &quot;git rebase --skip&quot; instead.
  To check out the original branch and stop rebasing, run &quot;git rebase --abort&quot;.
</pre>
<p>Oy, that's kind of a pain. It seems like no matter what we do, we'll need to resolve conflicts in that file. Except in Git. Fortunately for us, we can tell Git to resolve conflicts in <i>sqitch.plan</i> differently. Because we only ever append lines to the file, we can have it use the &quot;union&quot; merge driver, which, according to its docs &lt;https://git-scm.com/docs/gitattributes#_built-in_merge_drivers&gt;:</p>

<p>Run 3-way file level merge for text files, but take lines from both versions, instead of leaving conflict markers. This tends to leave the added lines in the resulting file in random order and the user should verify the result. Do not use this if you do not understand the implications.</p>
<p>This has the effect of appending lines from all the merging files, which is exactly what we need. So let's give it a try. First, back out the botched rebase:</p>

<pre>  &gt; git rebase --abort
</pre>
<p>Now add the union merge driver to <i>.gitattributes</i> for <i>sqitch.plan</i> and rebase again:</p>

<pre>  &gt; echo sqitch.plan merge=union &gt; .gitattributes
  &gt; git rebase main                            
  First, rewinding head to replay your work on top of it...
  Applying: Add flips table.
  Using index info to reconstruct a base tree...
  M     sqitch.plan
  Falling back to patching base and 3-way merge...
  Auto-merging sqitch.plan
  Applying: Add functions to insert and delete flips.
  Using index info to reconstruct a base tree...
  M     sqitch.plan
  Falling back to patching base and 3-way merge...
  Auto-merging sqitch.plan
</pre>
<p>Ah, that looks a bit better. Let's have a look at the plan:</p>

<pre>  &gt; cat sqitch.plan
  %syntax-version=1.0.0
  %project=flipr
  %uri=https://github.com/sqitchers/sqitch-intro/
  appschema 2013-12-30T23:19:45Z Marge N. O’Vera &lt;marge@example.com&gt; # Add schema for all flipr objects.
  users [appschema] 2013-12-30T23:49:00Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates table to track our users.
  insert_user [users appschema] 2013-12-30T23:57:36Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to insert a user.
  change_pass [users appschema] 2013-12-30T23:57:45Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to change a user password.
  @v1.0.0-dev1 2013-12-31T00:01:22Z Marge N. O’Vera &lt;marge@example.com&gt; # Tag v1.0.0-dev1.
  lists [appschema users] 2013-12-31T00:39:40Z Marge N. O’Vera &lt;marge@example.com&gt; # Adds table for storing lists.
  insert_list [lists appschema users] 2013-12-31T00:41:29Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to insert a list.
  delete_list [lists appschema users] 2013-12-31T00:41:37Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to delete a list.
  flips [appschema users] 2013-12-31T00:32:39Z Marge N. O’Vera &lt;marge@example.com&gt; # Adds table for storing flips.
  insert_flip [flips appschema users] 2013-12-31T00:35:59Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to insert a flip.
  delete_flip [flips appschema users] 2013-12-31T00:36:34Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to delete a flip.
</pre>
<p>Note that it has appended the changes from the merged &quot;lists&quot; branch, and then merged the changes from our &quot;flips&quot; branch. Test it to make sure it works as expected:</p>

<pre>  &gt; sqitch rebase -y
  Reverting all changes from flipr_test
    - delete_flip ............... ok
    - insert_flip ............... ok
    - flips ..................... ok
    - change_pass @v1.0.0-dev1 .. ok
    - insert_user ............... ok
    - users ..................... ok
    - appschema ................. ok
  Deploying changes to flipr_test
    + appschema ................. ok
    + users ..................... ok
    + insert_user ............... ok
    + change_pass @v1.0.0-dev1 .. ok
    + lists ..................... ok
    + insert_list ............... ok
    + delete_list ............... ok
    + flips ..................... ok
    + insert_flip ............... ok
    + delete_flip ............... ok
</pre>
<p>Note the use of &quot;rebase&quot;, which combines a &quot;revert&quot; and a &quot;deploy&quot; into a single command. Handy, right? It correctly reverted our changes, and then deployed them all again in the proper order. So let's commit <i>.gitattributes</i>; seems worthwhile to keep that change:</p>

<pre>  &gt; git add .
  &gt; git commit -m 'Add `.gitattributes` with union merge for `sqitch.plan`.'
  [flips f5ad242] Add `.gitattributes` with union merge for `sqitch.plan`.
   1 file changed, 1 insertion(+)
   create mode 100644 .gitattributes
</pre> <h3>Merges Mastered</h3>
<p>And now, finally, we can merge into &quot;main&quot;:</p>

<pre>  &gt; git checkout main
  Switched to branch 'main'
  &gt; git merge --no-ff flips
  Merge made by the 'recursive' strategy.
   .gitattributes         |  1 +
   deploy/delete_flip.sql | 17 +++++++++++++++++
   deploy/flips.sql       | 16 ++++++++++++++++
   deploy/insert_flip.sql | 17 +++++++++++++++++
   revert/delete_flip.sql |  7 +++++++
   revert/flips.sql       |  7 +++++++
   revert/insert_flip.sql |  7 +++++++
   sqitch.plan            |  3 +++
   verify/delete_flip.sql |  7 +++++++
   verify/flips.sql       | 12 ++++++++++++
   verify/insert_flip.sql |  7 +++++++
   11 files changed, 101 insertions(+)
   create mode 100644 .gitattributes
   create mode 100644 deploy/delete_flip.sql
   create mode 100644 deploy/flips.sql
   create mode 100644 deploy/insert_flip.sql
   create mode 100644 revert/delete_flip.sql
   create mode 100644 revert/flips.sql
   create mode 100644 revert/insert_flip.sql
   create mode 100644 verify/delete_flip.sql
   create mode 100644 verify/flips.sql
   create mode 100644 verify/insert_flip.sql
</pre>
<p>And double-check our work:</p>

<pre>  &gt; cat sqitch.plan
  %syntax-version=1.0.0
  %project=flipr
  %uri=https://github.com/sqitchers/sqitch-intro/
  appschema 2013-12-30T23:19:45Z Marge N. O’Vera &lt;marge@example.com&gt; # Add schema for all flipr objects.
  users [appschema] 2013-12-30T23:49:00Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates table to track our users.
  insert_user [users appschema] 2013-12-30T23:57:36Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to insert a user.
  change_pass [users appschema] 2013-12-30T23:57:45Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to change a user password.
  @v1.0.0-dev1 2013-12-31T00:01:22Z Marge N. O’Vera &lt;marge@example.com&gt; # Tag v1.0.0-dev1.
  lists [appschema users] 2013-12-31T00:39:40Z Marge N. O’Vera &lt;marge@example.com&gt; # Adds table for storing lists.
  insert_list [lists appschema users] 2013-12-31T00:41:29Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to insert a list.
  delete_list [lists appschema users] 2013-12-31T00:41:37Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to delete a list.
  flips [appschema users] 2013-12-31T00:32:39Z Marge N. O’Vera &lt;marge@example.com&gt; # Adds table for storing flips.
  insert_flip [flips appschema users] 2013-12-31T00:35:59Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to insert a flip.
  delete_flip [flips appschema users] 2013-12-31T00:36:34Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to delete a flip.
</pre>
<p>Much much better, a nice clean main now. And because it is now identical to the &quot;flips&quot; branch, we can just carry on. Go ahead and tag it, bundle, and release:</p>

<pre>  &gt; sqitch tag v1.0.0-dev2 -n 'Tag v1.0.0-dev2.'
  Tagged &quot;delete_flip&quot; with @v1.0.0-dev2
  &gt; git commit -am 'Tag the database with v1.0.0-dev2.'
  [main 230603b] Tag the database with v1.0.0-dev2.
   1 file changed, 1 insertion(+)
  &gt; git tag v1.0.0-dev2 -am 'Tag v1.0.0-dev2'
  &gt; sqitch bundle --dest-dir flipr-1.0.0-dev2
  Bundling into flipr-1.0.0-dev2
  Writing config
  Writing plan
  Writing scripts
    + appschema
    + users
    + insert_user
    + change_pass @v1.0.0-dev1
    + lists
    + insert_list
    + delete_list
    + flips
    + insert_flip
    + delete_flip @v1.0.0-dev2
</pre>
<p>Note the use of the &quot;--dest-dir&quot; option to &quot;sqitch bundle&quot;. Just a nicer way to create the top-level directory name so we don't have to rename it from <i>bundle</i>.</p> <h2>In Place Changes</h2>
<p>Uh-oh, someone just noticed that MD5 hashing is not particularly secure. Why? Have a look at this:</p>

<pre>  &gt; psql -d flipr_test -c &quot;
      SELECT flipr.insert_user('foo', 'secr3t'), flipr.insert_user('bar', 'secr3t');
      SELECT * FROM flipr.users;
  &quot;
   nickname |             password             |           timestamp           
  ----------+----------------------------------+-------------------------------
   foo      | 9695da4dd567a19f9b92065f240c6725 | 2013-12-31 00:56:20.240481+00
   bar      | 9695da4dd567a19f9b92065f240c6725 | 2013-12-31 00:56:20.240481+00
</pre>
<p>If user &quot;foo&quot; ever got access to the database, she could quickly discover that user &quot;bar&quot; has the same password and thus be able to exploit the account. Not a great idea. So we need to modify the insert_user() and change_pass() functions to fix that. How?</p>
<p>We'll use &quot;pgcrypto&quot; &lt;https://www.postgresql.org/docs/current/static/pgcrypto.html&gt;'s crypt() function to encrypt passwords with a salt, so that they're all unique. We just add a change to add &quot;pgcrypto&quot; to the database, and then we can use it. The deploy script should be:</p>

<pre>  CREATE EXTENSION pgcrypto;
</pre>
<p>And the revert script should be:</p>

<pre>  DROP EXTENSION pgcrypto;
</pre>

<p>If you're on PostgreSQL 9.0 or lower, you won't be able to deploy &quot;pgcrypto&quot; with a Sqitch change, alas. You'll have to install it manually, like so:</p>
<pre>    psql -d flipr_test -f /path/to/pgsql/share/contrib/pgcrypto.sql
</pre>
<p>Don't forget to do this with your staging and production databases, too. Or consider upgrading to PostgreSQL 9.1 or higher; the SQL-level extension support is amazingly useful.</p> <p>We're going to use the crypt() and gen_salt() functions, so in the &quot;verify&quot; script, let's make sure that the extension exists <i>and</i> that both those functions exist:</p>

<pre>  SELECT 1/count(*) FROM pg_extension WHERE extname = 'pgcrypto';
  SELECT has_function_privilege('crypt(text, text)', 'execute');
  SELECT has_function_privilege('gen_salt(text)', 'execute');
</pre>
<p>Now we can use &quot;pgcrypto&quot;. But how to deploy the changes to insert_user() and change_pass()?</p>
<p>Normally, modifying functions in database changes is a PITA &lt;https://www.urbandictionary.com/define.php?term=pita&gt;. You have to make changes like these:</p>
<dl> 
<dt>1.</dt> 
<dd>Copy <i>deploy/insert_user.sql</i> to <i>deploy/insert_user_crypt.sql</i>.</dd> 
<dt>2.</dt> 
<dd>Edit <i>deploy/insert_user_crypt.sql</i> to switch from MD5() to crypt() and to add a dependency on the &quot;pgcrypto&quot; change.</dd> 
<dt>3.</dt> 
<dd>Copy <i>deploy/insert_user.sql</i> to <i>revert/insert_user_crypt.sql</i>. Yes, copy the original change script to the new revert change.</dd> 
<dt>4.</dt> 
<dd>Copy <i>verify/insert_user.sql</i> to <i>verify/insert_user_crypt.sql</i>.</dd> 
<dt>5.</dt> 
<dd>Edit <i>verify/insert_user_crypt.sql</i> to test that the function now properly uses crypt().</dd> 
<dt>6.</dt> 
<dd>Test the changes to make sure you can deploy and revert the &quot;insert_user_crypt&quot; change.</dd> 
<dt>7.</dt> 
<dd>Now do the same for the &quot;change_pass&quot; scripts.</dd>
</dl>
<p>But you can have Sqitch do it for you. The only requirement is that a tag appear between the two instances of a change we want to modify. In general, you're going to make a change like this after a release, which you've tagged anyway, right? Well we have, with &quot;@v1.0.0-dev2&quot; added in the previous section. With that, we can let Sqitch do most of the hard work for us, thanks to the &quot;rework&quot; command, which is similar to &quot;add&quot;, including support for the &quot;--requires&quot; option:</p>

<pre>  &gt; sqitch rework insert_user --requires pgcrypto -n 'Change insert_user to use pgcrypto.'
  Added &quot;insert_user [insert_user@v1.0.0-dev2 pgcrypto]&quot; to sqitch.plan.
  Modify these files as appropriate:
    * deploy/insert_user.sql
    * revert/insert_user.sql
    * verify/insert_user.sql
</pre>
<p>Oh, so we can edit those files in place. Nice! How does Sqitch do it? Well, in point of fact, it has copied the files to stand in for the previous instance of the &quot;insert_user&quot; change, which we can see via &quot;git status&quot;:</p>

<pre>  &gt; git status
  # On branch main
  # Changes not staged for commit:
  #   (use &quot;git add &lt;file&gt;...&quot; to update what will be committed)
  #   (use &quot;git checkout -- &lt;file&gt;...&quot; to discard changes in working directory)
  #
  #     modified:   revert/insert_user.sql
  #     modified:   sqitch.plan
  #
  # Untracked files:
  #   (use &quot;git add &lt;file&gt;...&quot; to include in what will be committed)
  #
  #     deploy/insert_user@v1.0.0-dev2.sql
  #     revert/insert_user@v1.0.0-dev2.sql
  #     verify/insert_user@v1.0.0-dev2.sql
  no changes added to commit (use &quot;git add&quot; and/or &quot;git commit -a&quot;)
</pre>
<p>The &quot;untracked files&quot; part of the output is the first thing to notice. They are all named &quot;insert_user@v1.0.0-dev2.sql&quot;. What that means is: &quot;the &quot;insert_user&quot; change as it was implemented as of the &quot;@v1.0.0-dev2&quot; tag.&quot; These are copies of the original scripts, and thereafter Sqitch will find them when it needs to run scripts for the first instance of the &quot;insert_user&quot; change. As such, it's important not to change them again. But hey, if you're reworking the change, you shouldn't need to.</p>
<p>The other thing to notice is that <i>revert/insert_user.sql</i> has changed. Sqitch replaced it with the original deploy script. As of now, <i>deploy/insert_user.sql</i> and <i>revert/insert_user.sql</i> are identical. This is on the assumption that the deploy script will be changed (we're reworking it, remember?), and that the revert script should actually change things back to how they were before. Of course, the original deploy script may not be idempotent &lt;https://en.wikipedia.org/wiki/Idempotence&gt; -- that is, able to be applied multiple times without changing the result beyond the initial application. If it's not, you will likely need to modify it so that it properly restores things to how they were after the original deploy script was deployed. Or, more simply, it should revert changes back to how they were as-of the deployment of <i>deploy/insert_user@v1.0.0-dev2.sql</i>.</p>
<p>Fortunately, our function deploy scripts are already idempotent, thanks to the use of the &quot;OR REPLACE&quot; expression. No matter how many times a deployment script is run, the end result will be the same instance of the function, with no duplicates or errors.</p>
<p>As a result, there is no need to explicitly add changes. So go ahead. Modify the script to switch to crypt(). Make this change to <i>deploy/insert_user.sql</i>:</p>

<pre>  @@ -1,6 +1,7 @@
   -- Deploy flipr:insert_user to pg
   -- requires: users
   -- requires: appschema
  +-- requires: pgcrypto
 
   BEGIN;
 
  @@ -8,7 +9,7 @@ CREATE OR REPLACE FUNCTION flipr.insert_user(
       nickname TEXT,
       password TEXT
   ) RETURNS VOID LANGUAGE SQL SECURITY DEFINER AS $$
  -    INSERT INTO flipr.users VALUES($1, md5($2));
  +    INSERT INTO flipr.users values($1, crypt($2, gen_salt('md5')));
   $$;
 
   COMMIT;
</pre>
<p>Go ahead and rework the &quot;change_pass&quot; change, too:</p>

<pre>  &gt; sqitch rework change_pass --requires pgcrypto -n 'Change change_pass to use pgcrypto.'
  Added &quot;change_pass [change_pass@v1.0.0-dev2 pgcrypto]&quot; to sqitch.plan.
  Modify these files as appropriate:
    * deploy/change_pass.sql
    * revert/change_pass.sql
    * verify/change_pass.sql
</pre>
<p>And make this change to <i>deploy/change_pass.sql</i>:</p>

<pre>  @@ -1,6 +1,7 @@
   -- Deploy flipr:change_pass to pg
   -- requires: users
   -- requires: appschema
  +-- requires: pgcrypto
 
   BEGIN;
 
  @@ -11,9 +12,9 @@ CREATE OR REPLACE FUNCTION flipr.change_pass(
   ) RETURNS BOOLEAN LANGUAGE plpgsql SECURITY DEFINER AS $$
   BEGIN
       UPDATE flipr.users
  -       SET password = md5($3)
  +       SET password = crypt($3, gen_salt('md5'))
        WHERE nickname = $1
  -       AND password = md5($2);
  +       AND password = crypt($2, password);
       RETURN FOUND;
   END;
   $$;
</pre>
<p>And then try a deployment:</p>

<pre>  &gt; sqitch deploy
  Deploying changes to flipr_test
    + insert_user .. ok
    + change_pass .. ok
</pre>
<p>So, are the changes deployed?</p>

<pre>  &gt; psql -d flipr_test -c &quot;
      DELETE FROM flipr.users;
      SELECT flipr.insert_user('foo', 'secr3t'), flipr.insert_user('bar', 'secr3t');
      SELECT * FROM flipr.users;
  &quot;
   nickname |              password              |           timestamp           
  ----------+------------------------------------+-------------------------------
   foo      | $1$pRNfJjI9$CdcEXJ9xCoJPD.R5Z/7.R1 | 2013-12-31 01:03:15.398572+00
   bar      | $1$Nf1LcU.p$B9sKzdu8vMgu5oxbimo5P1 | 2013-12-31 01:03:15.398572+00
</pre>
<p>Awesome, the stored passwords are different now. But can we revert, even though we haven't written any reversion scripts?</p>

<pre>  &gt; sqitch revert --to @HEAD^^ -y
  Reverting changes to pgcrypto from flipr_test
    - change_pass .. ok
    - insert_user .. ok
</pre>
<p>Did that work, are the MD5() passwords back?</p>

<pre>  &gt; psql -d flipr_test -c &quot;
      DELETE FROM flipr.users;
      SELECT flipr.insert_user('foo', 'secr3t'), flipr.insert_user('bar', 'secr3t');
      SELECT * FROM flipr.users;
  &quot;
   nickname |             password             |           timestamp           
  ----------+----------------------------------+-------------------------------
   foo      | 9695da4dd567a19f9b92065f240c6725 | 2013-12-31 01:03:57.263583+00
   bar      | 9695da4dd567a19f9b92065f240c6725 | 2013-12-31 01:03:57.263583+00
</pre>
<p>Yes, it works! Sqitch properly finds the original instances of these changes in the new script files that include tags.</p>
<p>But what about the verify script? How can we verify that the functions have been modified to use crypt()? I think the simplest thing to do is to examine the body of the function, using pg_get_functiondef() &lt;https://www.postgresql.org/docs/9.2/static/functions-info.html#FUNCTIONS-INFO-CATALOG-TABLE&gt;. So the &quot;insert_user&quot; verify script looks like this:</p>

<pre>  -- Verify flipr:insert_user on pg
  BEGIN;
  SELECT has_function_privilege('flipr.insert_user(text, text)', 'execute');
  SELECT 1/COUNT(*)
    FROM pg_catalog.pg_proc
   WHERE proname = 'insert_user'
     AND pg_get_functiondef(oid) LIKE $$%crypt($2, gen_salt('md5'))%$$;
  ROLLBACK;
</pre>
<p>And the &quot;change_pass&quot; verify script looks like this:</p>

<pre>  -- Verify flipr:change_pass on pg
  BEGIN;
  SELECT has_function_privilege('flipr.change_pass(text, text, text)', 'execute');
  SELECT 1/COUNT(*)
    FROM pg_catalog.pg_proc
   WHERE proname = 'change_pass'
     AND pg_get_functiondef(oid) LIKE $$%crypt($3, gen_salt('md5'))%$$;
  ROLLBACK;
</pre>
<p>Make sure these pass by re-deploying:</p>

<pre>  &gt; sqitch deploy
  Deploying changes to flipr_test
    + insert_user .. ok
    + change_pass .. ok
</pre>
<p>Excellent. Let's go ahead and commit these changes:</p>

<pre>  &gt; git add .
  &gt; git commit -m 'Use pgcrypto to encrypt passwords.'
  [main 4257ae6] Use pgcrypto to encrypt passwords.
   13 files changed, 107 insertions(+), 9 deletions(-)
   create mode 100644 deploy/change_pass@v1.0.0-dev2.sql
   create mode 100644 deploy/insert_user@v1.0.0-dev2.sql
   create mode 100644 revert/change_pass@v1.0.0-dev2.sql
   create mode 100644 revert/insert_user@v1.0.0-dev2.sql
   create mode 100644 verify/change_pass@v1.0.0-dev2.sql
   create mode 100644 verify/insert_user@v1.0.0-dev2.sql
  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   d3ffa30b72abaf9619ae1f0e726026667612f2b1
  # Name:     change_pass
  # Deployed: 2013-12-30 17:05:08 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre> <h2>More to Come</h2>
<p>Sqitch is a work in progress. Better integration with version control systems is planned to make managing idempotent reworkings even easier. Stay tuned.</p> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
