---
title: "sqitchtutorial-mysql(3)"
name: "sqitchtutorial-mysql"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitchtutorial-mysql/"
description: "sqitchtutorial-mysql – A tutorial introduction to Sqitch change management on MySQL"
---

<p>sqitchtutorial-mysql - A tutorial introduction to Sqitch change management on MySQL</p> <h2>Synopsis</h2>
<pre><code>  sqitch *</code></pre><h2>Description</h2>
<p>This tutorial explains how to create a sqitch-enabled MySQL 5.7 project, use a VCS for deployment planning, and work with other developers to make sure changes remain in sync and in the proper order.</p>
<p>We'll start by creating new project from scratch, a fictional antisocial networking site called Flipr. All examples use Git &lt;https://git-scm.com/&gt; as the VCS and MySQL &lt;https://dev.mysql.com/&gt; as the storage engine.</p>
<p>If you'd like to manage a database with a different database engine, see one of the following other tutorials:</p>
<dl> 
<dt>PostgreSQL, Yugabyte, and CockroachDB Tutorial</dt> 
 
<dt>SQLite Tutorial</dt> 
 
<dt>Oracle Tutorial</dt> 
 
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
  [main (root-commit) fdf2a40] Initialize project, add README.
   1 file changed, 38 insertions(+)
   create mode 100644 README.md
</pre>
<p>If you're a Git user and want to follow along the history, the repository used in these examples is on GitHub &lt;https://github.com/sqitchers/sqitch-mysql-intro&gt;.</p>
<p>Now that we have a repository, let's get started with Sqitch. Every Sqitch project must have a name associated with it, and, optionally, a unique URI. We recommend including the URI, as it increases the uniqueness of object identifiers internally, and will prevent the deployment of a different project with the same name. So let's specify one when we initialize Sqitch:</p>

<pre>  &gt; sqitch init flipr --uri https://github.com/sqitchers/sqitch-mysql-intro/ --engine mysql
  Created sqitch.conf
  Created sqitch.plan
  Created deploy/
  Created revert/
  Created verify/
</pre>
<p>Let's have a look at <i>sqitch.conf</i>:</p>

<pre>  &gt; cat sqitch.conf
  [core]
        engine = mysql
        # plan_file = sqitch.plan
        # top_dir = .
  # [engine &quot;mysql&quot;]
        # target = db:mysql:
        # registry = sqitch
        # client = mysql
