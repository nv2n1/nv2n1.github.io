---
title: "sqitchtutorial-clickhouse(3)"
name: "sqitchtutorial-clickhouse"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitchtutorial-clickhouse/"
description: "sqitchtutorial-clickhouse – A tutorial introduction to Sqitch change management on ClickHouse"
---

<p>sqitchtutorial-clickhouse - A tutorial introduction to Sqitch change management on ClickHouse</p> <h2>Synopsis</h2>
<pre><code>  sqitch *</code></pre><h2>Description</h2>
<p>This tutorial explains how to create a sqitch-enabled ClickHouse project, use a VCS for deployment planning, and work with other developers to make sure changes remain in sync and in the proper order.</p>
<p>We'll start by creating a new project from scratch, a fictional antisocial networking site called Flipr. All examples use Git &lt;https://git-scm.com/&gt; as the VCS and ClickHouse &lt;https://clickhouse.com/clickhouse&gt; as the storage engine, but for the most part you can substitute other VCSes and database engines in the examples as appropriate.</p>
<p>If you'd like to manage a database with a different database engine, see one of the following other tutorials:</p>
<dl> 
<dt>PostgreSQL, Yugabyte, and CockroachDB Tutorial</dt> 
 
<dt>SQLite Tutorial</dt> 
 
<dt>Oracle Tutorial</dt> 
 
<dt>MySQL and MariaDB Tutorial</dt> 
 
<dt>Firebird Tutorial</dt> 
 
<dt>Vertica Tutorial</dt> 
 
<dt>Exasol Tutorial</dt> 
 
<dt>Snowflake Tutorial</dt> 
 
<dt>ClickHouse Tutorial</dt> 

</dl> <h3>Connection Configuration</h3>
<p>Sqitch requires ClickHouse v25.8 or higher for its support for lightweight updates and deletes. If you've upgraded an instance from an earlier version, be sure to &quot;SET compatibility = '25.8'&quot; or higher.</p>
<p>Sqitch requires ODBC to connect to the ClickHouse database. As such, you'll need to make sure that the ClickHouse ODBC driver &lt;https://github.com/ClickHouse/clickhouse-odbc&gt; is installed and properly configured. At its simplest, on Unix-like systems, name the driver &quot;ClickHouse&quot; by adding this entry to &quot;odbcinst.ini&quot; (usually found in &quot;/etc&quot;, &quot;/usr/etc&quot;, or &quot;/usr/local/etc&quot;):</p>

<pre>  [ClickHouse]
  Description = Unicode ODBC Driver for ClickHouse
  Driver      = /opt/clickhouse/lib/libclickhouseodbcw.so
