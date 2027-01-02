---
title: "sqitchtutorial-vertica(3)"
name: "sqitchtutorial-vertica"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitchtutorial-vertica/"
description: "sqitchtutorial-vertica – A tutorial introduction to Sqitch change management on Vertica"
---

<p>sqitchtutorial-vertica - A tutorial introduction to Sqitch change management on Vertica</p> <h2>Synopsis</h2>
<pre><code>  sqitch *</code></pre><h2>Description</h2>
<p>This tutorial explains how to create a sqitch-enabled Vertica project, use a VCS for deployment planning, and work with other developers to make sure changes remain in sync and in the proper order.</p>
<p>We'll start by creating a new project from scratch, a fictional antisocial networking site called Flipr. All examples use Git &lt;https://git-scm.com/&gt; as the VCS and Vertica &lt;https://my.vertica.com/&gt; as the storage engine, but for the most part you can substitute other VCSes and database engines in the examples as appropriate.</p>
<p>If you'd like to manage a database with a different database engine, see one of the following other tutorials:</p>
<dl> 
<dt>PostgreSQL, Yugabyte, and CockroachDB Tutorial</dt> 
 
<dt>SQLite Tutorial</dt> 
 
<dt>Oracle Tutorial</dt> 
 
<dt>MySQL and MariaDB Tutorial</dt> 
 
<dt>Firebird Tutorial</dt> 
 
<dt>Exasol Tutorial</dt> 
 
<dt>Snowflake Tutorial</dt> 
 
<dt>ClickHouse Tutorial</dt> 

</dl> <h3>Connection Configuration</h3>
<p>Sqitch requires ODBC to connect to the Vertica database. As such, you'll need to make sure that the Vertica ODBC driver is properly configured. At its simplest, on Unix-like systems, name the driver &quot;Vertica&quot; by adding this entry to &quot;odbcinst.ini&quot; (usually found in &quot;/etc&quot;, &quot;/usr/etc&quot;, or &quot;/usr/local/etc&quot;):</p>

<pre>  [Vertica]
  Description = ODBC for Vertica
  Driver      = /opt/vertica/lib64/libverticaodbc.so
</pre>
<p>And also creating a &quot;vertica.ini&quot; file in the same directory that contains:</p>

<pre>  [Driver]
  DriverManagerEncoding=UTF-16
  ODBCInstLib=/usr/lib64/libodbcinst.so
  ErrorMessagesPath=/opt/vertica/lib64
</pre>
<p>You might also consider naming your database connection by putting an entry in &quot;odbc.ini&quot; (same directory), like so (assuming that Vertica is running on your local host):</p>

<pre>  [dbadmin]
  Description = Vertica dbadmin connection
  Driver = Vertica
  Database = dbadmin
  Servername = localhost
  UserName = dbadmin
  Password = password
  Port = 5433
  Locale = en_US
</pre>
<p>See the Vertica ODBC Documentation &lt;https://my.vertica.com/docs/7.1.x/HTML/index.htm#Authoring/ConnectingToHPVertica/InstallingDrivers/CreatingAnODBCDataSourceNameDSN.htm&gt; for details. Specific links:</p>
<ul> <li>Unix ODBC Configuration &lt;https://my.vertica.com/docs/7.1.x/HTML/index.htm#Authoring/ConnectingToHPVertica/InstallingDrivers/CreatingAnODBCDSNForLinuxSolarisAIXAndHP-UX.htm&gt;</li> <li>Additional Linux ODBC Configuration (&quot;vertica.ini&quot;) &lt;https://my.vertica.com/docs/7.1.x/HTML/index.htm#Authoring/ConnectingToHPVertica/ClientODBC/AdditionalODBCDriverConfigurationSettings.htm&gt;</li> <li>Windows ODBC Configuration &lt;https://my.vertica.com/docs/7.1.x/HTML/index.htm#Authoring/ConnectingToHPVertica/InstallingDrivers/CreatingAnODBCDSNForWindowsClients.htm&gt;</li> <li>Mac OS X ODBC Configuration &lt;https://my.vertica.com/docs/7.1.x/HTML/index.htm#Authoring/ConnectingToHPVertica/InstallingDrivers/CreatingAnODBCDSNForMacintoshOSXClients.htm&gt;</li>
</ul> <h2>Starting a New Project</h2>
<p>Usually the first thing to do when starting a new project is to create a source code repository. So let's do that with Git:</p>

<pre>  &gt; mkdir flipr
  &gt; cd flipr 
  &gt; git init .
  Initialized empty Git repository in /flipr/.git/
  &gt; touch README.md
  &gt; git add .
  &gt; git commit -am 'Initialize project, add README.'
</pre>
<p>If you're a Git user and want to follow along the history, the repository used in these examples is on GitHub &lt;https://github.com/sqitchers/sqitch-vertica-intro&gt;.</p>
<p>Now that we have a repository, let's get started with Sqitch. Every Sqitch project must have a name associated with it, and, optionally, a unique URI. We recommend including the URI, as it increases the uniqueness of object identifiers internally, and will prevent the deployment of a different project with the same name. So let's specify one when we initialize Sqitch:</p>

<pre>  &gt; sqitch init flipr --uri https://github.com/sqitchers/sqitch-vertica-intro/ --engine vertica
  Created sqitch.conf
  Created sqitch.plan
  Created deploy/
  Created revert/
  Created verify/
</pre>
<p>Let's have a look at <i>sqitch.conf</i>:</p>

<pre>  &gt; cat sqitch.conf
  [core]
        engine = vertica
        # plan_file = sqitch.plan
        # top_dir = .
  # [engine &quot;vertica&quot;]
        # target = db:vertica:
        # registry = sqitch
        # client = vsql