</pre>
<p>Good, it picked up on the fact that we're creating changes for the MySQL engine, thanks to the &quot;--engine mysql&quot; option, and saved it to the file. Furthermore, it wrote a commented-out &quot;[engine &quot;mysql&quot;]&quot; section with all the available MySQL engine-specific settings commented out and ready to be edited as appropriate.</p>
<p>By default, Sqitch will read <i>sqitch.conf</i> in the current directory for settings. But it will also read <i>~/.sqitch/sqitch.conf</i> for user-specific settings. Since MySQL's &quot;mysql client&quot; &lt;https://dev.mysql.com/doc/refman/5.7/en/mysql.html&gt; is not in the path on my system, let's go ahead an tell it where to find the client on our computer (don't bother if you're using the Docker image &lt;https://hub.docker.com/r/sqitch/sqitch/&gt; because it uses the client inside the container, not on your host machine):</p>

<pre>  &gt; sqitch config --user engine.mysql.client /usr/local/mysql/bin/mysql
</pre>
<p>And let's also tell it who we are, since this data will be used in all of our projects:</p>

<pre>  &gt; sqitch config --user user.name 'Marge N. O’Vera'
  &gt; sqitch config --user user.email 'marge@example.com'
</pre>
<p>Have a look at <i>~/.sqitch/sqitch.conf</i> and you'll see this:</p>

<pre>  &gt; cat ~/.sqitch/sqitch.conf
  [engine &quot;mysql&quot;]
        client = /usr/local/mysql/bin/mysql
  [user]
        name = Marge N. O’Vera
        email = marge@example.com
</pre>
<p>Which means that Sqitch should be able to find &quot;mysql&quot; for any project, and that it will always properly identify us when planning and committing changes.</p>
<p>Back to the repository. Have a look at the plan file, <i>sqitch.plan</i>:</p>

<pre>  &gt; cat sqitch.plan
  %syntax-version=1.0.0
  %project=flipr
  %uri=https://github.com/sqitchers/sqitch-mysql-intro/
</pre>
<p>Note that it has picked up on the name and URI of the app we're building. Sqitch uses this data to manage cross-project dependencies. The &quot;%syntax-version&quot; pragma is always set by Sqitch, so that it always knows how to parse the plan, even if the format changes in the future.</p>
<p>Let's commit these changes and start creating the database changes.</p>

<pre>  &gt; git add .
  &gt; git commit -am 'Initialize Sqitch configuration.'
  [main 79fe2cc] Initialize Sqitch configuration.
   2 files changed, 19 insertions(+)
   create mode 100644 sqitch.conf
   create mode 100644 sqitch.plan
</pre> <h2>Our First Change</h2>
<p>First, our app will need a database user, so let's create one. Run this command:</p>

<pre>  &gt; sqitch add appuser -n 'Creates a an application user.'
  Created deploy/appuser.sql
  Created revert/appuser.sql
  Created verify/appuser.sql
  Added &quot;appuser&quot; to sqitch.plan
</pre>
<p>The &quot;add&quot; command adds a database change to the plan and writes deploy, revert, and verify scripts that represent the change. Now we edit these files. The &quot;deploy&quot; script's job is to create the table. By default, the <i>deploy/appuser.sql</i> file looks like this:</p>

<pre>  -- Deploy flipr:appuser to mysql
  BEGIN;
  -- XXX Add DDLs here.
  COMMIT;
</pre>
<p>What we want to do is to replace the &quot;XXX&quot; comment with the &quot;CREATE USER&quot; statement, like so:</p>

<pre>  -- Deploy flipr:users to mysql
  BEGIN;
  CREATE USER flipr;
  COMMIT;
</pre>
<p>The &quot;revert&quot; script's job is to precisely revert the change to the deploy script, so we edit this to <i>revert/appuser.sql</i> to look like this:</p>

<pre>  -- Revert flipr:users from mysql
  BEGIN;
  DROP USER flipr;
  COMMIT;
</pre>
<p>Now we can try deploying this change. First, we need to create a database to deploy to:</p>

<pre>  &gt; mysql -u root --execute 'CREATE DATABASE flipr_test'
</pre>
<p>Now we tell Sqitch where to send the change via a database URI &lt;https://github.com/libwww-perl/uri-db/&gt;:</p>

<pre>  &gt; sqitch deploy db:mysql://root@/flipr_test
  Deploying changes to db:mysql://root@/flipr_test
    + appuser .. ok
</pre>
<p>First Sqitch created the registry database and tables used to track database changes. The registry database is separate from the database to which the &quot;appuser&quot; change was deployed; by default, its name is &quot;sqitch&quot;, and will be used to manage <i>all</i> projects on a single MySQL server. Ideally, only Sqitch data will be stored in this database, so it probably makes the most sense to create a superuser named &quot;sqitch&quot; or something similar and use it to deploy changes.</p>
<p>If you'd like it to use a different database as the registry database, use &quot;sqitch engine add mysql $name&quot; to configure it (or via the &quot;target&quot; command; more below). This will be useful if you don't want to use the same registry database to manage multiple databases on the same server.</p>
<p>Next, Sqitch deploys changes to the target database, which we specified on the command-line. We only have one change so far; the &quot;+&quot; reinforces the idea that the change is being <i>added</i> to the database.</p>
<p>With this change deployed, if you connect to the database, you'll be able to see the user:</p>

<pre>  &gt; mysql -u root --execute &quot;SELECT user from mysql.user WHERE user = 'flipr';&quot;
  +-------+
  | User  |
  +-------+
  | flipr |
  +-------+
</pre> <h3>Trust, But Verify</h3>
<p>But that's too much work. do you really want to do something like that after every deploy?</p>
<p>Here's where the &quot;verify&quot; script comes in. Its job is to test that the deploy did was it was supposed to. It should do so without regard to any data that might be in the database, and should throw an error if the deploy was not successful. The simplest way to see if a user exists is to check the &quot;mysql.user&quot; table. However, throwing an error in the event that the user does not exist is tricky in MySQL. To simplify things, on MySQL 5.5.0 and higher, Sqitch provides a custom function you can use in your tests, checkit(). It works kind of like a &quot;CHECK&quot; constraint in other databases: pass an expression as the first argument, and an error message as the second. If the expression evaluates to false, an exception will be thrown with the error message.</p>
<p>Give it a try. Put this query into <i>verify/appuser.sql</i>:</p>

<pre>  SELECT sqitch.checkit(COUNT(*), 'User &quot;flipr&quot; does not exist')
    FROM mysql.user WHERE user = 'flipr';
</pre>
<p>This will work well as long as we know that the registry database is named &quot;sqitch&quot;. If you've set &quot;engine.mysql.registry&quot; to a different value, you will need to make sure you specify the correct database name in the script.</p>
<p>In some configurations, Sqitch does not include checkit(). You can add it by connecting to the sqitch registry database as a super user and running:</p>

<pre>  DELIMITER |
  CREATE FUNCTION checkit(doit INTEGER, message VARCHAR(256)) RETURNS INTEGER DETERMINISTIC
  BEGIN
      IF doit IS NULL OR doit = 0 THEN
          SIGNAL SQLSTATE 'ERR0R' SET MESSAGE_TEXT = message;
      END IF;
      RETURN doit;
  END;
  |
</pre>
<p>Now you can run the &quot;verify&quot; script with the &quot;verify&quot; command:</p>

<pre>  &gt; sqitch verify db:mysql://root@/flipr_test
  Verifying flipr_test
    * appuser .. ok
  Verify successful
</pre>
<p>Looks good! If you want to make sure that the verify script correctly dies if the table doesn't exist, temporarily change the user name in the script to something that doesn't exist, something like:</p>

<pre>  SELECT sqitch.checkit(COUNT(*), 'User &quot;flipr&quot; does not exist')
    FROM mysql.user WHERE user = 'nonesuch';
</pre>
<p>Then &quot;verify&quot; again:</p>

<pre>  &gt; sqitch verify db:mysql://root@/flipr_test
  Verifying db:mysql://root@/flipr_test
    * appuser .. ERROR 1644 (ERR0R) at line 5 in file: 'verify/appuser.sql': User &quot;flipr&quot; does not exist
  # Verify script &quot;verify/appuser.sql&quot; failed.
  not ok
  Verify Summary Report
  ---------------------
  Changes: 1
  Errors:  1
  Verify failed
</pre>
<p>The checkit() function is kind enough to use the error message to tell us what the problem is. Don't forget to change the table name back before continuing!</p> <h3>Status, Revert, Log, Repeat</h3>
<p>For purely informational purposes, we can always see how a deployment was recorded via the &quot;status&quot; command, which reads the tables from the registry database:</p>

<pre>  &gt; sqitch status db:mysql://root@/flipr_test
  # On database db:mysql://root@/flipr_test
  # Project:  flipr
  # Change:   f56dd1a1ab029f398cec2cebb2ecc527fa0332c2
  # Name:     appuser
  # Deployed: 2013-12-31 13:13:17 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Let's make sure that we can revert the change:</p>

<pre>  &gt; sqitch revert db:mysql://root@/flipr_test
  Revert all changes from db:mysql://root@/flipr_test? [Yes] 
    - appuser .. ok
</pre>
<p>The &quot;revert&quot; command first prompts to make sure that we really do want to revert. This is to prevent unnecessary accidents. You can pass the &quot;-y&quot; option to disable the prompt. Also, notice the &quot;-&quot; before the change name in the output, which reinforces that the change is being <i>removed</i> from the database. And now the schema should be gone:</p>

<pre>  &gt; mysql -u root --execute &quot;SELECT user from mysql.user WHERE user = 'flipr';&quot;
</pre>
<p>And the status message should reflect as much:</p>

<pre>  &gt; sqitch status db:mysql://root@/flipr_test
  # On database db:mysql://root@/flipr_test
  No changes deployed
</pre>
<p>Of course, since nothing is deployed, the &quot;verify&quot; command has nothing to verify:</p>

<pre>  &gt; sqitch verify db:mysql://root@/flipr_test
  Verifying db:mysql://root@/flipr_test
  No changes deployed
</pre>
<p>However, we still have a record that the change happened, visible via the &quot;log&quot; command:</p>

<pre>  &gt; sqitch log db:mysql://root@/flipr_test
  On database db:mysql://root@/flipr_test
  Revert f56dd1a1ab029f398cec2cebb2ecc527fa0332c2
  Name:      appuser
  Committer: Marge N. O’Vera &lt;marge@example.com&gt;
  Date:      2013-12-31 13:26:39 -0800
      Creates a an application user.
  Deploy f56dd1a1ab029f398cec2cebb2ecc527fa0332c2
  Name:      appuser
  Committer: Marge N. O’Vera &lt;marge@example.com&gt;
  Date:      2013-12-31 13:13:17 -0800
      Creates a an application user.
</pre>
<p>Note that the actions we took are shown in reverse chronological order, with the revert first and then the deploy.</p>
<p>Cool. Now let's commit it.</p>

<pre>  &gt; git add .
  &gt; git commit -m 'Add the &quot;flipr&quot; user.'
  [main c63acb9] Add the &quot;flipr&quot; user.
   4 files changed, 23 insertions(+)
   create mode 100644 deploy/appuser.sql
   create mode 100644 revert/appuser.sql
   create mode 100644 verify/appuser.sql
</pre>
<p>And then deploy again. This time, let's use the &quot;--verify&quot; option, so that the &quot;verify&quot; script is applied when the change is deployed:</p>

<pre>  &gt; sqitch deploy --verify db:mysql://root@/flipr_test
  Deploying changes to db:mysql://root@/flipr_test
    + appuser .. ok
</pre>
<p>And now the &quot;flipr&quot; user should be back:</p>

<pre>  &gt; mysql -u root --execute &quot;SELECT user from mysql.user WHERE user = 'flipr';&quot;
  +-------+
  | user  |
  +-------+
  | flipr |
  +-------+
</pre>
<p>When we look at the status, the deployment will be there:</p>

<pre>  &gt; sqitch status db:mysql://root@/flipr_test
  # On database db:mysql://root@/flipr_test
  # Project:  flipr
  # Change:   f56dd1a1ab029f398cec2cebb2ecc527fa0332c2
  # Name:     appuser
  # Deployed: 2013-12-31 13:28:23 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre> <h2>On Target</h2>
<p>I'm getting a little tired of always having to type &quot;db:mysql://root@/flipr_test&quot;, aren't you? This database connection URI &lt;https://github.com/libwww-perl/uri-db/&gt; tells Sqitch how to connect to the deployment target, but we don't have to keep using the URI. We can name the target:</p>

<pre>  &gt; sqitch target add flipr_test db:mysql://root@/flipr_test
</pre>
<p>The &quot;target&quot; command, inspired by &quot;git-remote&quot; &lt;https://git-scm.com/docs/git-remote&gt;, allows management of one or more named deployment targets. We've just added a target named &quot;flipr_test&quot;, which means we can use the string &quot;flipr_test&quot; for the target, rather than the URI. But since we're doing so much testing, we can also tell Sqitch to deploy to the &quot;flipr_test&quot; target by default:</p>

<pre>  &gt; sqitch engine add mysql flipr_test
</pre>
<p>Now we can omit the target argument altogether, unless we need to deploy to another database. Which we will, eventually, but at least our examples will be simpler from here on in, e.g.:</p>

<pre>  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   f56dd1a1ab029f398cec2cebb2ecc527fa0332c2
  # Name:     appuser
  # Deployed: 2013-12-31 13:28:23 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Yay, that allows things to be a little more concise. Let's also make sure that changes are verified after deploying them:</p>

<pre>  &gt; sqitch config --bool deploy.verify true
  &gt; sqitch config --bool rebase.verify true
</pre>
<p>We'll see the &quot;rebase&quot; command a bit later. In the meantime, let's commit the new configuration and and make some more changes!</p>

<pre>  &gt; git commit -am 'Set default target and always verify.'
  [main c793050] Set default target and always verify.
   1 file changed, 8 insertions(+)
</pre> <h2>Deploy with Dependency</h2>
<p>Let's add another change, this time to create a table. Our app will need users, of course, so we'll create a table for them. First, add the new change:</p>

<pre>  &gt; sqitch add users --requires appuser -n 'Creates table to track our users.'
  Created deploy/users.sql
  Created revert/users.sql
  Created verify/users.sql
  Added &quot;users [appuser]&quot; to sqitch.plan
</pre>
<p>Note that we're requiring the &quot;appuser&quot; change as a dependency of the new &quot;users&quot; change. Although that change has already been added to the plan and therefore should always be applied before the &quot;users&quot; change, it's a good idea to be explicit about dependencies.</p>
<p>Now edit the scripts. When you're done, <i>deploy/users.sql</i> should look like this:</p>

<pre>  -- Deploy flipr:users to mysql
  -- requires: appuser
  BEGIN;
  CREATE TABLE users (
      nickname  VARCHAR(512) PRIMARY KEY,
      password  VARCHAR(512) NOT NULL,
      timestamp DATETIME(6)  NOT NULL
  );
  GRANT SELECT ON TABLE users TO flipr;
  COMMIT;
</pre>
<p>A few things to notice here. On the second line, the dependence on the &quot;appuser&quot; change has been listed. This doesn't do anything, but the default MySQL &quot;deploy&quot; template lists it here for your reference while editing the file. Useful, right?</p>
<p>The &quot;flipr&quot; user has been granted &quot;SELECT&quot; access to the table. The app needs to read the data, right? This is why we need to require the &quot;appuser&quot; change.</p>
<p>Now for the verify script. The simplest way to check that the table was created and has the expected columns without touching the data? Just select from the table with a false &quot;WHERE&quot; clause. Add this to <i>verify/users.sql</i>:</p>

<pre>  SELECT nickname, password, timestamp
    FROM users
   WHERE 0;
</pre>
<p>Now for the revert script: all we have to do is drop the table. Add this to <i>revert/users.sql</i>:</p>

<pre>  DROP TABLE users;
</pre>
<p>Couldn't be much simpler, right? Let's deploy this bad boy:</p>

<pre>  &gt; sqitch deploy
  Deploying changes to flipr_test
    + users .. ok
</pre>
<p>We know, since verification is enabled, that the table must have been created. But for the purposes of visibility, let's have a quick look:</p>

<pre>  &gt; mysql -u root -D flipr_test --execute 'SHOW TABLES'
  +----------------------+
  | Tables_in_flipr_test |
  +----------------------+
  | users                |
  +----------------------+
</pre>
<p>We can also verify all currently deployed changes with the &quot;verify&quot; command:</p>

<pre>  &gt; sqitch verify
  Verifying flipr_test
    * appuser .. ok
    * users .... ok
  Verify successful
</pre>
<p>Now have a look at the status:</p>

<pre>  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   2bd1190fdb324c2609f0c7f0cef73d8cb434ba0e
  # Name:     users
  # Deployed: 2013-12-31 13:34:25 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Success! Let's make sure we can revert the change, as well:</p>

<pre>  &gt; sqitch revert --to @HEAD^ -y
  Reverting changes to appuser from flipr_test
    - users .. ok
</pre>
<p>Note that we've used the &quot;--to&quot; option to specify the change to revert to. And what do we revert to? The symbolic tag @HEAD, when passed to &quot;revert&quot;, always refers to the last change deployed to the database. (For other commands, it refers to the last change in the plan.) Appending the caret (&quot;^&quot;) tells Sqitch to select the change <i>prior</i> to the last deployed change. So we revert to &quot;appuser&quot;, the penultimate change. The other potentially useful symbolic tag is @ROOT, which refers to the first change deployed to the database (or in the plan, depending on the command).</p>
<p>Back to the database. The &quot;users&quot; table should be gone but the &quot;flipr&quot; user should still be around:</p>

<pre>  &gt; mysql -u root -D flipr_test --execute 'SHOW TABLES'
  &gt; mysql -u root --execute &quot;SELECT user from mysql.user WHERE user = 'flipr';&quot;
  +-------+
  | User  |
  +-------+
  | flipr |
  +-------+
</pre>
<p>The &quot;status&quot; command politely informs us that we have undeployed changes:</p>

<pre>  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   f56dd1a1ab029f398cec2cebb2ecc527fa0332c2
  # Name:     appuser
  # Deployed: 2013-12-31 13:28:23 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Undeployed change:
    * users
</pre>
<p>As does the &quot;verify&quot; command:</p>

<pre>  &gt; sqitch verify
  Verifying flipr_test
    * appuser .. ok
  Undeployed change:
    * users
  Verify successful
</pre>
<p>Note that the verify is successful, because all currently-deployed changes are verified. The list of undeployed changes (just &quot;users&quot; here) reminds us about the current state.</p>
<p>Okay, let's commit and deploy again:</p>

<pre>  &gt; git add .
  &gt; git commit -am 'Add users table.'
  [main 7c99fb0] Add users table.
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
  # Change:   2bd1190fdb324c2609f0c7f0cef73d8cb434ba0e
  # Name:     users
  # Deployed: 2013-12-31 13:37:02 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Excellent. Let's do some more!</p> <h2>Add Two at Once</h2>
<p>Let's add a couple more changes to add functions for managing users.</p>

<pre>  &gt; sqitch add insert_user --requires users --requires appuser \
    -n 'Creates a function to insert a user.'
  Created deploy/insert_user.sql
  Created revert/insert_user.sql
  Created verify/insert_user.sql
  Added &quot;insert_user [users appuser]&quot; to sqitch.plan
  &gt; sqitch add change_pass --requires users --requires appuser \
    -n 'Creates a function to change a user password.'
  Created deploy/change_pass.sql
  Created revert/change_pass.sql
  Created verify/change_pass.sql
  Added &quot;change_pass [users appuser]&quot; to sqitch.plan
</pre>
<p>Now might be a good time to have a look at the deployment plan:</p>

<pre>  &gt; cat sqitch.plan
  %syntax-version=1.0.0
  %project=flipr
  %uri=https://github.com/sqitchers/sqitch-mysql-intro/
  appuser 2013-12-31T21:04:04Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a an application user.
  users [appuser] 2013-12-31T21:32:48Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates table to track our users.
  insert_user [users appuser] 2013-12-31T21:37:29Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to insert a user.
  change_pass [users appuser] 2013-12-31T21:37:36Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to change a user password.
</pre>
<p>Each change appears on a single line with the name of the change, a bracketed list of dependencies, a timestamp, the name and email address of the user who planned the change, and a note.</p>
<p>Let's write the code for the new changes. Here's what <i>deploy/insert_user.sql</i> should look like:</p>

<pre>  -- Deploy flipr:insert_user to mysql
  -- requires: users
  -- requires: appuser
  BEGIN;
  DELIMITER //
  CREATE PROCEDURE insert_user(
      nickname VARCHAR(512),
      password VARCHAR(512)
  ) SQL SECURITY DEFINER
  BEGIN
      INSERT INTO users (nickname, password, timestamp)
      VALUES (nickname, md5(password), UTC_TIMESTAMP(6));
  END
  //
  DELIMITER ;
  GRANT EXECUTE ON PROCEDURE insert_user to flipr;
  COMMIT;
</pre>
<p>Here's what <i>verify/insert_user.sql</i> might look like, using the Sqitch checkit() function again:</p>

<pre>  -- Verify flipr:insert_user on mysql
  BEGIN;
  SELECT sqitch.checkit(COUNT(*), 'Procedure &quot;insert_user&quot; does not exist')
    FROM information_schema.routines
   WHERE routine_schema = database()
     AND routine_name = 'insert_user';
  ROLLBACK;
</pre>
<p>We simply take advantage of the fact that the new procedure should be listed in the &quot;information_schema.routines&quot; table and throw an exception if it does not exist.</p>
<p>And <i>revert/insert_user.sql</i> should look something like this:</p>

<pre>  -- Revert flipr:insert_user from mysql
  BEGIN;
  DROP PROCEDURE insert_user;
  COMMIT;
</pre>
<p>Now for &quot;change_pass&quot;; <i>deploy/change_pass.sql</i> might look like this:</p>

<pre>  -- Deploy flipr:change_pass to mysql
  -- requires: users
  -- requires: appuser
  BEGIN;
  DELIMITER //
  CREATE FUNCTION change_pass(
      nickname VARCHAR(512),
      oldpass  VARCHAR(512),
      newpass  VARCHAR(512)
  ) RETURNS INTEGER DETERMINISTIC SQL SECURITY DEFINER
  BEGIN
      UPDATE users
         SET password = md5(newpass)
       WHERE nickname = nickname
         AND password = md5(oldpass);
      RETURN ROW_COUNT();
  END;
  //
  DELIMITER ;
  GRANT EXECUTE ON FUNCTION change_pass to flipr;
  COMMIT;
</pre>
<p>Use checkit() in <i>verify/change_pass.sql</i> again:</p>

<pre>  BEGIN;
  SELECT sqitch.checkit(COUNT(*), 'Procedure &quot;change_pass&quot; does not exist')
    FROM information_schema.routines
   WHERE routine_schema = database()
     AND routine_name = 'change_pass';
  COMMIT;
</pre>
<p>And of course, its &quot;revert&quot; script, <i>revert/change_pass.sql</i>, should look something like:</p>

<pre>  -- Revert flipr:change_pass from mysql
  BEGIN;
  DROP FUNCTION change_pass;
  COMMIT;
</pre>
<p>Try em out!</p>

<pre>  &gt; sqitch deploy
  Deploying changes to flipr_test
    + insert_user .. ok
    + change_pass .. ok
</pre>
<p>Do we have the functions? Of course we do, they were verified. Still, have a look:</p>

<pre>  &gt; mysql -u root --execute &quot;SELECT routine_name FROM information_schema.routines WHERE routine_schema = 'flipr_test'&quot;
  +--------------+
  | routine_name |
  +--------------+
  | change_pass  |
  | insert_user  |
  +--------------+
</pre>
<p>And what's the status?</p>

<pre>  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   b0a598b91ce97cf1b95ded97a6452bf03231a2cd
  # Name:     change_pass
  # Deployed: 2013-12-31 13:39:49 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Looks good. Let's make sure revert works:</p>

<pre>  &gt; sqitch revert -y --to @HEAD^^
  Reverting changes to users from flipr_test
    - change_pass .. ok
    - insert_user .. ok
  &gt; mysql -u root --execute &quot;SELECT routine_name FROM information_schema.routines WHERE routine_schema = 'flipr_test'&quot;
</pre>
<p>Note the use of &quot;@HEAD^^&quot; to specify that the revert be to two changes prior the last deployed change. Looks good. Let's do the commit and re-deploy dance:</p>

<pre>  &gt; git add .
  &gt; git commit -m 'Add `insert_user()` and `change_pass()`.'
  [main 0f95e13] Add `insert_user()` and `change_pass()`.
   7 files changed, 86 insertions(+)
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
  # Change:   b0a598b91ce97cf1b95ded97a6452bf03231a2cd
  # Name:     change_pass
  # Deployed: 2013-12-31 13:40:40 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
  &gt; sqitch verify
  Verifying flipr_test
    * appuser ...... ok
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
  [main 0595297] Tag the database with v1.0.0-dev1.
   1 file changed, 1 insertion(+)
  &gt; git tag v1.0.0-dev1 -am 'Tag v1.0.0-dev1'
</pre>
<p>Now let's bundle everything up for release:</p>

<pre>  &gt; sqitch bundle
  Bundling into bundle/
  Writing config
  Writing plan
  Writing scripts
    + appuser
    + users
    + insert_user
    + change_pass @v1.0.0-dev1
</pre>
<p>Now we can package the <i>bundle</i> directory and distribute it. When it gets installed somewhere, users can use Sqitch to deploy to the database. We ought to try deploying it, but first we'll need to revert our existing databases, as a single Sqitch project cannot be deployed to two databases on the same server unless it uses a different registry database and the checkit() function is not used in verify scripts. We have used checkit() quite a bit, so we need to keep the Sqitch database name just where it is. Fortunately, it's easy to build the database again, so let's just revert it.</p>

<pre>  &gt; sqitch revert -y
  Reverting all changes from flipr_test
    - change_pass .. ok
    - insert_user .. ok
    - users ........ ok
    - appuser ...... ok
</pre>
<p>Now we can try deploying the bundle:</p>

<pre>  &gt; cd bundle
  &gt; mysql -u root --execute 'CREATE DATABASE flipr_dev'
  &gt; sqitch deploy db:mysql://root@/flipr_dev
  Deploying changes to db:mysql://root@/flipr_dev
    + appuser ................... ok
    + users ..................... ok
    + insert_user ............... ok
    + change_pass @v1.0.0-dev1 .. ok
</pre>
<p>Great, all four changes were deployed and &quot;change_pass&quot; was tagged with &quot;@v1.0.0-dev1&quot;. Let's have a look at the status:</p>

<pre>  &gt; sqitch status db:mysql://root@/flipr_dev
  # On database db:mysql://root@/flipr_dev
  # Project:  flipr
  # Change:   b0a598b91ce97cf1b95ded97a6452bf03231a2cd
  # Name:     change_pass
  # Tag:      @v1.0.0-dev1
  # Deployed: 2013-12-31 13:44:04 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Looks good, eh? Go ahead and revert it:</p>

<pre>  &gt; sqitch revert -y db:mysql://root@/flipr_dev
  Reverting all changes from db:mysql://root@/flipr_dev
    - change_pass @v1.0.0-dev1 .. ok
    - insert_user ............... ok
    - users ..................... ok
    - appuser ................... ok
</pre>
<p>Now package it up and ship it!</p>

<pre>  &gt; cd ..
  &gt; mv bundle flipr-v1.0.0-dev1
  &gt; tar -czf flipr-v1.0.0-dev1.tgz flipr-v1.0.0-dev1
</pre> <h2>Flip Out</h2>
<p>Now that we've got the basics of user management done, let's get to work on the core of our product, the &quot;flip.&quot; Since other folks are working on other tasks in the repository, we'll work on a branch, so we can all stay out of each other's way. So let's branch:</p>

<pre>  &gt; git checkout -b flips
  Switched to a new branch 'flips'
</pre>
<p>Now we can add a new change to create a table for our flips.</p>

<pre>  &gt; sqitch add flips -r appuser -r users -n 'Adds table for storing flips.'
  Created deploy/flips.sql
  Created revert/flips.sql
  Created verify/flips.sql
  Added &quot;flips [appuser users]&quot; to sqitch.plan
</pre>
<p>You know the drill by now. Edit <i>deploy/flips.sql</i>:</p>

<pre>  -- Deploy flipr:flips to mysql
  -- requires: appuser
  -- requires: users
  BEGIN;
  CREATE TABLE flips (
      id        BIGINT UNSIGNED PRIMARY KEY AUTO_INCREMENT,
      nickname  VARCHAR(512) NOT NULL REFERENCES users(nickname),
      body      VARCHAR(180) NOT NULL,
      timestamp DATETIME(6)  NOT NULL
  );
  GRANT SELECT ON TABLE flips TO flipr;
  COMMIT;
</pre>
<p>Edit <i>verify/flips.sql</i>:</p>

<pre>  -- Verify flipr:flips on mysql
  BEGIN;
  SELECT id
       , nickname
       , body
       , timestamp
    FROM flipr.flips
   WHERE 0;
  ROLLBACK;
</pre>
<p>And edit <i>revert/flips.sql</i>:</p>

<pre>  -- Revert flipr:flips from mysql
  BEGIN;
  DROP TABLE flips;
  COMMIT;
</pre>
<p>And give it a whirl:</p>

<pre>  &gt; sqitch deploy
  Deploying changes to flipr_test
    + appuser ................... ok
    + users ..................... ok
    + insert_user ............... ok
    + change_pass @v1.0.0-dev1 .. ok
</pre>
<p>Look good?</p>

<pre>  &gt; sqitch status --show-tags
  # On database flipr_test
  # Project:  flipr
  # Change:   b3ccd37da58ac232c23edfa0adaf2d6f483842fd
  # Name:     flips
  # Deployed: 2013-12-31 13:55:04 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  # Tag:
  #   @v1.0.0-dev1 - 2013-12-31 13:55:04 -0800 - Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Note the use of &quot;--show-tags&quot; to show all the deployed tags. Now make it so:</p>

<pre>  &gt; git add .
  &gt; git commit -am 'Add flips table.'
  [flips ce1b53d] Add flips table.
   4 files changed, 37 insertions(+)
   create mode 100644 deploy/flips.sql
   create mode 100644 revert/flips.sql
   create mode 100644 verify/flips.sql
</pre> <h2>Wash, Rinse, Repeat</h2>
<p>Now comes the time to add functions to manage flips. I'm sure you have things nailed down now. Go ahead and add &quot;insert_flip&quot; and &quot;delete_flip&quot; changes and commit them. The &quot;insert_flip&quot; deploy script might look something like:</p>

<pre>  -- Deploy flipr:insert_flip to mysql
  -- requires: flips
  -- requires: appuser
  BEGIN;
  DELIMITER //
  CREATE FUNCTION insert_flip(
      nickname VARCHAR(512),
      body     VARCHAR(180)
  ) RETURNS BIGINT DETERMINISTIC SQL SECURITY DEFINER
  BEGIN
      INSERT INTO flips (nickname, body)
      VALUES (nickname, body);
      RETURN LAST_INSERT_ID();
  END;
  //
  DELIMITER ;
  GRANT EXECUTE ON FUNCTION insert_flip to flipr;
  COMMIT;
</pre>
<p>And the &quot;delete_flip&quot; deploy script might look something like:</p>

<pre>  -- Deploy flipr:delete_flip to mysql
  -- requires: flips
  -- requires: appuser
  BEGIN;
  DELIMITER //
  CREATE FUNCTION delete_flip(
      flip_id BIGINT
  ) RETURNS INTEGER DETERMINISTIC SQL SECURITY DEFINER
  BEGIN
      DELETE FROM flips WHERE id = flip_id;
      RETURN ROW_COUNT();
  END;
  //
  DELIMITER ;
  GRANT EXECUTE ON FUNCTION delete_flip to flipr;
  COMMIT;
</pre>
<p>The &quot;verify&quot; scripts are:</p>

<pre>  -- Verify flipr:insert_flip on mysql
  BEGIN;
  SELECT sqitch.checkit(COUNT(*), 'Function &quot;insert_flip&quot; does not exist')
    FROM information_schema.routines
   WHERE routine_schema = database()
     AND routine_name = 'insert_flip';
  ROLLBACK;
</pre>
<p>And:</p>

<pre>  -- Verify flipr:delete_flip on mysql
  BEGIN;
  SELECT sqitch.checkit(COUNT(*), 'Function &quot;delete_flip&quot; does not exist')
    FROM information_schema.routines
   WHERE routine_schema = database()
     AND routine_name = 'delete_flip';
  ROLLBACK;
</pre>
<p>The &quot;revert&quot; scripts are:</p>

<pre>  -- Revert flipr:insert_flip from mysql
  BEGIN;
  DROP FUNCTION insert_flip;
  COMMIT;
</pre>
<p>And:</p>

<pre>  -- Revert flipr:delete_flip from mysql
  BEGIN;
  DROP FUNCTION delete_flip;
  COMMIT;
</pre>
<p>Check the example git repository &lt;https://github.com/sqitchers/sqitch-intro&gt; for the complete details. Test &quot;deploy&quot; and &quot;revert&quot;, then commit it to the repository. The status should end up looking something like this:</p>

<pre>  &gt; sqitch status --show-tags
  # On database flipr_test
  # Project:  flipr
  # Change:   7bf30e6b7b0a4e61f30dd4148f5b837bdddae086
  # Name:     delete_flip
  # Deployed: 2013-12-31 13:58:54 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  # Tag:
  #   @v1.0.0-dev1 - 2013-12-31 13:55:04 -0800 - Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Good, we've finished this feature. Time to merge back into &quot;main&quot;.</p> <h3>Emergency</h3>
<p>Let's do it:</p>

<pre>  &gt; git checkout main
  Switched to branch 'main'
  &gt; git pull
  Updating 0595297..5a58089
  Fast-forward
   deploy/delete_list.sql | 22 ++++++++++++++++++++++
   deploy/insert_list.sql | 25 +++++++++++++++++++++++++
   deploy/lists.sql       | 17 +++++++++++++++++
   revert/delete_list.sql |  7 +++++++
   revert/insert_list.sql |  7 +++++++
   revert/lists.sql       |  7 +++++++
   sqitch.plan            |  4 ++++
   verify/delete_list.sql | 10 ++++++++++
   verify/insert_list.sql | 10 ++++++++++
   verify/lists.sql       |  8 ++++++++
   10 files changed, 117 insertions(+)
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
  HEAD is now at 5a58089 Merge branch 'lists'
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
  %uri=https://github.com/sqitchers/sqitch-mysql-intro/
  appuser 2013-12-31T21:04:04Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a an application user.
  users [appuser] 2013-12-31T21:32:48Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates table to track our users.
  insert_user [users appuser] 2013-12-31T21:37:29Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to insert a user.
  change_pass [users appuser] 2013-12-31T21:37:36Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to change a user password.
  @v1.0.0-dev1 2013-12-31T21:41:08Z Marge N. O’Vera &lt;marge@example.com&gt; # Tag v1.0.0-dev1.
  lists [appuser users] 2013-12-31T21:46:22Z Marge N. O’Vera &lt;marge@example.com&gt; # Adds table for storing lists.
  insert_list [lists appuser] 2013-12-31T21:48:14Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to insert a list.
  delete_list [lists appuser] 2013-12-31T21:49:41Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to insert a list.
  flips [appuser users] 2013-12-31T21:53:03Z Marge N. O’Vera &lt;marge@example.com&gt; # Adds table for storing flips.
  insert_flip [flips appuser] 2013-12-31T21:56:12Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to insert a flip.
  delete_flip [flips appuser] 2013-12-31T21:56:22Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to delete a flip.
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
    - appuser ................... ok
  Deploying changes to flipr_test
    + appuser ................... ok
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
  [flips d813f7c] Add `.gitattributes` with union merge for `sqitch.plan`.
   1 file changed, 1 insertion(+)
   create mode 100644 .gitattributes
</pre> <h3>Merges Mastered</h3>
<p>And now, finally, we can merge into &quot;main&quot;:</p>

<pre>  &gt; git checkout main
  Switched to branch 'main'
  &gt; git merge --no-ff flips -m &quot;Merge branch 'flips'&quot;
  Merge made by the 'recursive' strategy.
   .gitattributes         |  1 +
   deploy/delete_flip.sql | 22 ++++++++++++++++++++++
   deploy/flips.sql       | 16 ++++++++++++++++
   deploy/insert_flip.sql | 24 ++++++++++++++++++++++++
   revert/delete_flip.sql |  7 +++++++
   revert/flips.sql       |  7 +++++++
   revert/insert_flip.sql |  7 +++++++
   sqitch.plan            |  3 +++
   verify/delete_flip.sql | 10 ++++++++++
   verify/flips.sql       | 12 ++++++++++++
   verify/insert_flip.sql | 10 ++++++++++
   11 files changed, 119 insertions(+)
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
  %uri=https://github.com/sqitchers/sqitch-mysql-intro/
  appuser 2013-12-31T21:04:04Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a an application user.
  users [appuser] 2013-12-31T21:32:48Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates table to track our users.
  insert_user [users appuser] 2013-12-31T21:37:29Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to insert a user.
  change_pass [users appuser] 2013-12-31T21:37:36Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to change a user password.
  @v1.0.0-dev1 2013-12-31T21:41:08Z Marge N. O’Vera &lt;marge@example.com&gt; # Tag v1.0.0-dev1.
  lists [appuser users] 2013-12-31T21:46:22Z Marge N. O’Vera &lt;marge@example.com&gt; # Adds table for storing lists.
  insert_list [lists appuser] 2013-12-31T21:48:14Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to insert a list.
  delete_list [lists appuser] 2013-12-31T21:49:41Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to insert a list.
  flips [appuser users] 2013-12-31T21:53:03Z Marge N. O’Vera &lt;marge@example.com&gt; # Adds table for storing flips.
  insert_flip [flips appuser] 2013-12-31T21:56:12Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to insert a flip.
  delete_flip [flips appuser] 2013-12-31T21:56:22Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to delete a flip.
</pre>
<p>Much much better, a nice clean main now. And because it is now identical to the &quot;flips&quot; branch, we can just carry on. Go ahead and tag it, bundle, and release:</p>

<pre>  &gt; sqitch tag v1.0.0-dev2 -n 'Tag v1.0.0-dev2.'
  Tagged &quot;delete_flip&quot; with @v1.0.0-dev2
  &gt; git commit -am 'Tag the database with v1.0.0-dev2.'
  [main 76d6e15] Tag the database with v1.0.0-dev2.
   1 file changed, 1 insertion(+)
  &gt; git tag v1.0.0-dev2 -am 'Tag v1.0.0-dev2'
  &gt; sqitch bundle --dest-dir flipr-1.0.0-dev2
  Bundling into flipr-1.0.0-dev2
  Writing config
  Writing plan
  Writing scripts
    + appuser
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

<pre>  &gt; mysql -u root -D flipr_test --execute &quot;
      CALL insert_user('foo', 'secr3t');
      CALL insert_user('bar', 'secr3t');
      SELECT * FROM users;
  &quot;
  +----------+----------------------------------+----------------------------+
  | nickname | password                         | timestamp                  |
  +----------+----------------------------------+----------------------------+
  | bar      | 9695da4dd567a19f9b92065f240c6725 | 2013-12-31 22:06:28.359118 |
  | foo      | 9695da4dd567a19f9b92065f240c6725 | 2013-12-31 22:06:28.358789 |
  +----------+----------------------------------+----------------------------+
</pre>
<p>If user &quot;foo&quot; ever got access to the database, she could quickly discover that user &quot;bar&quot; has the same password and thus be able to exploit the account. Not a great idea. So we need to modify the insert_user() and change_pass() functions to fix that. How?</p>
<p>We can use MySQL's ENCRYPT() &lt;https://dev.mysql.com/doc/refman/5.7/en/encryption-functions.html#function_encrypt&gt; function to encrypt passwords with a salt, so that they're all unique. But how to deploy the changes to insert_user() and change_pass()?</p>
<p>Normally, modifying functions in database changes is a PITA &lt;https://www.urbandictionary.com/define.php?term=pita&gt;. You have to make changes like these:</p>
<dl> 
<dt>1.</dt> 
<dd>Copy <i>deploy/insert_user.sql</i> to <i>deploy/insert_user_encrypt.sql</i>.</dd> 
<dt>2.</dt> 
<dd>Edit <i>deploy/insert_user_encrypt.sql</i> to switch from MD5() to ENCRYPT().</dd> 
<dt>3.</dt> 
<dd>Copy <i>deploy/insert_user.sql</i> to <i>revert/insert_user_encrypt.sql</i>. Yes, copy the original change script to the new revert change.</dd> 
<dt>4.</dt> 
<dd>Copy <i>verify/insert_user.sql</i> to <i>verify/insert_user_encrypt.sql</i>.</dd> 
<dt>5.</dt> 
<dd>Edit <i>verify/insert_user_encrypt.sql</i> to test that the function now properly uses ENCRYPT().</dd> 
<dt>6.</dt> 
<dd>Test the changes to make sure you can deploy and revert the &quot;insert_user_encrypt&quot; change.</dd> 
<dt>7.</dt> 
<dd>Now do the same for the &quot;change_pass&quot; scripts.</dd>
</dl>
<p>But you can have Sqitch do it for you. The only requirement is that a tag appear between the two instances of a change we want to modify. In general, you're going to make a change like this after a release, which you've tagged anyway, right? Well we have, with &quot;@v1.0.0-dev2&quot; added in the previous section. With that, we can let Sqitch do most of the hard work for us, thanks to the &quot;rework&quot; command, which is similar to &quot;add&quot;:</p>

<pre>  &gt; sqitch rework insert_user -n 'Change insert_user to use encyrpt().'
  Added &quot;insert_user [insert_user@v1.0.0-dev2]&quot; to sqitch.plan.
  Modify these files as appropriate:
    * deploy/insert_user.sql
    * revert/insert_user.sql
    * verify/insert_user.sql
</pre>
<p>Oh, so we can edit those files in place. Nice! How does Sqitch do it? Well, in point of fact, it has copied the files to stand in for the previous instance of the &quot;insert_user&quot; change, which we can see via &quot;git status&quot;:</p>

<pre>  &gt; git status
  # On branch main
  # Your branch is ahead of 'origin/main' by 5 commits.
  #   (use &quot;git push&quot; to publish your local commits)
  #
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
<p>Had MySQL supported an &quot;OR REPLACE&quot; expression on &quot;CREATE FUNCTION&quot; and we had used it, our function deploy scripts would already idempotent. No matter how many times they were run, the end results would be the same instance of the function, with no duplicates or errors.</p>
<p>Alas, such is not the case for MySQL, so we will have to modify the scripts to drop the function before re-creating it. So let's do it. We'll modify the scripts drop and re-create the functions with to use ENCRYPT(). Make this change to <i>deploy/insert_user.sql</i>:</p>

<pre>  @@ -6,13 +6,14 @@ BEGIN;
 
   DELIMITER //
 
  +DROP PROCEDURE insert_user;
   CREATE PROCEDURE insert_user(
       nickname VARCHAR(512),
       password VARCHAR(512)
   ) SQL SECURITY DEFINER
   BEGIN
       INSERT INTO users (nickname, password, timestamp)
  -    VALUES (nickname, md5(password), UTC_TIMESTAMP(6));
  +    VALUES (nickname, ENCRYPT(md5(password), md5(FLOOR(RAND() * 0xFFFFFFFF))), UTC_TIMESTAMP(6));
   END
   //
</pre>
<p>We just need to add the &quot;DROP&quot; statement to the revert script, <i>revert/insert_user.sql</i>:</p>

<pre>  @@ -6,6 +6,7 @@ BEGIN;
 
   DELIMITER //
 
  +DROP PROCEDURE insert_user;
   CREATE PROCEDURE insert_user(
       nickname VARCHAR(512),
       password VARCHAR(512)
</pre>
<p>Go ahead and rework the &quot;change_pass&quot; change, too:</p>

<pre>  &gt; sqitch rework change_pass -n 'Change change_pass to use encyrpt().'
  Added &quot;change_pass [change_pass@v1.0.0-dev2]&quot; to sqitch.plan.
  Modify these files as appropriate:
    * deploy/change_pass.sql
    * revert/change_pass.sql
    * verify/change_pass.sql
</pre>
<p>And make this change to <i>deploy/change_pass.sql</i>:</p>

<pre>  @@ -6,6 +6,7 @@ BEGIN;
 
   DELIMITER //
 
  +DROP FUNCTION change_pass;
   CREATE FUNCTION change_pass(
       nickname VARCHAR(512),
       oldpass  VARCHAR(512),
  @@ -13,9 +14,9 @@ CREATE FUNCTION change_pass(
   ) RETURNS INTEGER DETERMINISTIC SQL SECURITY DEFINER
   BEGIN
       UPDATE users
  -       SET password = md5(newpass)
  +       SET password = ENCRYPT(md5(newpass), md5(FLOOR(RAND() * 0xFFFFFFFF)))
        WHERE nickname = nickname
  -       AND password = md5(oldpass);
  +       AND password = ENCRYPT(md5(oldpass), password);
       RETURN ROW_COUNT();
   END;
   //
</pre>
<p>And add the &quot;DROP FUNCTION&quot; statement to its revert script, too:</p>

<pre>  @@ -6,6 +6,7 @@ BEGIN;
 
   DELIMITER //
 
  +DROP FUNCTION change_pass;
   CREATE FUNCTION change_pass(
       nickname VARCHAR(512),
       oldpass  VARCHAR(512),
</pre>
<p>And now we're ready to try a deployment:</p>

<pre>  &gt;     sqitch deploy
  Deploying changes to flipr_test
    + insert_user .. ok
    + change_pass .. ok
</pre>
<p>So, are the changes deployed?</p>

<pre>  &gt; mysql -u root -D flipr_test --execute &quot;
      DELETE FROM users;
      CALL insert_user('foo', 'secr3t');
      CALL insert_user('bar', 'secr3t');
      SELECT * FROM users;
  &quot;
  +----------+---------------+----------------------------+
  | nickname | password      | timestamp                  |
  +----------+---------------+----------------------------+
  | bar      | 0aasvM1.AzY0Y | 2013-12-31 22:14:45.554942 |
  | foo      | 80v1DpnRrqbwo | 2013-12-31 22:14:45.554457 |
  +----------+---------------+----------------------------+
</pre>
<p>Awesome, the stored passwords are different now. But can we revert, even though we haven't written any reversion scripts?</p>

<pre>  &gt; sqitch revert --to @HEAD^^ -y
  Reverting changes to delete_flip @v1.0.0-dev2 from flipr_test
    - change_pass .. ok
    - insert_user .. ok
</pre>
<p>Did that work, are the MD5() passwords back?</p>

<pre>  &gt; mysql -u root -D flipr_test --execute &quot;
      DELETE FROM users;
      CALL insert_user('foo', 'secr3t');
      CALL insert_user('bar', 'secr3t');
      SELECT * FROM users;
  &quot;
  +----------+----------------------------------+----------------------------+
  | nickname | password                         | timestamp                  |
  +----------+----------------------------------+----------------------------+
  | bar      | 9695da4dd567a19f9b92065f240c6725 | 2013-12-31 22:15:29.843140 |
  | foo      | 9695da4dd567a19f9b92065f240c6725 | 2013-12-31 22:15:29.842700 |
  +----------+----------------------------------+----------------------------+
</pre>
<p>Yes, it works! Sqitch properly finds the original instances of these changes in the new script files that include tags.</p>
<p>But what about the verify script? How can we verify that the functions have been modified to use ENCRYPT()? I think the simplest thing to do is to examine the body of the function as returned by &quot;INFORMATION_SCHEMA.ROUTINES&quot; &lt;https://dev.mysql.com/doc/refman/5.7/en/information-schema-routines-table.html&gt; So the &quot;insert_user&quot; verify script looks like this:</p>

<pre>  -- Verify flipr:insert_user on mysql
  BEGIN;
  SELECT sqitch.checkit(COUNT(*), 'Procedure &quot;insert_user&quot; does not exist or is not up-to-date')
    FROM information_schema.routines
   WHERE routine_schema = database()
     AND routine_name = 'insert_user'
     AND routine_definition LIKE '%ENCRYPT(md5(password), md5(FLOOR(RAND() * 0xFFFFFFFF))%';
  ROLLBACK;
</pre>
<p>And the &quot;change_pass&quot; verify script looks like this:</p>

<pre>  -- Verify flipr:change_pass on mysql
  BEGIN;
  SELECT sqitch.checkit(COUNT(*), 'Procedure &quot;change_pass&quot; does not exist or is not up-to-date')
    FROM information_schema.routines
   WHERE routine_schema = database()
     AND routine_name = 'change_pass'
     AND routine_definition LIKE '%ENCRYPT(md5(oldpass), password)%';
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
  &gt; git commit -m 'Use encrypt() to encrypt passwords.'
  [main abcce73] Use encrypt() to encrypt passwords.
   13 files changed, 137 insertions(+), 9 deletions(-)
   create mode 100644 deploy/change_pass@v1.0.0-dev2.sql
   create mode 100644 deploy/insert_user@v1.0.0-dev2.sql
   create mode 100644 revert/change_pass@v1.0.0-dev2.sql
   create mode 100644 revert/insert_user@v1.0.0-dev2.sql
   create mode 100644 verify/change_pass@v1.0.0-dev2.sql
   create mode 100644 verify/insert_user@v1.0.0-dev2.sql
  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   6f2e1cd4b1c031a66930811328cfcdb0389d8320
  # Name:     change_pass
  # Deployed: 2013-12-31 14:16:45 -0800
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