</pre>
<p>Note the use of the Unicode rather than the ANSI driver. Also, you might need to adjust the path depending on the version of the ODBC driver, and where you installed it. Consult the documentation for your ODBC driver manager (e.g., UnixODBC &lt;https://www.unixodbc.org&gt; or iODBC &lt;https://www.iodbc.org&gt;) for details.</p>
<p>With this configured, Sqitch target URIs can specify the driver name like so:</p>

<pre>  db:clickhouse://user:pass@host:port/dbname?Driver=ClickHouse
</pre>
<p><i>Ports</i></p>
<p>In addition to the ODBC connection Sqitch uses to maintain its registry tables, it depends on the &quot;ClickHouse Client|https://clickhouse.com/docs/interfaces/cli&quot; to run change scripts. As such, Sqitch requires on both the HTTP and Native ports &lt;https://clickhouse.com/docs/guides/sre/network-ports&gt; to connect.\ The port provided as part of a URI will determines the HTTP port used by ODBC. Therefore, if your ClickHouse server uses a non-standard Native port (other than 9004 or 9440 for encrypted connections), you'll need to specify the native port via the &quot;NativePort&quot; query parameter:</p>

<pre>  db:clickhouse://user:pass@host:port/dbname?Driver=ClickHouse?NativePort=9999
</pre> <h2>Starting a New Project</h2>
<p>Usually the first thing to do when starting a new project is to create a source code repository. So let's do that with Git:</p>

<pre>  &gt; mkdir flipr
  &gt; cd flipr
  &gt; git init .
  Initialized empty Git repository in /flipr/.git/
  &gt; touch README.md
  &gt; git add .
  &gt; git commit -am 'Initialize project, add README.'
  [main (root-commit) 046b8f5] Initialize project, add README.
   1 file changed, 38 insertions(+)
   create mode 100644 README.md
</pre>
<p>If you're a Git user and want to follow along the history, the repository used in these examples is on GitHub &lt;https://github.com/sqitchers/sqitch-clickhouse-intro&gt;.</p>
<p>Now that we have a repository, let's get started with Sqitch. Every Sqitch project must have a name associated with it, and, optionally, a unique URI. We recommend including the URI, as it increases the uniqueness of object identifiers internally, and will prevent the deployment of a different project with the same name. So let's specify one when we initialize Sqitch:</p>

<pre>  &gt; sqitch init flipr --uri https://github.com/sqitchers/sqitch-clickhouse-intro/ --engine clickhouse
  Created sqitch.conf
  Created sqitch.plan
  Created deploy/
  Created revert/
  Created verify/
</pre>
<p>Let's have a look at <i>sqitch.conf</i>:</p>

<pre>  &gt; cat sqitch.conf
  [core]
        engine = clickhouse
        # plan_file = sqitch.plan
        # top_dir = .
  # [engine &quot;clickhouse&quot;]
        # target = db:clickhouse:
        # registry = sqitch
        # client = clickhouse-client
</pre>
<p>Good, it picked up on the fact that we're creating changes for the ClickHouse engine, thanks to the &quot;--engine clickhouse&quot; option, and saved it to the file. Furthermore, it wrote a commented-out &quot;[engine &quot;clickhouse&quot;]&quot; section with ClickHouse engine-specific settings commented out and ready to be edited as appropriate.</p>
<p>By default, Sqitch will read <i>sqitch.conf</i> in the current directory for settings. But it will also read <i>~/.sqitch/sqitch.conf</i> for user-specific settings. Since ClickHouse's &quot;clickhouse&quot; client is not in the path on my system, let's go ahead an tell it where to find the client on our computer (don't bother if you're using the Docker image &lt;https://hub.docker.com/r/sqitch/sqitch/&gt; because it uses the client inside the container, not on your host machine):</p>

<pre>  &gt; sqitch config --user engine.clickhouse.client /opt/bin/clickhouse
</pre>
<p>And let's also tell it who we are, since this data will be used in all of our projects:</p>

<pre>  &gt; sqitch config --user user.name 'Marge N. O’Vera'
  &gt; sqitch config --user user.email 'marge@example.com'
</pre>
<p>Have a look at <i>~/.sqitch/sqitch.conf</i> and you'll see this:</p>

<pre>  &gt; cat ~/.sqitch/sqitch.conf
  [engine &quot;clickhouse&quot;]
        client = /opt/bin/clickhouse
  [user]
        name = Marge N. O’Vera
        email = marge@example.com
</pre>
<p>Which means that Sqitch should be able to find &quot;clickhouse&quot; for any project, and that it will always properly identify us when planning and committing changes.</p>
<p>Back to the repository. Have a look at the plan file, <i>sqitch.plan</i>:</p>

<pre>  &gt; cat sqitch.plan
  %syntax-version=1.0.0
  %project=flipr
  %uri=https://github.com/sqitchers/sqitch-clickhouse-intro/
</pre>
<p>Note that it contains the name and URI of the app we're building. Sqitch uses this data to manage cross-project dependencies. The &quot;%syntax-version&quot; pragma is always set by Sqitch, so that it always knows how to parse the plan, even if the format changes in the future.</p>
<p>Let's commit these changes and start creating the database changes.</p>

<pre>  &gt; git add .
  &gt; git commit -am 'Initialize Sqitch configuration.'
  [main d32b8ae] Initialize Sqitch configuration.
   2 files changed, 12 insertions(+)
   create mode 100644 sqitch.conf
   create mode 100644 sqitch.plan
</pre> <h2>Our First Change</h2>
<p>Let's create a table. Our app will need users, of course, so we'll create a table for them. Run this command:</p>

<pre>  &gt; sqitch add users -n 'Creates table to track our users.'
  Created deploy/users.sql
  Created revert/users.sql
  Created verify/users.sql
  Added &quot;users&quot; to sqitch.plan
</pre>
<p>The &quot;add&quot; command adds a database change to the plan and writes deploy, revert, and verify scripts that represent the change. Now we edit these files. The &quot;deploy&quot; script's job is to create the table. By default, the <i>deploy/users.sql</i> file looks like this:</p>

<pre>  -- Deploy flipr:users to clickhouse
  -- XXX Add DDLs here.
</pre>
<p>What we want to do is to replace the &quot;XXX&quot; comment with the &quot;CREATE TABLE&quot; statement, like so:</p>

<pre>  -- Deploy flipr:users to clickhouse
  CREATE TABLE users (
      nickname   VARCHAR(50)  PRIMARY KEY,
      password   VARCHAR(512) NOT NULL,
      fullname   VARCHAR(512) NOT NULL,
      mastodon   VARCHAR(512) NOT NULL,
      created_at DATETIME64(6, 'UTC') NOT NULL DEFAULT now64(6, 'UTC')
  ) ENGINE = MergeTree;
</pre>
<p>The &quot;revert&quot; script's job is to precisely revert the change to the deploy script, so we edit this to <i>revert/users.sql</i> to look like this:</p>

<pre>  -- Revert flipr:users from clickhouse
  DROP TABLE users;
</pre>
<p>Now we can try deploying this change. First, we need to create a database to deploy to. Assuming that ClickHouse is running on localhost using the &quot;default&quot; user (as is provided by the ClickHouse Docker Image &lt;https://hub.docker.com/_/clickhouse&gt;):</p>

<pre>  &gt; clickhouse client --query 'CREATE DATABASE flipr_test'
</pre>
<p>Now we tell Sqitch where to send the change via a database URI &lt;https://github.com/libwww-perl/uri-db/&gt;, again assuming the &quot;default&quot; user &amp; database and an ODBC driver named &quot;ClickHouse&quot; (see &quot;Connection Configuration&quot; for details):</p>

<pre>  &gt; sqitch deploy 'db:clickhouse://default@localhost/flipr_test?Driver=ClickHouse'
  Adding registry tables to db:clickhouse://default@localhost/sqitch?Driver=ClickHouse
  Deploying changes to db:clickhouse://default@localhost/flipr_test?Driver=ClickHouse
    + users .. ok
</pre>
<p>First Sqitch created the registry database and tables used to track database changes. The registry database is separate from the database to which the &quot;users&quot; change was deployed; by default, its name is &quot;sqitch&quot;, and will be used to manage <i>all</i> projects on a single ClickHouse server. Ideally, only Sqitch data will be stored in this database, so it probably makes the most sense to create a superuser named &quot;sqitch&quot; or something similar and use it to deploy changes.</p>
<p>If you'd like it to use a different database as the registry database, use &quot;sqitch engine add clickhouse $name&quot; to configure it (or via the &quot;target&quot; command; more below). This will be useful if you don't want to use the same registry database to manage multiple databases on the same server.</p>
<p>Next, Sqitch deploys changes to the target database, which we specified on the command-line. We only have one change so far; the &quot;+&quot; reinforces the idea that the change is being <i>added</i> to the database.</p>
<p>With this change deployed, if you connect to the database, you'll be able to see the user:</p>

<pre>  &gt; clickhouse client -d flipr_test -q 'show tables'
  users
</pre> <h3>Trust, But Verify</h3>
<p>But that's too much work. Do you really want to do something like that after every deploy?</p>
<p>Here's where the &quot;verify&quot; script comes in. Its job is to test that the deploy did was it was supposed to. It should do so without regard to any data that might be in the database, and should throw an error if the deploy was not successful. The easiest way to do that with a table is to simply &quot;SELECT&quot; from it. Put this query into <i>verify/users.sql</i>:</p>

<pre>  SELECT nickname, password, fullname, mastodon
    FROM users
   WHERE false;
</pre>
<p>Now you can run the &quot;verify&quot; script with the &quot;verify&quot; command:</p>

<pre>  &gt; sqitch verify 'db:clickhouse://default@localhost/flipr_test?Driver=ClickHouse'
  Verifying db:clickhouse://default@localhost/flipr_test?Driver=ClickHouse
    * users .. ok
  Verify successful
</pre>
<p>Looks good! If you want to make sure that the verify script correctly dies if the table doesn't exist, temporarily change the table name in the script to something that doesn't exist, something like:</p>

<pre>  SELECT nickname, password, fullname, mastodon, created_at
    FROM users_nonesuch
   WHERE false;
</pre>
<p>Then &quot;verify&quot; again:</p>

<pre>  &gt; sqitch verify 'db:clickhouse://default@localhost/flipr_test?Driver=ClickHouse'
  Verifying db:clickhouse://default@localhost/flipr_test?Driver=ClickHouse
    * users .. Received exception from server (version 25.8.2):
  Code: 60. DB::Exception: Received from clickhouse:9000. DB::Exception: Unknown table expression identifier 'users_nonesuch' in scope SELECT nickname, password, fullname, mastodon FROM users_nonesuch WHERE false. (UNKNOWN_TABLE)
  (query: -- Verify flipr:users on clickhouse
  SELECT nickname, password, fullname, mastodon
    FROM users_nonesuch
   WHERE false;)
  # Verify script &quot;verify/users.sql&quot; failed.
  not ok
  Verify Summary Report
  ---------------------
  Changes: 1
  Errors:  1
  Verify failed
</pre>
<p>ClickHouse is kind enough to tell us what the problem is. Don't forget to change the table name back before continuing!</p> <h3>Status, Revert, Log, Repeat</h3>
<p>For purely informational purposes, we can always see how a deployment was recorded via the &quot;status&quot; command, which reads the registry tables from the database:</p>

<pre>  &gt; sqitch status 'db:clickhouse://default@localhost/flipr_test?Driver=ClickHouse'
  # On database db:clickhouse://default@localhost/flipr_test?Driver=ClickHouse
  # Project:  flipr
  # Change:   02916d6d5dca9faef8f2bb5822c53de8b7ae16bc
  # Name:     users
  # Deployed: 2025-09-19 14:32:08 -0400
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Let's make sure that we can revert the change:</p>

<pre>  &gt; sqitch revert 'db:clickhouse://default@localhost/flipr_test?Driver=ClickHouse'
  Revert all changes from db:clickhouse://default@localhost/flipr_test?Driver=ClickHouse? [Yes]
    - users .. ok
</pre>
<p>The &quot;revert&quot; command first prompts to make sure that we really do want to revert. This is to prevent unnecessary accidents. You can pass the &quot;-y&quot; option to disable the prompt. Also, notice the &quot;-&quot; before the change name in the output, which reinforces that the change is being <i>removed</i> from the database. And now the schema should be gone:</p>

<pre>  &gt; clickhouse client -d flipr_test -q 'show tables'
</pre>
<p>And the status message should reflect as much:</p>

<pre>  &gt; sqitch status 'db:clickhouse://default@localhost/flipr_test?Driver=ClickHouse'
  # On database db:clickhouse://default@localhost/flipr_test?Driver=ClickHouse
  No changes deployed
</pre>
<p>Of course, since nothing is deployed, the &quot;verify&quot; command has nothing to verify:</p>

<pre>  &gt; sqitch verify 'db:clickhouse://default@localhost/flipr_test?Driver=ClickHouse'
  Verifying db:clickhouse://default@localhost/flipr_test?Driver=ClickHouse
  No changes deployed
</pre>
<p>However, we still have a record that the change happened, visible via the &quot;log&quot; command:</p>

<pre>  &gt; sqitch log 'db:clickhouse://default@localhost/flipr_test?Driver=ClickHouse'
  Revert 02916d6d5dca9faef8f2bb5822c53de8b7ae16bc
  Name:      users
  Committer: Marge N. O’Vera &lt;marge@example.com&gt;
  Date:      2025-09-19 14:33:23 -0400
  
      Creates table to track our users.
  
  Deploy 02916d6d5dca9faef8f2bb5822c53de8b7ae16bc
  Name:      users
  Committer: Marge N. O’Vera &lt;marge@example.com&gt;
  Date:      2025-09-19 14:32:08 -0400
  
      Creates table to track our users.
</pre>
<p>Note that the actions we took are shown in reverse chronological order, with the revert first and then the deploy.</p>
<p>Cool. Now let's commit it.</p>

<pre>  &gt; git add .
  &gt; git commit -m 'Add users table.'
  [main 414672a] Add users table.
   4 files changed, 18 insertions(+)
   create mode 100644 deploy/users.sql
   create mode 100644 revert/users.sql
   create mode 100644 verify/users.sql
</pre>
<p>And then deploy again. This time, let's use the &quot;--verify&quot; option, so that the &quot;verify&quot; script is applied when the change is deployed:</p>

<pre>  &gt; sqitch deploy --verify 'db:clickhouse://default@localhost/flipr_test?Driver=ClickHouse'
  Deploying changes to db:clickhouse://default@localhost/flipr_test?Driver=ClickHouse
    + users .. ok
</pre>
<p>And now the schema should be back:</p>

<pre>  &gt; clickhouse client -d flipr_test -q 'show tables'
  users
</pre>
<p>When we look at the status, the deployment will be there:</p>

<pre>  &gt; sqitch status 'db:clickhouse://default@localhost/flipr_test?Driver=ClickHouse'
  # On database db:clickhouse://default@localhost/flipr_test?Driver=ClickHouse
  # Project:  flipr
  # Change:   02916d6d5dca9faef8f2bb5822c53de8b7ae16bc
  # Name:     users
  # Deployed: 2025-09-19 14:34:21 -0400
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre> <h2>On Target</h2>
<p>I'm getting a little tired of always having to type &quot;db:clickhouse://default@localhost/flipr_test?Driver=ClickHouse&quot;, aren't you? This database connection URI &lt;https://github.com/libwww-perl/uri-db/&gt; tells Sqitch how to connect to the deployment target, but we don't have to keep using the URI. We can name the target:</p>

<pre>  &gt; sqitch target add flipr_test 'db:clickhouse://default@localhost/flipr_test?Driver=ClickHouse'
</pre>
<p>The &quot;target&quot; command, inspired by &quot;git-remote&quot; &lt;https://git-scm.com/docs/git-remote&gt;, allows management of one or more named deployment targets. We've just added a target named &quot;flipr_test&quot;, which means we can use the string &quot;flipr_test&quot; for the target, rather than the URI. But since we're doing so much testing, we can also tell Sqitch to deploy to the &quot;flipr_test&quot; target by default:</p>

<pre>  &gt; sqitch engine add clickhouse flipr_test
</pre>
<p>Now we can omit the target argument altogether, unless we need to deploy to another database. Which we will, eventually, but at least our examples will be simpler from here on in, e.g.:</p>

<pre>  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   02916d6d5dca9faef8f2bb5822c53de8b7ae16bc
  # Name:     users
  # Deployed: 2025-09-19 14:34:21 -0400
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
  [main ad3a3b0] Set default deployment target and always verify.
   1 file changed, 8 insertions(+)
</pre> <h2>Deploy with Dependency</h2>
<p>Let's add another change. Our app will need to store status messages from users. Let's call them -- and the table to store them -- &quot;flips&quot;. First, add the new change:</p>

<pre>  &gt; sqitch add flips --requires users -n 'Adds table for storing flips.'
  Created deploy/flips.sql
  Created revert/flips.sql
  Created verify/flips.sql
  Added &quot;flips [users]&quot; to sqitch.plan
</pre>
<p>Note that we're requiring the &quot;users&quot; change as a dependency of the new &quot;flips&quot; change. Although that change has already been added to the plan and therefore should always be applied before the &quot;flips&quot; change, it's a good idea to be explicit about dependencies.</p>
<p>Now edit the scripts. When you're done, <i>deploy/flips.sql</i> should look like this:</p>

<pre>  -- Deploy flipr:flips to clickhouse
  -- requires: users
  CREATE TABLE flips (
      id         INTEGER       NOT NULL PRIMARY KEY,
      nickname   VARCHAR(50)   NOT NULL,
      body       VARCHAR(512)  DEFAULT '' NOT NULL,
      created_at DATETIME64(6, 'UTC') NOT NULL DEFAULT now64(6, 'UTC'),
      CONSTRAINT body_length_check CHECK ( char_length(body) &lt;= 180 ),
  ) ENGINE = MergeTree;
</pre>
<p>A couple things to notice here. On the second line, the dependence on the &quot;users&quot; change has been listed. This doesn't do anything, but the default &quot;deploy&quot; template lists it here for your reference while editing the file. Useful, right?</p>
<p>The &quot;users.nickname&quot; column implicitly references the &quot;users&quot; table. This is why we need to require the &quot;users&quot; change, even though ClickHouse itself does not enforce such relationships.</p>
<p>Now for the verify script. Again, all we need to do is &quot;SELECT&quot; from the table. I recommend selecting each column by name, too, to be sure that no column is missing. Here's the <i>verify/flips.sql</i>:</p>

<pre>  -- Verify flipr:flips on clickhouse
  SELECT id, nickname, body, created_at
    FROM flips
   WHERE false;
</pre>
<p>Now for the revert script: all we have to do is drop the table. Add this to <i>revert/flips.sql</i>:</p>

<pre>  -- Revert flipr:flips from firebird
  DROP TABLE flips;
</pre>
<p>Couldn't be much simpler, right? Let's deploy this bad boy:</p>

<pre>  &gt; sqitch deploy
  Deploying changes to flipr_test
    + flips .. ok
</pre>
<p>We know, since verification is enabled, that the table must have been created. But for the purposes of visibility, let's have a quick look:</p>

<pre>  &gt; clickhouse client -d flipr_test -q 'show tables'
  flips
  users
</pre>
<p>We can also verify all currently deployed changes with the &quot;verify&quot; command:</p>

<pre>  &gt; sqitch verify
  Verifying flipr_test
    * users .. ok
    * flips .. ok
  Verify successful
</pre>
<p>Now have a look at the status:</p>

<pre>  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   0756d81da8a858a991dca5ffd167fea2de8e98df
  # Name:     flips
  # Deployed: 2025-09-19 14:36:09 -0400
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Success! Let's make sure we can revert the change, as well:</p>

<pre>  &gt; sqitch revert --to @HEAD^ -y
  Reverting changes to users from flipr_test
    - flips .. ok
</pre>
<p>Note that we've used the &quot;--to&quot; option to specify the change to revert to. And what do we revert to? The symbolic tag @HEAD, when passed to &quot;revert&quot;, always refers to the last change deployed to the database. (For other commands, it refers to the last change in the plan.) Appending the caret (&quot;^&quot;) tells Sqitch to select the change <i>prior</i> to the last deployed change. So we revert to &quot;users&quot;, the penultimate change. The other potentially useful symbolic tag is @ROOT, which refers to the first change deployed to the database (or in the plan, depending on the command).</p>
<p>Back to the database. The &quot;flips&quot; table should be gone but the &quot;users&quot; table should still be around:</p>

<pre>  &gt; clickhouse client -d flipr_test -q 'show tables'
  users
</pre>
<p>The &quot;status&quot; command politely informs us that we have undeployed changes:</p>

<pre>  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   02916d6d5dca9faef8f2bb5822c53de8b7ae16bc
  # Name:     users
  # Deployed: 2025-09-19 14:34:21 -0400
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Undeployed change:
    * flips
</pre>
<p>As does the &quot;verify&quot; command:</p>

<pre>  &gt; sqitch verify
  Verifying flipr_test
    * users .. ok
  Undeployed change:
    * flips
  Verify successful
</pre>
<p>Note that the verify is successful, because all currently-deployed changes are verified. The list of undeployed changes (just &quot;flips&quot; here) reminds us about the current state.</p>
<p>Okay, let's commit and deploy again:</p>

<pre>  &gt; git add .
  &gt; git commit -am 'Add flips table.'
  [main 347f867] Add flips table.
   4 files changed, 19 insertions(+)
   create mode 100644 deploy/flips.sql
   create mode 100644 revert/flips.sql
   create mode 100644 verify/flips.sql
  &gt; sqitch deploy
  Deploying changes to flipr_test
    + flips .. ok
</pre>
<p>Looks good. Check the status:</p>

<pre>  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   0756d81da8a858a991dca5ffd167fea2de8e98df
  # Name:     flips
  # Deployed: 2025-09-19 14:38:00 -0400
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre> <h2>View to a Thrill</h2>
<p>One more thing to add before we are ready to ship a first beta release. Let's create a view that lists user names with their flips.</p>

<pre>  &gt; sqitch add userflips --requires users --requires flips \
    -n 'Creates the userflips view.'
  Created deploy/userflips.sql
  Created revert/userflips.sql
  Created verify/userflips.sql
  Added &quot;userflips [users flips]&quot; to sqitch.plan
</pre>
<p>Now add this SQL to <i>deploy/userflips.sql</i>:</p>

<pre>  CREATE OR REPLACE VIEW userflips AS
  SELECT f.id, u.nickname, u.fullname, f.body, f.created_at AS created_at
    FROM users u
    JOIN flips f ON u.nickname = f.nickname;
</pre>
<p>Add this SQL to <i>verify/userflips.sql</i></p>

<pre>  SELECT id, nickname, fullname, body, created_at
    FROM userflips
   WHERE false;
</pre>
<p>And add the &quot;DROP VIEW&quot; statement to <i>revert/userflips.sql</i>:</p>

<pre>  DROP VIEW userflips;
</pre>
<p>Now Try it out!</p>

<pre>  &gt; sqitch deploy
  Deploying changes to flipr_test
    + userflips .. ok
  &gt; sqitch revert -y
  Reverting all changes from flipr_test
    - userflips .. ok
    - flips ...... ok
    - users ...... ok
  &gt; sqitch deploy
  Deploying changes to flipr_test
    + users ...... ok
    + flips ...... ok
    + userflips .. ok
</pre>
<p>Looks good! Commit it.</p>

<pre>  &gt; git add .
  &gt; git commit -m 'Add the userflips view.'
  [main f21de26] Add the userflips view.
   4 files changed, 17 insertions(+)
   create mode 100644 deploy/userflips.sql
   create mode 100644 revert/userflips.sql
   create mode 100644 verify/userflips.sql
</pre> <h2>Ship It!</h2>
<p>Now we're ready for the first development release of our app. Let's call it &quot;1.0.0-dev1&quot; Since we want to have it go out with deployments tied to the release, let's tag it:</p>

<pre>  &gt; sqitch tag v1.0.0-dev1 -n 'Tag v1.0.0-dev1.'
  Tagged &quot;userflips&quot; with @v1.0.0-dev1
  &gt; git commit -am 'Tag the database with v1.0.0-dev1.'
  [main a821008] Tag the database with v1.0.0-dev1.
   1 files changed, 1 insertions(+), 0 deletions(-)
  &gt; git tag v1.0.0-dev1 -am 'Tag v1.0.0-dev1'
</pre>
<p>Now let's bundle everything up for release:</p>

<pre>  &gt; sqitch bundle
  Bundling into bundle
  Writing config
  Writing plan
  Writing scripts
    + users
    + flips
    + userflips @v1.0.0-dev1
</pre>
<p>Now we can package the <i>bundle</i> directory and distribute it. When it gets installed somewhere, users can use Sqitch to deploy to the database. We ought to try deploying it, but first we'll need to revert our existing databases, as a single Sqitch project cannot be deployed to two databases on the same server unless it uses a different registry database. Fortunately, it's easy to build the database again, so let's just revert it.</p>

<pre>  &gt; sqitch revert -y
  Reverting all changes from flipr_test
    - userflips @v1.0.0-dev1 .. ok
    - flips ................... ok
    - users ................... ok
</pre>
<p>Now we can try deploying the bundle:</p>

<pre>  &gt; cd bundle
  &gt; clickhouse client --query 'CREATE DATABASE flipr_dev'
  &gt; sqitch deploy 'db:clickhouse://default@localhost/flipr_dev?Driver=ClickHouse'
  Deploying changes to db:clickhouse://default@localhost/flipr_dev?Driver=ClickHouse
    + users ................... ok
    + flips ................... ok
    + userflips @v1.0.0-dev1 .. ok
</pre>
<p>Great, all four changes were deployed and &quot;userflips&quot; was tagged with &quot;@v1.0.0-dev1&quot;. Let's have a look at the status:</p>

<pre>  &gt; sqitch status 'db:clickhouse://default@localhost/flipr_dev?Driver=ClickHouse'
  # On database db:clickhouse://default@localhost/flipr_dev?Driver=ClickHouse
  # Project:  flipr
  # Change:   afdfa60d0fd2b7910601648667a23546fe0f7f43
  # Name:     userflips
  # Tag:      @v1.0.0-dev1
  # Deployed: 2025-09-19 14:40:20 -0400
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Looks good, eh? Go ahead and revert it:</p>

<pre>  &gt; sqitch revert -y 'db:clickhouse://default@localhost/flipr_dev?Driver=ClickHouse'
  Revert all changes from db:clickhouse://default@localhost/flipr_dev?Driver=ClickHouse? [Yes]
    - userflips @v1.0.0-dev1 .. ok
    - flips ................... ok
    - users ................... ok
</pre>
<p>Now package it up and ship it!</p>

<pre>  &gt; cd ..
  &gt; mv bundle flipr-v1.0.0-dev1
  &gt; tar -czf flipr-v1.0.0-dev1.tgz flipr-v1.0.0-dev1
</pre> <h2>Making a Hash of Things</h2>
<p>Now that we've got the basics of the app done, let's add a feature. Gotta track the hashtags associated with flips, right? Let's add a table for them. Since other folks are working on other tasks in the repository, we'll work on a branch, so we can all stay out of each other's way. So let's branch:</p>

<pre>  &gt; git checkout -b hashtags
  Switched to a new branch 'hashtags'
</pre>
<p>Now we can add a new change to create a table for hashtags.</p>

<pre>  &gt; sqitch add hashtags --requires flips -n 'Adds table for storing hashtags.'
  Created deploy/hashtags.sql
  Created revert/hashtags.sql
  Created verify/hashtags.sql
  Added &quot;hashtags [flips]&quot; to sqitch.plan
</pre>
<p>You know the drill by now. Add this to <i>deploy/hashtags.sql</i></p>

<pre>  CREATE TABLE hashtags (
      flip_id   INTEGER      NOT NULL,
      hashtag   VARCHAR(512) NOT NULL,
      CONSTRAINT hashtag CHECK(char_length(hashtag) &gt; 0)
  )  ENGINE = MergeTree
     PRIMARY KEY (flip_id, hashtag);
</pre>
<p>Again, select from the table in <i>verify/hashtags.sql</i>:</p>

<pre>  SELECT flip_id, hashtag FROM hashtags WHERE false;
</pre>
<p>And drop it in <i>revert/hashtags.sql</i></p>

<pre>  DROP TABLE hashtags;
</pre>
<p>And give it a whirl:</p>

<pre>  &gt; sqitch deploy
  Deploying changes to flipr_test
    + users ................... ok
    + flips ................... ok
    + userflips @v1.0.0-dev1 .. ok
    + hashtags ................ ok
</pre>
<p>Look good?</p>

<pre>  &gt; sqitch status --show-tags
  # On database flipr_test
  # Project:  flipr
  # Change:   dca0003c3d411c71a672172acab78e4a42dfaa8d
  # Name:     hashtags
  # Deployed: 2025-09-19 14:48:13 -0400
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  # Tag:
  #   @v1.0.0-dev1 - 2025-09-19 14:48:13 -0400 - Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Note the use of &quot;--show-tags&quot; to show all the deployed tags. Now make it so:</p>

<pre>  &gt; rm -rf flipr-v1.0.0-dev1*
  &gt; git add .
  &gt; git commit -am 'Add hashtags table.'
  [hashtags 1359929] Add hashtags table.
   4 files changed, 17 insertions(+)
   create mode 100644 deploy/hashtags.sql
   create mode 100644 revert/hashtags.sql
   create mode 100644 verify/hashtags.sql
</pre>
<p>Good, we've finished this feature. Time to merge back into &quot;main&quot;.</p> <h3>Emergency</h3>
<p>Let's do it:</p>

<pre>  &gt; git checkout main
  Switched to branch 'main'
  &gt; git pull
  Updating a821008..b800878
  Fast-forward
   deploy/lists.sql | 10 ++++++++++
   revert/lists.sql |  3 +++
   sqitch.plan      |  2 ++
   verify/lists.sql |  5 +++++
   4 files changed, 20 insertions(+)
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

<pre>  &gt; git merge --abort
</pre>
<p>That throws out our botched merge. Now let's go back to our branch and rebase it on &quot;main&quot;:</p>

<pre>  &gt; git checkout hashtags
  Switched to branch 'hashtags'
  &gt; git rebase main
  Auto-merging sqitch.plan
  CONFLICT (content): Merge conflict in sqitch.plan
  error: could not apply 1359929... Add hashtags table.
  hint: Resolve all conflicts manually, mark them as resolved with
  hint: &quot;git add/rm &lt;conflicted_files&gt;&quot;, then run &quot;git rebase --continue&quot;.
  hint: You can instead skip this commit: run &quot;git rebase --skip&quot;.
  hint: To abort and get back to the state before &quot;git rebase&quot;, run &quot;git rebase --abort&quot;.
  hint: Disable this message with &quot;git config set advice.mergeConflict false&quot;
  Could not apply 1359929... # Add hashtags table.
</pre>
<p>Oy, that's kind of a pain. It seems like no matter what we do, we'll need to resolve conflicts in that file. Except in Git. Fortunately for us, we can tell Git to resolve conflicts in <i>sqitch.plan</i> differently. Because we only ever append lines to the file, we can have it use the &quot;union&quot; merge driver, which, according to its docs &lt;https://git-scm.com/docs/gitattributes#_built-in_merge_drivers&gt;:</p>

<p>Run 3-way file level merge for text files, but take lines from both versions, instead of leaving conflict markers. This tends to leave the added lines in the resulting file in random order and the user should verify the result. Do not use this if you do not understand the implications.</p>
<p>This has the effect of appending lines from all the merging files, which is exactly what we need. So let's give it a try. First, back out the botched rebase:</p>

<pre>  &gt; git rebase --abort
</pre>
<p>Now add the union merge driver to <i>.gitattributes</i> for <i>sqitch.plan</i> and rebase again:</p>

<pre>  &gt; echo sqitch.plan merge=union &gt; .gitattributes
  &gt; git rebase main
  Successfully rebased and updated refs/heads/hashtags.
</pre>
<p>Ah, that looks a bit better. Let's have a look at the plan:</p>

<pre>  &gt; cat sqitch.plan
  %syntax-version=1.0.0
  %project=flipr
  %uri=https://github.com/sqitchers/sqitch-clickhouse-intro/
  
  users 2025-09-19T18:29:21Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates table to track our users.
  flips [users] 2025-09-19T18:35:31Z Marge N. O’Vera &lt;marge@example.com&gt; # Adds table for storing flips.
  userflips [users flips] 2025-09-19T18:38:26Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates the userflips view.
  @v1.0.0-dev1 2025-09-19T18:39:48Z Marge N. O’Vera &lt;marge@example.com&gt; # Tag v1.0.0-dev1.
  
  lists [flips] 2025-09-19T18:41:17Z An Oth R. Developer &lt;another@example.com&gt; # Adds table for storing lists.
  hashtags [flips] 2025-09-19T18:47:02Z Marge N. O’Vera &lt;marge@example.com&gt; # Adds table for storing hashtags.
</pre>
<p>Note that it has appended the changes from the merged &quot;lists&quot; branch, and then merged the changes from our &quot;hashtags&quot; branch. Test it to make sure it works as expected:</p>

<pre>  &gt; sqitch rebase -y
  Reverting all changes from flipr_test
    - hashtags ................ ok
    - userflips @v1.0.0-dev1 .. ok
    - flips ................... ok
    - users ................... ok
  Deploying changes to flipr_test
    + users ................... ok
    + flips ................... ok
    + userflips @v1.0.0-dev1 .. ok
    + lists ................... ok
    + hashtags ................ ok
</pre>
<p>Note the use of &quot;rebase&quot;, which combines a &quot;revert&quot; and a &quot;deploy&quot; into a single command. Handy, right? It correctly reverted our changes, and then deployed them all again in the proper order. So let's commit <i>.gitattributes</i>; seems worthwhile to keep that change:</p>

<pre>  &gt; git add .
  &gt; git commit -m 'Add `.gitattributes` with union merge for `sqitch.plan`.'
  [hashtags 862ea7a] Add `.gitattributes` with union merge for `sqitch.plan`.
   1 file changed, 1 insertion(+)
   create mode 100644 .gitattributes
</pre> <h3>Merges Mastered</h3>
<p>And now, finally, we can merge into &quot;main&quot;:</p>

<pre>  &gt; git checkout main
  Switched to branch 'main'
  &gt; git merge --no-ff hashtags -m &quot;Merge branch 'hashtags'&quot;
  Merge made by the 'ort' strategy.
   .gitattributes      | 1 +
   deploy/hashtags.sql | 9 +++++++++
   revert/hashtags.sql | 3 +++
   sqitch.plan         | 1 +
   verify/hashtags.sql | 3 +++
   5 files changed, 17 insertions(+)
   create mode 100644 .gitattributes
   create mode 100644 deploy/hashtags.sql
   create mode 100644 revert/hashtags.sql
   create mode 100644 verify/hashtags.sql
</pre>
<p>And double-check our work:</p>

<pre>  &gt; cat sqitch.plan
  %syntax-version=1.0.0
  %project=flipr
  %uri=https://github.com/sqitchers/sqitch-clickhouse-intro/
  
  users 2025-09-19T18:29:21Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates table to track our users.
  flips [users] 2025-09-19T18:35:31Z Marge N. O’Vera &lt;marge@example.com&gt; # Adds table for storing flips.
  userflips [users flips] 2025-09-19T18:38:26Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates the userflips view.
  @v1.0.0-dev1 2025-09-19T18:39:48Z Marge N. O’Vera &lt;marge@example.com&gt; # Tag v1.0.0-dev1.
  
  lists [flips] 2025-09-19T18:41:17Z An Oth R. Developer &lt;another@example.com&gt; # Adds table for storing lists.
  hashtags [flips] 2025-09-19T18:47:02Z Marge N. O’Vera &lt;marge@example.com&gt; # Adds table for storing hashtags.
</pre>
<p>Much much better, a nice clean main now. And because it is now identical to the &quot;hashtags&quot; branch, we can just carry on. Go ahead and tag it, bundle, and release:</p>

<pre>  &gt; sqitch tag v1.0.0-dev2 -n 'Tag v1.0.0-dev2.'
  Tagged &quot;hashtags&quot; with @v1.0.0-dev2
  &gt; git commit -am 'Tag the database with v1.0.0-dev2.'
  [main 5b56772] Tag the database with v1.0.0-dev2.
   1 file changed, 1 insertion(+)
  &gt; git tag v1.0.0-dev2 -am 'Tag v1.0.0-dev2'
  &gt; sqitch bundle --dest-dir flipr-1.0.0-dev2
  Bundling into flipr-1.0.0-dev2
  Writing config
  Writing plan
  Writing scripts
    + users
    + flips
    + userflips @v1.0.0-dev1
    + lists
    + hashtags @v1.0.0-dev2
</pre>
<p>Note the use of the &quot;--dest-dir&quot; option to &quot;sqitch bundle&quot;. Just a nicer way to create the top-level directory name so we don't have to rename it from <i>bundle</i>.</p> <h2>In Place Changes</h2>
<p>Well, some folks have been testing the &quot;1.0.0-dev2&quot; release and have demanded that Mastodon user links be added to Flipr pages. Why anyone would want to include social network links in an anti-social networking app is beyond us programmers, but we're just the plumbers, right? Gotta go with what Marketing demands. The upshot is that we need to update the &quot;userflips&quot; view, which is used for the feature in question, to include the Mastodon user names.</p>
<p>Normally, modifying views in database changes is a PITA &lt;https://www.urbandictionary.com/define.php?term=pita&gt;. You have to make changes like these:</p>
<dl> 
<dt>1.</dt> 
<dd>Copy <i>deploy/userflips.sql</i> to <i>deploy/userflips_mastodon.sql</i>.</dd> 
<dt>2.</dt> 
<dd>Edit <i>deploy/userflips_mastodon.sql</i> to re-create the view with the new &quot;mastodon&quot; column added to the view.</dd> 
<dt>3.</dt> 
<dd>Copy <i>deploy/userflips.sql</i> to <i>revert/userflips_mastodon.sql</i>. Yes, copy the original change script to the new revert change.</dd> 
<dt>4.</dt> 
<dd>Copy <i>verify/userflips.sql</i> to <i>verify/userflips_mastodon.sql</i>.</dd> 
<dt>5.</dt> 
<dd>Modify <i>verify/userflips_mastodon.sql</i> to include a check for the &quot;mastodon&quot; column.</dd> 
<dt>6.</dt> 
<dd>Test the changes to make sure you can deploy and revert the &quot;userflips_mastodon&quot; change.</dd>
</dl>
<p>But you can have Sqitch do most of the work for you. The only requirement is that a tag appear between the two instances of a change we want to modify. In general, you're going to make a change like this after a release, which you've tagged anyway, right? Well we have, with &quot;@v1.0.0-dev2&quot; added in the previous section. With that, we can let Sqitch do most of the hard work for us, thanks to the &quot;rework&quot; command, which is similar to &quot;add&quot;:</p>

<pre>  &gt; git checkout -b mastodon
  &gt; sqitch rework userflips -n 'Adds userflips.mastodon.'
  Added &quot;userflips [userflips@v1.0.0-dev2]&quot; to sqitch.plan.
  Modify these files as appropriate:
    * deploy/userflips.sql
    * revert/userflips.sql
    * verify/userflips.sql
</pre>
<p>Oh, so we can edit those files in place. Nice! How does Sqitch do it? Well, in point of fact, it has copied the files to stand in for the previous instance of the &quot;userflips&quot; change, which we can see via &quot;git status&quot;:</p>

<pre>  &gt; git status
  On branch mastodon
  Changes not staged for commit:
    (use &quot;git add &lt;file&gt;...&quot; to update what will be committed)
    (use &quot;git restore &lt;file&gt;...&quot; to discard changes in working directory)
        modified:   revert/userflips.sql
        modified:   sqitch.plan
  
  Untracked files:
    (use &quot;git add &lt;file&gt;...&quot; to include in what will be committed)
        deploy/userflips@v1.0.0-dev2.sql
        flipr-1.0.0-dev2/
        revert/userflips@v1.0.0-dev2.sql
        verify/userflips@v1.0.0-dev2.sql
  
  no changes added to commit (use &quot;git add&quot; and/or &quot;git commit -a&quot;)
</pre>
<p>The &quot;untracked files&quot; part of the output is the first thing to notice. They are all named &quot;userflips@v1.0.0-dev2.sql&quot;. What that means is: &quot;the &quot;userflips&quot; change as it was implemented as of the &quot;@v1.0.0-dev2&quot; tag.&quot; These are copies of the original scripts, and thereafter Sqitch will find them when it needs to run scripts for the first instance of the &quot;userflips&quot; change. As such, it's important not to change them again. But hey, if you're reworking the change, you shouldn't need to.</p>
<p>The other thing to notice is that <i>revert/userflips.sql</i> has changed. Sqitch replaced it with the original deploy script. As of now, <i>deploy/userflips.sql</i> and <i>revert/userflips.sql</i> are identical. This is on the assumption that the deploy script will be changed (we're reworking it, remember?), and that the revert script should actually change things back to how they were before.</p>
<p>Fortunately, our view deploy scripts are already almost idempotent &lt;https://en.wikipedia.org/wiki/Idempotence&gt; -- that is, able to be applied multiple times without changing the result beyond the initial application. If it's not, you will likely need to modify it so that it properly restores things to how they were after the original deploy script was deployed. Or, more simply, it should revert changes back to how they were as-of the deployment of <i>deploy/userflips@v1.0.0-dev2.sql</i>.</p>
<p>Fortunately, our view deploy scripts are already idempotent, thanks to the use of the &quot;OR REPLACE&quot; expression. No matter how many times a deployment script is run, the end result will be the same instance of the view, with no duplicates or errors.</p>
<p>As a result, there is no need to explicitly add changes. So go ahead. Modify <i>deploy/userflips.sql</i> to add the &quot;mastodon&quot; column.</p>

<pre>  --- a/deploy/userflips.sql
  +++ b/deploy/userflips.sql
  @@ -3,6 +3,6 @@
   -- requires: flips
   CREATE OR REPLACE VIEW userflips AS
  -SELECT f.id, u.nickname, u.fullname, f.body, f.created_at AS created_at
  +SELECT f.id, u.nickname, u.fullname, u.mastodon, f.body, f.created_at created_at
     FROM users u
     JOIN flips f ON u.nickname = f.nickname;
</pre>
<p>Next, modify <i>verify/userflips.sql</i> to check for the &quot;mastodon&quot; column. Here's the diff:</p>

<pre>  --- a/verify/userflips.sql
  +++ b/verify/userflips.sql
  @@ -1,5 +1,5 @@
   -- Verify flipr:userflips on clickhouse
  -SELECT id, nickname, fullname, body, created_at
  +SELECT id, nickname, mastodon, fullname, body, created_at
     FROM userflips
    WHERE false;
</pre>
<p>Now try a deployment:</p>

<pre>  &gt; sqitch deploy
  Deploying changes to flipr_test
    + userflips .. ok
</pre>
<p>So, are the changes deployed?</p>

<pre>  &gt; clickhouse client -d flipr_test -q 'describe userflips'
  id    Int32
  nickname      String
  fullname      String
  mastodon      String
  body  String
  created_at    DateTime64(6, \'UTC\')
</pre>
<p>Awesome, the view now includes the &quot;mastodon&quot; column. But can we revert?</p>

<pre>  &gt; sqitch revert --to @HEAD^ -y
  Reverting changes to hashtags @v1.0.0-dev2 from flipr_test
    - userflips .. ok
</pre>
<p>Did that work, is the &quot;mastodon&quot; column gone?</p>

<pre>  &gt; clickhouse client -d flipr_test -q 'describe userflips'
  id    Int32
  nickname      String
  fullname      String
  body  String
  created_at    DateTime64(6, \'UTC\')
</pre>
<p>Yes, it works! Sqitch properly finds the original instances of these changes in the new script files that include tags.</p>
<p>Excellent. Let's go ahead and commit these changes and merge them into main:</p>

<pre>  &gt; rm -rf flipr-1.0.0-dev2
  &gt; git add .
  &gt; git commit -m 'Add the mastodon column to the userflips view.'
  [mastodon 571662b] Add the mastodon column to the userflips view.
   7 files changed, 26 insertions(+), 4 deletions(-)
   create mode 100644 deploy/userflips@v1.0.0-dev2.sql
   create mode 100644 revert/userflips@v1.0.0-dev2.sql
   create mode 100644 verify/userflips@v1.0.0-dev2.sql
  &gt; git checkout main
  &gt; git merge --no-ff mastodon -m &quot;Merge branch 'mastodon'&quot;
  Merge made by the 'ort' strategy.
   deploy/userflips.sql             | 2 +-
   deploy/userflips@v1.0.0-dev2.sql | 8 ++++++++
   revert/userflips.sql             | 9 +++++++--
   revert/userflips@v1.0.0-dev2.sql | 3 +++
   sqitch.plan                      | 1 +
   verify/userflips.sql             | 2 +-
   verify/userflips@v1.0.0-dev2.sql | 5 +++++
   7 files changed, 26 insertions(+), 4 deletions(-)
   create mode 100644 deploy/userflips@v1.0.0-dev2.sql
   create mode 100644 revert/userflips@v1.0.0-dev2.sql
   create mode 100644 verify/userflips@v1.0.0-dev2.sql
</pre> <h2>More to Come</h2>
<p>Sqitch is a work in progress. Better integration with version control systems is planned to make managing idempotent reworkings even easier. Stay tuned.</p> <h2>Author</h2>
<dl> 
<dt>•</dt> 
<dd>David E. Wheeler &lt;david@justatheory.com&gt;</dd>
</dl> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