</pre>
<p>Good, it picked up on the fact that we're creating changes for the Vertica engine, thanks to the &quot;--engine vertica&quot; option, and saved it to the file. Furthermore, it wrote a commented-out &quot;[engine &quot;vertica&quot;]&quot; section with all the available Vertica engine-specific settings commented out and ready to be edited as appropriate.</p>
<p>By default, Sqitch will read <i>sqitch.conf</i> in the current directory for settings. But it will also read <i>~/.sqitch/sqitch.conf</i> for user-specific settings. Since Vertica's &quot;vsql&quot; client is not in the path on my system, let's go ahead an tell it where to find the client on our computer (don't bother if you're using the Docker image &lt;https://hub.docker.com/r/sqitch/sqitch/&gt; because it uses the client inside the container, not on your host machine):</p>

<pre>  &gt; sqitch config --user engine.vertica.client /opt/vertica/bin/vsql
</pre>
<p>And let's also tell it who we are, since this data will be used in all of our projects:</p>

<pre>  &gt; sqitch config --user user.name 'Marge N. O’Vera'
  &gt; sqitch config --user user.email 'marge@example.com'
</pre>
<p>Have a look at <i>~/.sqitch/sqitch.conf</i> and you'll see this:</p>

<pre>  &gt; cat ~/.sqitch/sqitch.conf
  [engine &quot;vertica&quot;]
        client = /opt/vertica/bin/vsql
  [user]
        name = Marge N. O’Vera
        email = marge@example.com
</pre>
<p>Which means that Sqitch should be able to find &quot;vsql&quot; for any project, and that it will always properly identify us when planning and committing changes.</p>
<p>Back to the repository. Have a look at the plan file, <i>sqitch.plan</i>:</p>

<pre>  &gt; cat sqitch.plan
  %syntax-version=1.0.0
  %project=flipr
  %uri=https://github.com/sqitchers/sqitch-vertica-intro/
</pre>
<p>Note that it has picked up on the name and URI of the app we're building. Sqitch uses this data to manage cross-project dependencies. The &quot;%syntax-version&quot; pragma is always set by Sqitch, so that it always knows how to parse the plan, even if the format changes in the future.</p>
<p>Let's commit these changes and start creating the database changes.</p>

<pre>  &gt; git add .
  &gt; git commit -am 'Initialize Sqitch configuration.'
  [main a42564d] Initialize Sqitch configuration.
   2 files changed, 16 insertions(+), 0 deletions(-)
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
<p>Now we can try deploying this change. We tell Sqitch where to send the change via a database URI &lt;https://github.com/libwww-perl/uri-db/&gt;, assuming the default &quot;dbadmin&quot; database and user and an ODBC driver named &quot;Vertica&quot; (see &quot;Connection Configuration&quot; for details). If you want to first create a database &lt;https://www.vertica.com/docs/8.1.x/HTML/index.htm#Authoring/InstallationGuide/AfterYouInstall/CreatingADatabase.htm&gt;, simply use its name in place of &quot;dbadmin&quot;:</p>

<pre>  &gt; sqitch deploy 'db:vertica://dbadmin:password@localhost:5433/dbadmin?Driver=Vertica'
  Adding registry tables to db:vertica://dbadmin:@localhost:5433/dbadmin?Driver=Vertica
  Deploying changes to db:vertica://dbadmin:@localhost:5433/dbadmin?Driver=Vertica
    + appschema .. ok
</pre>
<p>First Sqitch created registry tables used to track database changes. The structure and name of the registry varies between databases (Vertica uses a schema to namespace its registry, while SQLite and MySQL use separate databases). Next, Sqitch deploys changes. We only have one so far; the &quot;+&quot; reinforces the idea that the change is being &quot;added&quot; to the database.</p>
<p>With this change deployed, if you connect to the database, you'll be able to see the schema:</p>

<pre>  &gt; vsql -U dbadmin -c '\dn flipr'
        List of schemas
   Name  |  Owner  | Comment 
  -------+---------+---------
   flipr | dbadmin |
</pre> <h3>Trust, But Verify</h3>
<p>But that's too much work. Do you really want to do something like that after every deploy?</p>
<p>Here's where the &quot;verify&quot; script comes in. Its job is to test that the deploy did was it was supposed to. It should do so without regard to any data that might be in the database, and should throw an error if the deploy was not successful. In Vertica, the simplest way to do so for schema is probably to simply create an object in the schema. Put this SQL into <i>verify/appschema.sql</i>:</p>

<pre>  CREATE TABLE flipr.verify__ (id int);
  DROP   TABLE flipr.verify__;
</pre>
<p>In truth, you can use <i>any</i> query that generates an SQL error if the schema doesn't exist. Another handy way to do that is to divide by zero if an object doesn't exist. For example, to throw an error when the &quot;flipr&quot; schema does not exist, you could do something like this:</p>

<pre>  SELECT 1/COUNT(*) FROM v_catalog.schemata WHERE schema_name = 'flipr';
</pre>
<p>Either way, run the &quot;verify&quot; script with the &quot;verify&quot; command:</p>

<pre>  &gt; sqitch verify 'db:vertica://dbadmin:password@localhost:5433/dbadmin?Driver=Vertica'
  Verifying db:vertica://dbadmin:@localhost:5433/dbadmin?Driver=Vertica
    * appschema .. ok
  Verify successful
</pre>
<p>Looks good! If you want to make sure that the verify script correctly dies if the schema doesn't exist, temporarily change the schema name in the script to something that doesn't exist, something like:</p>

<pre>  CREATE TABLE nonesuch.verify__ (id int);
</pre>
<p>Then &quot;verify&quot; again:</p>

<pre>  &gt; sqitch verify 'db:vertica://dbadmin:password@localhost:5433/dbadmin?Driver=Vertica'
  Verifying db:vertica://dbadmin:@localhost:5433/dbadmin?Driver=Vertica
    * appschema .. vsql:verify/appschema.sql:5: ROLLBACK 4650:  Schema &quot;nonesuch&quot; does not exist
  # Verify script &quot;verify/appschema.sql&quot; failed.
  not ok
  Verify Summary Report
  ---------------------
  Changes: 1
  Errors:  1
  Verify failed
</pre>
<p>It's even nice enough to tell us what the problem is. Or, for the divide-by-zero example, change the schema name:</p>

<pre>  SELECT 1/COUNT(*) FROM v_catalog.schemata WHERE schema_name = 'nonesuch';
</pre>
<p>Then the verify will look something like:</p>

<pre>  &gt; sqitch verify 'db:vertica://dbadmin:password@localhost:5433/dbadmin?Driver=Vertica'
  Verifying db:vertica://dbadmin:@localhost:5433/dbadmin?Driver=Vertica
    * appschema .. vsql:verify/appschema.sql:5: ERROR 2005:  division by zero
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

<pre>  &gt; sqitch status 'db:vertica://dbadmin:password@localhost:5433/dbadmin?Driver=Vertica'
  # On database db:vertica://dbadmin:@localhost:5433/dbadmin?Driver=Vertica
  # Project:  flipr
  # Change:   f9759f0ed77964b6a3b6c7aa3b6058b4bb7db764
  # Name:     appschema
  # Deployed: 2014-09-04 15:26:28 -0700
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Let's make sure that we can revert the change:</p>

<pre>  &gt; sqitch revert 'db:vertica://dbadmin:password@localhost:5433/dbadmin?Driver=Vertica'
  Revert all changes from db:vertica://dbadmin:@localhost:5433/dbadmin?Driver=Vertica? [Yes] 
    - appschema .. ok
</pre>
<p>The &quot;revert&quot; command first prompts to make sure that we really do want to revert. This is to prevent unnecessary accidents. You can pass the &quot;-y&quot; option to disable the prompt. Also, notice the &quot;-&quot; before the change name in the output, which reinforces that the change is being <i>removed</i> from the database. And now the schema should be gone:</p>

<pre>  &gt; vsql -U dbadmin -c '\dn flipr'
      List of schemas
   Name | Owner | Comment 
  ------+-------+---------
  (0 rows)
</pre>
<p>And the status message should reflect as much:</p>

<pre>  &gt; sqitch status 'db:vertica://dbadmin:password@localhost:5433/dbadmin?Driver=Vertica'
  # On database db:vertica://dbadmin:@localhost:5433/dbadmin?Driver=Vertica
  No changes deployed
</pre>
<p>Of course, since nothing is deployed, the &quot;verify&quot; command has nothing to verify:</p>

<pre>  &gt; sqitch verify 'db:vertica://dbadmin:password@localhost:5433/dbadmin?Driver=Vertica'
  Verifying db:vertica://dbadmin:@localhost:5433/dbadmin?Driver=Vertica
  No changes deployed
</pre>
<p>However, we still have a record that the change happened, visible via the &quot;log&quot; command:</p>

<pre>  &gt; sqitch log 'db:vertica://dbadmin:password@localhost:5433/dbadmin?Driver=Vertica'
  On database db:vertica://dbadmin:@localhost:5433/dbadmin?Driver=Vertica
  Revert f9759f0ed77964b6a3b6c7aa3b6058b4bb7db764
  Name:      appschema
  Committer: Marge N. O’Vera &lt;marge@example.com&gt;
  Date:      2014-09-04 16:33:02 -0700
      Add schema for all flipr objects.
  Deploy f9759f0ed77964b6a3b6c7aa3b6058b4bb7db764
  Name:      appschema
  Committer: Marge N. O’Vera &lt;marge@example.com&gt;
  Date:      2014-09-04 15:26:28 -0700
      Add schema for all flipr objects.
</pre>
<p>Note that the actions we took are shown in reverse chronological order, with the revert first and then the deploy.</p>
<p>Cool. Now let's commit it.</p>

<pre>  &gt; git add .
  &gt; git commit -m 'Add flipr schema.'
  [main 9bee4bd] Add flipr schema.
   5 files changed, 197 insertions(+), 0 deletions(-)
   create mode 100644 deploy/appschema.sql
   create mode 100644 revert/appschema.sql
   create mode 100644 sqitch.sql
   create mode 100644 verify/appschema.sql
</pre>
<p>And then deploy again. This time, let's use the &quot;--verify&quot; option, so that the &quot;verify&quot; script is applied when the change is deployed:</p>

<pre>  &gt; sqitch deploy --verify 'db:vertica://dbadmin:password@localhost:5433/dbadmin?Driver=Vertica'
  Deploying changes to db:vertica://dbadmin:@localhost:5433/dbadmin?Driver=Vertica
    + appschema .. ok
</pre>
<p>And now the schema should be back:</p>

<pre>  &gt; vsql -U dbadmin -c '\dn flipr'
        List of schemas
   Name  |  Owner  | Comment 
  -------+---------+---------
   flipr | dbadmin |
</pre>
<p>When we look at the status, the deployment will be there:</p>

<pre>  &gt; sqitch status 'db:vertica://dbadmin:password@localhost:5433/dbadmin?Driver=Vertica'
  # On database db:vertica://dbadmin:@localhost:5433/dbadmin?Driver=Vertica
  # Project:  flipr
  # Change:   f9759f0ed77964b6a3b6c7aa3b6058b4bb7db764
  # Name:     appschema
  # Deployed: 2014-09-04 16:37:38 -0700
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre> <h2>On Target</h2>
<p>I'm getting a little tired of always having to type 'db:vertica://dbadmin:password@localhost:5433/dbadmin?Driver=Vertica', aren't you? This database connection URI &lt;https://github.com/libwww-perl/uri-db/&gt; tells Sqitch how to connect to the deployment target, but we don't have to keep using the URI. We can name the target:</p>

<pre>  &gt; sqitch target add flipr_test 'db:vertica://dbadmin:password@localhost:5433/dbadmin?Driver=Vertica'
</pre>
<p>The &quot;target&quot; command, inspired by &quot;git-remote&quot; &lt;https://git-scm.com/docs/git-remote&gt;, allows management of one or more named deployment targets. We've just added a target named &quot;flipr_test&quot;, which means we can use the string &quot;flipr_test&quot; for the target, rather than the URI. But since we're doing so much testing, we can also tell Sqitch to deploy to the &quot;flipr_test&quot; target by default:</p>

<pre>  &gt; sqitch engine add vertica flipr_test
</pre>
<p>Now we can omit the target argument altogether, unless we need to deploy to another database. Which we will, eventually, but at least our examples will be simpler from here on in, e.g.:</p>

<pre>  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   f9759f0ed77964b6a3b6c7aa3b6058b4bb7db764
  # Name:     appschema
  # Deployed: 2014-09-04 16:37:38 -0700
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
  [main 469779a] Set default deployment target and always verify.
   1 files changed, 8 insertions(+), 0 deletions(-)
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

<pre>  -- Deploy flipr:users to vertica
  -- requires: appschema                                                                          
  CREATE TABLE flipr.users (
      nickname  VARCHAR      PRIMARY KEY,
      password  VARCHAR      NOT NULL,
      fullname  VARCHAR(256) NOT NULL,
      twitter   VARCHAR      NOT NULL,
      timestamp TIMESTAMPTZ  NOT NULL DEFAULT NOW()
  );
</pre>
<p>A few things to notice here. On the second line, the dependence on the &quot;appschema&quot; change has been listed. This doesn't do anything, but the default &quot;deploy&quot; Vertica template lists it here for your reference while editing the file. Useful, right?</p>
<p>The table itself will be created in the &quot;flipr&quot; schema. This is why we need to require the &quot;appschema&quot; change.</p>
<p>Now for the verify script. The simplest way to check that the table was created and has the expected columns without touching the data? Just select from the table with a false &quot;WHERE&quot; clause. Add this to <i>verify/users.sql</i>:</p>

<pre>  SELECT nickname, password, fullname, twitter, timestamp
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

<pre>  &gt; vsql -U dbadmin -c '\d flipr.users'
                                        List of Fields by Tables
   Schema | Table |   Column    |    Type     | Size | Default | Not Null | Primary Key | Foreign Key 
  --------+-------+-------------+-------------+------+---------+----------+-------------+-------------
   flipr  | users | nickname    | varchar(80) |   80 |         | t        | t           | 
   flipr  | users | password    | varchar(80) |   80 |         | t        | f           | 
   flipr  | users | &quot;timestamp&quot; | timestamptz |    8 | now()   | t        | f           |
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
  # Change:   d647ac8c130a7e0b12c9049789e46afb4a4f6e53
  # Name:     users
  # Deployed: 2014-09-04 16:42:45 -0700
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

<pre>  &gt; vsql -U dbadmin -c '\d flipr.users'
  Did not find any relation.
</pre>
<p>The &quot;status&quot; command politely informs us that we have undeployed changes:</p>

<pre>  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   f9759f0ed77964b6a3b6c7aa3b6058b4bb7db764
  # Name:     appschema
  # Deployed: 2014-09-04 16:37:38 -0700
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
  [main c7c24c5] Add users table.
   4 files changed, 18 insertions(+), 0 deletions(-)
   create mode 100644 deploy/users.sql
   create mode 100644 revert/users.sql
   create mode 100644 verify/users.sql
  Deploying changes to flipr_test
    + users .. ok
</pre>
<p>Looks good. Check the status:</p>

<pre>  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   d647ac8c130a7e0b12c9049789e46afb4a4f6e53
  # Name:     users
  # Deployed: 2014-09-04 17:42:53 -0700
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Excellent. Let's do some more!</p> <h2>Add Two at Once</h2>
<p>Let's add a couple more changes. Our app will need to store status messages from users. Let's call them -- and the table to store them -- &quot;flips&quot;. And we'll also need a view that lists user names with their flips. Let's add changes for them both:</p>

<pre>  &gt; sqitch add flips -r appschema -r users -n 'Adds table for storing flips.'
  Created deploy/flips.sql
  Created revert/flips.sql
  Created verify/flips.sql
  Added &quot;flips [appschema users]&quot; to sqitch.plan
  &gt; sqitch add userflips -r appschema -r users -r flips \
        -n 'Creates the userflips view.'
  Created deploy/userflips.sql
  Created revert/userflips.sql
  Created verify/userflips.sql
  Added &quot;userflips [appschema users flips]&quot; to sqitch.plan
</pre>
<p>Now might be a good time to have a look at the deployment plan:</p>

<pre>  &gt; cat sqitch.plan
  %syntax-version=1.0.0
  %project=flipr
  %uri=https://github.com/sqitchers/sqitch-vertica-intro/
  appschema 2014-09-04T18:40:34Z Marge N. O’Vera &lt;marge@example.com&gt; # Add schema for all flipr objects.
  users [appschema] 2014-09-04T23:40:15Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates table to track our users.
  flips [appschema users] 2014-09-05T00:16:58Z Marge N. O’Vera &lt;marge@example.com&gt; # Adds table for storing flips.
  userflips [appschema users flips] 2014-09-05T00:18:43Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates the userflips view.
</pre>
<p>Each change appears on a single line with the name of the change, a bracketed list of dependencies, a timestamp, the name and email address of the user who planned the change, and a note.</p>
<p>Let's write the code for the new changes. Here's what <i>deploy/flips.sql</i> should look like:</p>

<pre>  -- Deploy flipr:flips to vertica
  -- requires: appschema
  -- requires: users
  
  CREATE TABLE flipr.flips (
      id        AUTO_INCREMENT PRIMARY KEY ,
      nickname  VARCHAR        NOT NULL REFERENCES flipr.users(nickname),
      body      VARCHAR(180)   NOT NULL DEFAULT '',
      timestamp TIMESTAMPTZ    NOT NULL DEFAULT clock_timestamp()
  );
</pre>
<p>Here's what <i>verify/flips.sql</i> might look like:</p>

<pre>  -- Verify flipr:flips on vertica
  SELECT id, nickname, body, timestamp
    FROM flipr.flips
   WHERE FALSE;
</pre>
<p>We simply take advantage of the fact that has_function_privilege() throws an exception if the specified function does not exist.</p>
<p>And <i>revert/flips.sql</i> should look something like this:</p>

<pre>  -- Revert flipr:flips from vertica
  DROP TABLE flipr.flips;
</pre>
<p>Now for &quot;userflips&quot;; <i>deploy/userflips.sql</i> might look like this:</p>

<pre>  -- Deploy flipr:userflips to vertica
  -- requires: appschema
  -- requires: users
  -- requires: flips
  CREATE OR REPLACE VIEW flipr.userflips AS
  SELECT f.id, u.nickname, u.fullname, f.body, f.timestamp
    FROM flipr.users u
    JOIN flipr.flips f ON u.nickname = f.nickname;
</pre>
<p>Use a &quot;SELECT&quot; statement in <i>verify/userflips.sql</i> again:</p>

<pre>  -- Verify flipr:userflips on vertica
  SELECT id, nickname, fullname, body, timestamp
    FROM flipr.userflips
   WHERE FALSE;
</pre>
<p>And of course, its &quot;revert&quot; script, <i>revert/userflips.sql</i>, should look something like:</p>

<pre>  -- Revert flipr:userflips from vertica
  DROP VIEW flipr.userflips;
</pre>
<p>Try em out!</p>

<pre>  &gt; sqitch deploy
  Deploying changes to flipr_test
    + flips ...... ok
    + userflips .. ok
</pre>
<p>Do we have the new table and view? Of course we do, they were verified. Still, have a look:</p>

<pre>  &gt; vsql -U dbadmin -c '\dt flipr.flips'
                 List of tables
   Schema | Name  | Kind  |  Owner  | Comment 
  --------+-------+-------+---------+---------
   flipr  | flips | table | dbadmin | 
  &gt; vsql -U dbadmin -c '\dv flipr.userflips'
                    List of View Fields
   Schema |   View    |   Column    |     Type     | Size 
  --------+-----------+-------------+--------------+------
   flipr  | userflips | id          | int          |    8
   flipr  | userflips | nickname    | varchar(80)  |   80
   flipr  | userflips | fullname    | varchar(256) |  256
   flipr  | userflips | body        | varchar(180) |  180
   flipr  | userflips | &quot;timestamp&quot; | timestamptz  |    8
</pre>
<p>And what's the status?</p>

<pre>  &gt; sqitch status 
  # On database flipr_test
  # Project:  flipr
  # Change:   d1f998618fb863d93049a724fd0d2b49a29add86
  # Name:     userflips
  # Deployed: 2014-09-04 17:51:21 -0700
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Looks good. Let's make sure revert works:</p>

<pre>  &gt; sqitch revert -y --to @HEAD^
  Reverting changes to users from flipr_test
    - userflips .. ok
    - flips ...... ok
  &gt;  vsql -U dbadmin -c '\d flipr.flips'
  Did not find any relation.
  &gt; vsql -U dbadmin -c '\dv flipr.userflips'
  No matching relations found.
</pre>
<p>Note the use of &quot;@HEAD^^&quot; to specify that the revert be to two changes prior the last deployed change. Looks good. Let's do the commit and re-deploy dance:</p>

<pre>  &gt; git add .
  &gt; git commit -m 'Add flips table and userflips view.'
  [main c40f23f] Add flips table and userflips view.
   7 files changed, 41 insertions(+), 0 deletions(-)
   create mode 100644 deploy/flips.sql
   create mode 100644 deploy/userflips.sql
   create mode 100644 revert/flips.sql
   create mode 100644 revert/userflips.sql
   create mode 100644 verify/flips.sql
   create mode 100644 verify/userflips.sql
 
  &gt; sqitch deploy
  Deploying changes to flipr_test
    + flips ...... ok
    + userflips .. ok
  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   d1f998618fb863d93049a724fd0d2b49a29add86
  # Name:     userflips
  # Deployed: 2014-09-04 17:59:34 -0700
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
  
  &gt; sqitch verify
  Verifying flipr_test
    * appschema .. ok
    * users ...... ok
    * flips ...... ok
    * userflips .. ok
  Verify successful
</pre>
<p>Great, we're fully up-to-date!</p> <h2>Ship It!</h2>
<p>Let's do a first release of our app. Let's call it &quot;1.0.0-dev1&quot; Since we want to have it go out with deployments tied to the release, let's tag it:</p>

<pre>  &gt; sqitch tag v1.0.0-dev1 -n 'Tag v1.0.0-dev1.'
  Tagged &quot;userflips&quot; with @v1.0.0-dev1
  &gt; git commit -am 'Tag the database with v1.0.0-dev1.'
  [main b07ce3d] Tag the database with v1.0.0-dev1.
   1 files changed, 1 insertions(+), 0 deletions(-)
  &gt; git tag v1.0.0-dev1 -am 'Tag v1.0.0-dev1'
</pre>
<p>We can try deploying to make sure the tag gets picked up like so:</p>

<pre>  &gt; sqitch deploy
  Nothing to deploy (up-to-date)
  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   d1f998618fb863d93049a724fd0d2b49a29add86
  # Name:     userflips
  # Tag:      @v1.0.0-dev1
  # Deployed: 2014-09-04 17:59:34 -0700
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Note the new &quot;Tag&quot; line in the output of &quot;sqitch status&quot;: no new changes needed to be deployed, but Sqitch did deploy the tag on the &quot;userflips&quot; change. Now let's bundle everything up for release:</p>

<pre>  &gt; sqitch bundle
  Bundling into bundle
  Writing config
  Writing plan
  Writing scripts
    + appschema
    + users
    + flips
    + userflips @v1.0.0-dev1
</pre>
<p>Now we can package the <i>bundle</i> directory and distribute it. When it gets installed somewhere, users can use Sqitch to deploy to the database. Let's try deploying it to another database:</p>

<pre>  &gt; cd bundle
  &gt; sqitch deploy db:vertica://dbadmin:password@db.example.com:5433/flipr?Driver=Vertica
  Adding registry tables to db:vertica://dbadmin:@db.example.com:5433/flipr?Driver=Vertica
  Deploying changes to db:vertica://dbadmin:@db.example.com:5433/flipr?Driver=Vertica
    + appschema ............... ok
    + users ................... ok
    + flips ................... ok
    + userflips @v1.0.0-dev1 .. ok
</pre>
<p>Notice how the tag on &quot;userflips&quot; now appears in the deploy output. Nice, eh? Now, package it up and ship it!</p>

<pre>  &gt; cd ..
  &gt; mv bundle flipr-v1.0.0-dev1
  &gt; tar -czf flipr-v1.0.0-dev1.tgz flipr-v1.0.0-dev1
</pre> <h2>Making a Hash of Things</h2>
<p>Now that we've got the basics of the app done, let's add a feature. Gotta track the hashtags associated with flips, right? Let's add a table for them. But since other folks are working on other tasks in the repository, we'll work on a branch, so we can all stay out of each other's way. So let's branch:</p> <h2>Making a Hash of Things</h2>
<p>Now that we've got the basics of the app done, let's add a feature. Gotta track the hashtags associated with flips, right? Let's add a table for them. But since other folks are working on other tasks in the repository, we'll work on a branch, so we can all stay out of each other's way. So let's branch:</p>

<pre>  &gt; git checkout -b hashtags
  Switched to a new branch 'hashtags'
</pre>
<p>Now we can add a new change to create a table for hashtags.</p>

<pre>  &gt; sqitch add hashtags --requires flips -n 'Adds table for storing hashtags.'
  Created deploy/hashtags.sql
  Created revert/hashtags.sql
  Created verify/hashtags.sql
  Added &quot;hashtags [appschema flips]&quot; to sqitch.plan
</pre>
<p>You know the drill by now. Add this to <i>deploy/hashtags.sql</i></p>

<pre>  CREATE TABLE flipr.hashtags (
      flip_id   BIGINT  NOT   NULL REFERENCES flipr.Flips(id),
      hashtag   VARCHAR(128)  NOT NULL,
      PRIMARY KEY (flip_id, hashtag)
  );
</pre>
<p>Again, select from the table in <i>verify/hashtags.sql</i>:</p>

<pre>  SELECT flip_id, hashtag FROM flipr.hashtags WHERE FALSE;
</pre>
<p>And drop it in <i>revert/hashtags.sql</i></p>

<pre>  DROP TABLE flipr.hashtags;
</pre>
<p>And give it a whirl:</p>

<pre>  &gt; sqitch deploy
  Deploying changes to flipr_test
        + hashtags .. ok
</pre>
<p>Look good?</p>

<pre>  &gt; sqitch status --show-tags
  # On database flipr_test
  # Project:  flipr
  # Change:   fda6daef73e0ac12252bf6af5f259ccb207d4197
  # Name:     hashtags
  # Deployed: 2014-09-05 10:46:20 -0700
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  # Tag:
  #   @v1.0.0-dev1 - 2014-09-05 09:09:38 -0700 - Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Note the use of &quot;--show-tags&quot; to show all the deployed tags. Make sure we can revert, too:</p>

<pre>  &gt; sqitch rebase -y --onto @HEAD^
  Reverting changes to userflips @v1.0.0-dev1 from flipr_test
    - hashtags .. ok
  &gt; sqitch deploy
  Deploying changes to flipr_test
    + hashtags .. ok
</pre>
<p>Great! Now make it so:</p>

<pre>  &gt; git add .
  &gt; git commit -m 'Add hashtags table.'
  [hashtags d893e9c] Add hashtags table.
   4 files changed, 18 insertions(+), 0 deletions(-)
   create mode 100644 deploy/hashtags.sql
   create mode 100644 revert/hashtags.sql
   create mode 100644 verify/hashtags.sql
</pre>
<p>Good, we've finished this feature. Time to merge back into &quot;main&quot;.</p> <h3>Emergency</h3>
<p>Let's do it:</p>

<pre>  &gt; git checkout main
  Switched to branch 'main'
  &gt; git pull
  Updating b07ce3d..05d3e5d
  Fast-forward
   deploy/lists.sql |   10 ++++++++++
   revert/lists.sql |    3 +++
   sqitch.plan      |    2 ++
   verify/lists.sql |    5 +++++
   4 files changed, 20 insertions(+), 0 deletions(-)
   create mode 100644 deploy/lists.sql
   create mode 100644 revert/lists.sql
   create mode 100644 verify/lists.sql
</pre>
<p>Hrm, that's interesting. Looks like someone made some changes to &quot;main&quot;. They added list support. Well, let's see what happens when we merge our changes.</p>

<pre>  &gt; git merge --no-ff hashtags
  Auto-merging sqitch.plan
  CONFLICT (content): Merge conflict in sqitch.plan
  Automatic merge failed; fix conflicts and then commit the result.
</pre>
<p>Oh, a conflict in <i>sqitch.plan</i>. Not too surprising, since both the merged &quot;lists&quot; branch and our &quot;hashtags&quot; branch added changes to the plan. Let's try a different approach.</p>
<p>The truth is, we got lazy. Those changes when we pulled main from the origin should have raised a red flag. It's considered a bad practice not to look at what's changed in &quot;main&quot; before merging in a branch. What one <i>should</i> do is either:</p>
<ul> <li>Rebase the <i>hashtags</i> branch from main before merging. This &quot;rewinds&quot; the branch changes, pulls from &quot;main&quot;, and then replays the changes back on top of the pulled changes.</li> <li>Create a patch and apply <i>that</i> to main. This is the sort of thing you might have to do if you're sending changes to another user, especially if the VCS is not Git.</li>
</ul>
<p>So let's restore things to how they were at main:</p>

<pre>  &gt; git reset --hard HEAD
  HEAD is now at 05d3e5d Merge branch 'lists'
</pre>
<p>That throws out our botched merge. Now let's go back to our branch and rebase it on &quot;main&quot;:</p>

<pre>  &gt; git checkout hashtags
  Switched to branch 'hashtags'
  &gt; git rebase main
  First, rewinding head to replay your work on top of it...
  Applying: Add hashtags table.
  Using index info to reconstruct a base tree...
  &lt;stdin&gt;:16: new blank line at EOF.
  +
  warning: 1 line adds whitespace errors.
  Falling back to patching base and 3-way merge...
  Auto-merging sqitch.plan
  CONFLICT (content): Merge conflict in sqitch.plan
  Failed to merge in the changes.
  Patch failed at 0001 Add hashtags table.
  When you have resolved this problem run &quot;git rebase --continue&quot;.
  If you would prefer to skip this patch, instead run &quot;git rebase --skip&quot;.
  To restore the original branch and stop rebasing run &quot;git rebase --abort&quot;.
</pre>
<p>Oy, that's kind of a pain. It seems like no matter what we do, we'll need to resolve conflicts in that file. Except in Git. Fortunately for us, we can tell Git to resolve conflicts in <i>sqitch.plan</i> differently. Because we only ever append lines to the file, we can have it use the &quot;union&quot; merge driver, which, according to its docs &lt;https://git-scm.com/docs/gitattributes#_built-in_merge_drivers&gt;:</p>

<p>Run 3-way file level merge for text files, but take lines from both versions, instead of leaving conflict markers. This tends to leave the added lines in the resulting file in random order and the user should verify the result. Do not use this if you do not understand the implications.</p>
<p>This has the effect of appending lines from all the merging files, which is exactly what we need. So let's give it a try. First, back out the botched rebase:</p>

<pre>  &gt; git rebase --abort
  HEAD is now at d893e9c Add hashtags table.
</pre>
<p>Now add the union merge driver to <i>.gitattributes</i> for <i>sqitch.plan</i> and rebase again:</p>

<pre>  &gt; echo sqitch.plan merge=union &gt; .gitattributes
  &gt; git rebase main
  First, rewinding head to replay your work on top of it...
  Applying: Add hashtags table.
  Using index info to reconstruct a base tree...
  &lt;stdin&gt;:16: new blank line at EOF.
  +
  warning: 1 line adds whitespace errors.
  Falling back to patching base and 3-way merge...
  Auto-merging sqitch.plan
</pre>
<p>Ah, that looks a bit better. Let's have a look at the plan:</p>

<pre>  &gt; cat sqitch.plan
  %syntax-version=1.0.0
  %project=flipr
  %uri=https://github.com/sqitchers/sqitch-vertica-intro/
  appschema 2014-09-04T18:40:34Z Marge N. O’Vera &lt;marge@example.com&gt; # Add schema for all flipr objects.
  users [appschema] 2014-09-04T23:40:15Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates table to track our users.
  flips [appschema users] 2014-09-05T00:16:58Z Marge N. O’Vera &lt;marge@example.com&gt; # Adds table for storing flips.
  userflips [appschema users flips] 2014-09-05T00:18:43Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates the userflips view.
  @v1.0.0-dev1 2014-09-05T16:04:48Z Marge N. O’Vera &lt;marge@example.com&gt; # Tag v1.0.0-dev1.
  lists [appschema users] 2014-09-05T17:33:43Z Marge N. O’Vera &lt;marge@example.com&gt; # Adds table for storing lists.
  hashtags [appschema flips] 2014-09-05T17:39:53Z Marge N. O’Vera &lt;marge@example.com&gt; # Adds table for storing hashtags.
</pre>
<p>Note that it has appended the changes from the merged &quot;lists&quot; branch, and then merged the changes from our &quot;hashtags&quot; branch. Test it to make sure it works as expected:</p>

<pre>  &gt; sqitch rebase -y
  Reverting all changes from flipr_test
    - hashtags ................ ok
    - userflips @v1.0.0-dev1 .. ok
    - flips ................... ok
    - users ................... ok
    - appschema ............... ok
  Deploying changes to flipr_test
    + appschema ............... ok
    + users ................... ok
    + flips ................... ok
    + userflips @v1.0.0-dev1 .. ok
    + lists ................... ok
    + hashtags ................ ok
</pre>
<p>Note the use of &quot;rebase&quot;, which combines a &quot;revert&quot; and a &quot;deploy&quot; into a single command. Handy, right? It correctly reverted our changes, and then deployed them all again in the proper order. So let's commit <i>.gitattributes</i>; seems worthwhile to keep that change:</p>

<pre>  &gt; git add .
  &gt; git commit -m 'Add `.gitattributes` with union merge for `sqitch.plan`.'
  [hashtags 2f065a3] Add `.gitattributes` with union merge for `sqitch.plan`.
   1 files changed, 1 insertions(+), 0 deletions(-)
   create mode 100644 .gitattributes
</pre> <h3>Merges Mastered</h3>
<p>And now, finally, we can merge into &quot;main&quot;:</p>

<pre>  &gt; git checkout main
  Switched to branch 'main'
  &gt; git merge --no-ff hashtags -m &quot;Merge branch 'hashtags'&quot;
  Merge made by recursive.
   .gitattributes      |    1 +
   deploy/hashtags.sql |   10 ++++++++++
   revert/hashtags.sql |    3 +++
   sqitch.plan         |    1 +
   verify/hashtags.sql |    3 +++
   5 files changed, 18 insertions(+), 0 deletions(-)
   create mode 100644 .gitattributes
   create mode 100644 deploy/hashtags.sql
   create mode 100644 revert/hashtags.sql
   create mode 100644 verify/hashtags.sql
</pre>
<p>And double-check our work:</p>

<pre>  &gt; cat sqitch.plan
  %syntax-version=1.0.0
  %project=flipr
  %uri=https://github.com/sqitchers/sqitch-vertica-intro/
  appschema 2014-09-04T18:40:34Z Marge N. O’Vera &lt;marge@example.com&gt; # Add schema for all flipr objects.
  users [appschema] 2014-09-04T23:40:15Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates table to track our users.
  flips [appschema users] 2014-09-05T00:16:58Z Marge N. O’Vera &lt;marge@example.com&gt; # Adds table for storing flips.
  userflips [appschema users flips] 2014-09-05T00:18:43Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates the userflips view.
  @v1.0.0-dev1 2014-09-05T16:04:48Z Marge N. O’Vera &lt;marge@example.com&gt; # Tag v1.0.0-dev1.
  lists [appschema users] 2014-09-05T17:33:43Z Marge N. O’Vera &lt;marge@example.com&gt; # Adds table for storing lists.
  hashtags [appschema flips] 2014-09-05T17:39:53Z Marge N. O’Vera &lt;marge@example.com&gt; # Adds table for storing hashtags.
</pre>
<p>Much much better, a nice clean main now. And because it is now identical to the &quot;hashtags&quot; branch, we can just carry on. Go ahead and tag it, bundle, and release:</p>

<pre>  &gt; sqitch tag v1.0.0-dev2 -n 'Tag v1.0.0-dev2.'
  Tagged &quot;hashtags&quot; with @v1.0.0-dev2
  &gt; git commit -am 'Tag the database with v1.0.0-dev2.'
  [main 8a6a73b] Tag the database with v1.0.0-dev2.
   1 files changed, 1 insertions(+), 0 deletions(-)
  &gt; git tag v1.0.0-dev2 -am 'Tag v1.0.0-dev2'
  &gt; sqitch bundle --dest-dir flipr-1.0.0-dev2
  Bundling into flipr-1.0.0-dev2
  Writing config
  Writing plan
  Writing scripts
    + appschema
    + users
    + flips
    + userflips @v1.0.0-dev1
    + lists
    + hashtags @v1.0.0-dev2
</pre>
<p>Note the use of the &quot;--dest-dir&quot; option to &quot;sqitch bundle&quot;. Just a nicer way to create the top-level directory name so we don't have to rename it from <i>bundle</i>.</p> <h2>In Place Changes</h2>
<p>Well, some folks have been testing the &quot;1.0.0-dev2&quot; release and have demanded that Twitter user links be added to Flipr pages. Why anyone would want to include social network links in an anti-social networking app is beyond us programmers, but we're just the plumbers, right? Gotta go with what Product demands. The upshot is that we need to update the &quot;userflips&quot; view, which is used for the feature in question, to include the Twitter user names.</p>
<p>Normally, modifying views in database changes is a PITA &lt;https://www.urbandictionary.com/define.php?term=pita&gt;. You have to make changes like these:</p>
<dl> 
<dt>1.</dt> 
<dd>Copy <i>deploy/userflips.sql</i> to <i>deploy/userflips_twitter.sql</i>.</dd> 
<dt>2.</dt> 
<dd>Edit <i>deploy/userflips_twitter.sql</i> to drop and re-create the view with the &quot;twitter&quot; column to the view.</dd> 
<dt>3.</dt> 
<dd>Copy <i>deploy/userflips.sql</i> to <i>revert/userflips_twitter.sql</i>. Yes, copy the original change script to the new revert change.</dd> 
<dt>4.</dt> 
<dd>Add a &quot;DROP VIEW&quot; statement to <i>revert/userflips_twitter.sql</i>.</dd> 
<dt>5.</dt> 
<dd>Copy <i>verify/userflips.sql</i> to <i>verify/userflips_twitter.sql</i>.</dd> 
<dt>6.</dt> 
<dd>Modify <i>verify/userflips_twitter.sql</i> to include a check for the &quot;twitter&quot; column.</dd> 
<dt>7.</dt> 
<dd>Test the changes to make sure you can deploy and revert the &quot;userflips_twitter&quot; change.</dd>
</dl>
<p>But you can have Sqitch do most of the work for you. The only requirement is that a tag appear between the two instances of a change we want to modify. In general, you're going to make a change like this after a release, which you've tagged anyway, right? Well we have, with &quot;@v1.0.0-dev2&quot; added in the previous section. With that, we can let Sqitch do most of the hard work for us, thanks to the &quot;rework&quot; command, which is similar to &quot;add&quot;:</p>

<pre>  &gt; sqitch rework userflips -n 'Adds userflips.twitter.'
  Added &quot;userflips [userflips@v1.0.0-dev2]&quot; to sqitch.plan.
  Modify these files as appropriate:
        * deploy/userflips.sql
        * revert/userflips.sql
        * verify/userflips.sql
</pre>
<p>Oh, so we can edit those files in place. Nice! How does Sqitch do it? Well, in point of fact, it has copied the files to stand in for the previous instance of the &quot;userflips&quot; change, which we can see via &quot;git status&quot;:</p>

<pre>  &gt; git status
  # On branch main
  # Changed but not updated:
  #   (use &quot;git add &lt;file&gt;...&quot; to update what will be committed)
  #   (use &quot;git checkout -- &lt;file&gt;...&quot; to discard changes in working directory)
  #
  #     modified:   revert/userflips.sql
  #     modified:   sqitch.plan
  #
  # Untracked files:
  #   (use &quot;git add &lt;file&gt;...&quot; to include in what will be committed)
  #
  #     deploy/userflips@v1.0.0-dev2.sql
  #     revert/userflips@v1.0.0-dev2.sql
  #     verify/userflips@v1.0.0-dev2.sql
  no changes added to commit (use &quot;git add&quot; and/or &quot;git commit -a&quot;)
</pre>
<p>The &quot;untracked files&quot; part of the output is the first thing to notice. They're all named &quot;userflips@v1.0.0-dev2.sql&quot;. What that means is: &quot;the &quot;userflips&quot; change as it was implemented as of the &quot;@v1.0.0-dev2&quot; tag.&quot; These are copies of the original scripts, and thereafter Sqitch will find them when it needs to run scripts for the first instance of the &quot;userflips&quot; change. As such, it's important not to change them again. But hey, if you're reworking the change, you shouldn't need to.</p>
<p>The other thing to notice is that <i>revert/userflips.sql</i> has changed. Sqitch replaced it with the original deploy script. As of now, <i>deploy/userflips.sql</i> and <i>revert/userflips.sql</i> are identical. This is on the assumption that the deploy script will be changed (we're reworking it, remember?), and that the revert script should actually change things back to how they were before. Of course, the original deploy script may not be idempotent &lt;https://en.wikipedia.org/wiki/Idempotence&gt; -- that is, able to be applied multiple times without changing the result beyond the initial application. If it's not, you will likely need to modify it so that it properly restores things to how they were after the original deploy script was deployed. Or, more simply, it should revert changes back to how they were as-of the deployment of <i>deploy/userflips@v1.0.0-dev2.sql</i>.</p>
<p>Fortunately, our function deploy scripts are already idempotent, thanks to the use of the &quot;OR REPLACE&quot; expression. No matter how many times a deployment script is run, the end result will be the same instance of the function, with no duplicates or errors.</p>
<p>As a result, there is no need to explicitly add changes. So go ahead. Modify the script to add the &quot;twitter&quot; column to the view. Make this change to <i>deploy/userflips.sql</i>:</p>

<pre>  @@ -4,8 +4,9 @@
 
   BEGIN;
 
  @@ -4,6 +4,6 @@
   -- requires: flips
 
   CREATE OR REPLACE VIEW flipr.userflips AS
  -SELECT f.id, u.nickname, u.fullname, f.body, f.timestamp
  +SELECT f.id, u.nickname, u.fullname, u.twitter, f.body, f.timestamp
     FROM flipr.users u
     JOIN flipr.flips f ON u.nickname = f.nickname;
</pre>
<p>Next, modify <i>verify/userflips.sql</i> to check for the &quot;twitter&quot; column. Here's the diff:</p>

<pre>  @@ -1,6 +1,6 @@
   -- Verify flipr:userflips on vertica
 
  -SELECT id, nickname, fullname, body, timestamp
  +SELECT id, nickname, fullname, twitter, body, timestamp
     FROM flipr.userflips
    WHERE FALSE;
</pre>
<p>Now try a deployment:</p>

<pre>  &gt; sqitch deploy
  Deploying changes to flipr_test
        + userflips .. ok
</pre>
<p>So, are the changes deployed?</p>

<pre>  &gt; vsql -U dbadmin -c '\dv flipr.userflips'
                    List of View Fields
   Schema |   View    |   Column    |     Type     | Size 
  --------+-----------+-------------+--------------+------
   flipr  | userflips | id          | int          |    8
   flipr  | userflips | nickname    | varchar(80)  |   80
   flipr  | userflips | fullname    | varchar(256) |  256
   flipr  | userflips | twitter     | varchar(80)  |   80
   flipr  | userflips | body        | varchar(180) |  180
   flipr  | userflips | &quot;timestamp&quot; | timestamptz  |    8
</pre>
<p>Awesome, the view now includes the &quot;twitter&quot; column. But can we revert?</p>

<pre>  &gt; sqitch revert --to @HEAD^ -y
  Reverting changes to hashtags @v1.0.0-dev2 from flipr_test
        - userflips .. ok
</pre>
<p>Did that work, is the &quot;twitter&quot; column gone?</p>

<pre>  &gt; vsql -U dbadmin -c '\dv flipr.userflips'
                    List of View Fields
   Schema |   View    |   Column    |     Type     | Size 
  --------+-----------+-------------+--------------+------
   flipr  | userflips | id          | int          |    8
   flipr  | userflips | nickname    | varchar(80)  |   80
   flipr  | userflips | fullname    | varchar(256) |  256
   flipr  | userflips | twitter     | varchar(80)  |   80
   flipr  | userflips | body        | varchar(180) |  180
   flipr  | userflips | &quot;timestamp&quot; | timestamptz  |    8
</pre>
<p>Yes, it works! Sqitch properly finds the original instances of these changes in the new script files that include tags.</p>
<p>Excellent. Let's go ahead and commit these changes:</p>

<pre>  &gt; git add .
  &gt; git commit -m 'Add the twitter column to the userflips view.'
  [main 95d6dd0] Add the twitter column to the userflips view.
   7 files changed, 30 insertions(+), 4 deletions(-)
   create mode 100644 deploy/userflips@v1.0.0-dev2.sql
   create mode 100644 revert/userflips@v1.0.0-dev2.sql
   create mode 100644 verify/userflips@v1.0.0-dev2.sql
</pre> <h2>More to Come</h2>
<p>Sqitch is a work in progress. Better integration with version control systems is planned to make managing idempotent reworkings even easier. Stay tuned.</p> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
