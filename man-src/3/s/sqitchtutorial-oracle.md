---
title: "sqitchtutorial-oracle(3)"
name: "sqitchtutorial-oracle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitchtutorial-oracle/"
description: "sqitchtutorial-oracle – A tutorial introduction to Sqitch change management on Oracle"
---

<p>sqitchtutorial-oracle - A tutorial introduction to Sqitch change management on Oracle</p> <h2>Synopsis</h2>
<pre><code>  sqitch *</code></pre><h2>Description</h2>
<p>This tutorial explains how to create a sqitch-enabled Oracle project, use a VCS for deployment planning, and work with other developers to make sure changes remain in sync and in the proper order.</p>
<p>We'll start by creating new project from scratch, a fictional antisocial networking site called Flipr. All examples use Git &lt;https://git-scm.com/&gt; as the VCS and Oracle &lt;https://www.oracle.com/us/products/database/&gt; as the storage engine. Note that you will need to set $ORACLE_HOME &lt;https://www.orafaq.com/wiki/ORACLE_HOME&gt; so that all the database connections will work.</p>
<p>If you'd like to manage a database with a different database engine, see one of the following other tutorials:</p>
<dl> 
<dt>PostgreSQL, Yugabyte, and CockroachDB Tutorial</dt> 
 
<dt>SQLite Tutorial</dt> 
 
<dt>MySQL and MariaDB Tutorial</dt> 
 
<dt>Firebird Tutorial</dt> 
 
<dt>Vertica Tutorial</dt> 
 
<dt>Exasol Tutorial</dt> 
 
<dt>Snowflake Tutorial</dt> 
 
<dt>ClickHouse Tutorial</dt> 

</dl> <h3>Prerequisites</h3>
<p>Sqitch requires Oracle Instant Client &lt;https://www.oracle.com/database/technologies/instant-client.html&gt; and the DBD::Oracle Perl module to manage Oracle databases. Skip this section if you already have them installed and configured.</p>
<p><i>Instant Client</i></p>
<p>Sqitch requires three Instant Client packages:</p>
<dl> 
<dt>1.</dt> 
<dd>Instant Client Basic</dd> 
<dt>2.</dt> 
<dd>Instant Client SQL*Plus</dd> 
<dt>3.</dt> 
<dd>Instant Client SDK</dd>
</dl>
<p>Download all three as appropriate for your platform and OS, unpack them and put them all in a single directory, such as <i>instantclient</i> in your home directory. Then set the $ORACLE_HOME environment variable to that directory and add it to the path the PATH and LD_LIBRARY_PATH variables. For example:</p>

<pre>  export ORACLE_HOME=$HOME/instantclient
  export PATH=$ORACLE_HOME:$PATH
  export LD_LIBRARY_PATH=$ORACLE_HOME
</pre>
<p><i>DBD::Oracle</i></p>
<p>With these variables in place, install DBD::Oracle, like so:</p>

<pre>  cpanm DBD::Oracle
</pre>
<p>If you run into issues, consult DBD::Oracle::Troubleshooting and the relevant platform-specific &quot;DBD::Oracle::Troubleshooting::*&quot; guides listed here &lt;https://metacpan.org/dist/DBD-Oracle&gt;.</p> <h3>Test Environment</h3>
<p>If you have an Oracle instance ready to hand, you can skip this section. For For those who don't have a handy Oracle instance lying around, try using one of the Oracle-XE Docker images &lt;https://hub.docker.com/r/gvenzl/oracle-xe&gt; or the Database Virtual Box Appliance &lt;https://www.oracle.com/database/technologies/databaseappdev-vm.html&gt;. Details on each follow.</p>
<p><i>Oracle-XE Docker Configuration</i></p>
<p>The simplest way to the Sqitch Oracle engine is with the [gvenzl/oracle-xe](https://hub.docker.com/r/gvenzl/oracle-xe) docker image. Essentially, start it like so:</p>

<pre>  docker run -d -p 1521:1521 \
    -e ORACLE_PASSWORD=oracle \
    -e APP_USER=scott \
    -e APP_USER_PASSWORD=tiger \
    gvenzl/oracle-xe:18-slim
</pre>
<p>This will create a user (and schema) named &quot;scott&quot; in the pluggable database &quot;pdb1&quot;. To create a SID named &quot;flipr_test&quot; pointing to the &quot;pdb1&quot; database, add this entry to <i>$ORACLE_HOME</i><i>/network/admin/tnsnames.ora</i>:</p>

<pre>  FLIPR_TEST =
    (DESCRIPTION =
      (ADDRESS = (PROTOCOL = TCP)(HOST = localhost)(PORT = 1521))
      (CONNECT_DATA =
        (SERVER = DEDICATED)
        (SERVICE_NAME = pdb1)
      )
    )
</pre>
<p><i>Virtual Box Configuration</i></p>
<p>Some instructions for setting up the Database Virtual Box Appliance for following along in this tutorial.</p>
<ul> <li>See <i>t/oracle.t</i> for instructions on downloading, installing, and configuring the Oracle developer days VM.</li> <li>Download and install VirtualBox &lt;https://www.virtualbox.org/wiki/Downloads&gt;.</li> <li>Download the VM from the Database Virtual Box Appliance &lt;https://www.oracle.com/database/technologies/databaseappdev-vm.html&gt; page and import it into VirtualBox.</li> <li>Once the VM is imported into VirtualBox and started, login with the username &quot;oracle&quot; and the password &quot;oracle&quot;. Then, in VirtualBox, go to Settings -&gt; Network, select the NAT adapter, and add two port forwarding rules (https://barrymcgillin.blogspot.com/2011/12/using-oracle-developer-days-virtualbox.html):  <pre>  Host Port | Guest Port
 -----------+------------
       1521 |       1521
       2222 |         22
    </pre> <p>Then restart the VM. You should then be able to connect from your host with:</p>  <pre>  sqlplus sys/oracle@localhost/ORCL as sysdba
    </pre> <p>If this fails with either of these errors:</p>  <pre>  ORA-01017: invalid username/password; logon denied ORA-21561: OID
  generation failed
    </pre> <p>Make sure that your computer's hostname is on the localhost line of <i>/etc/hosts</i> (reference &lt;https://sourceforge.net/p/tora/discussion/52737/thread/f68b89ad/&gt;):</p>  <pre>  &gt; hostname
  stickywicket
  &gt; grep 127 /etc/hosts
  127.0.0.1    localhost stickywicket
    </pre> </li> <li>Give user &quot;scott&quot; the access it needs:  <pre>  ALTER USER scott IDENTIFIED BY tiger;
  GRANT ALL PRIVILEGES TO scott;
    </pre> </li> <li>To create a SID named &quot;flipr_test&quot; pointing to the &quot;pdb1&quot; database, add this entry to <i>$ORACLE_HOME</i><i>/network/admin/tnsnames.ora</i>:  <pre>  FLIPR_TEST =
    (DESCRIPTION =
      (ADDRESS = (PROTOCOL = TCP)(HOST = localhost)(PORT = 1521))
      (CONNECT_DATA =
        (SERVER = DEDICATED)
        (SERVICE_NAME = orcl)
      )
    )
    </pre> </li>
</ul> <h2>Starting a New Project</h2>
<p>Usually the first thing to do when starting a new project is to create a source code repository. So let's do that with Git:</p>

<pre>  &gt; mkdir flipr
  &gt; cd flipr 
  &gt; git init .
  Initialized empty Git repository in /flipr/.git/
  &gt; touch README.md
  &gt; git add .
  &gt; git commit -am 'Initialize project, add README.'
  [main (root-commit) 1bd134b] Initialize project, add README.
   1 file changed, 38 insertions(+)
   create mode 100644 README.md
</pre>
<p>If you're a Git user and want to follow along the history, the repository used in these examples is on GitHub &lt;https://github.com/sqitchers/sqitch-oracle-intro&gt;.</p>
<p>Now that we have a repository, let's get started with Sqitch. Every Sqitch project must have a name associated with it, and, optionally, a unique URI. We recommend including the URI, as it increases the uniqueness of object identifiers internally, so let's specify one when we initialize Sqitch: identifiers internally, and will prevent the deployment of a different project with the same name. So let's specify one when we initialize Sqitch:</p>

<pre>  Created sqitch.conf
  Created sqitch.plan
  Created deploy/
  Created revert/
  Created verify/
</pre>
<p>Let's have a look at <i>sqitch.conf</i>:</p>

<pre>  &gt; cat sqitch.conf
  [core]
        engine = oracle
        # plan_file = sqitch.plan
        # top_dir = .
  # [engine &quot;oracle&quot;]
        # target = db:oracle:
        # registry = 
        # client = sqlplus
</pre>
<p>Good, it picked up on the fact that we're creating changes for the Oracle engine, thanks to the &quot;--engine oracle&quot; option, and saved it to the file. Furthermore, it wrote a commented-out &quot;[engine &quot;oracle&quot;]&quot; section with all the available Oracle engine-specific settings commented out and ready to be edited as appropriate. This includes the path to SQL*Plus &lt;https://www.orafaq.com/wiki/SQL*Plus&gt; in my $ORACLE_HOME.</p>
<p>By default, Sqitch will read <i>sqitch.conf</i> in the current directory for settings. But it will also read <i>~/.sqitch/sqitch.conf</i> for user-specific settings. Let's tell it who we are, since this data will be used in all of our projects:</p>

<pre>  &gt; sqitch config --user user.name 'Marge N. O’Vera'
  &gt; sqitch config --user user.email 'marge@example.com'
</pre>
<p>Have a look at <i>~/.sqitch/sqitch.conf</i> and you'll see this:</p>

<pre>  &gt; cat ~/.sqitch/sqitch.conf
  [user]
        name = Marge N. O’Vera
        email = marge@example.com
</pre>
<p>Which means that Sqitch will always properly identify us when planning and committing changes. Back to the repository. Have a look at the plan file, <i>sqitch.plan</i>:</p>

<pre>  &gt; cat sqitch.plan
  %syntax-version=1.0.0
  %project=flipr
  %uri=https://github.com/sqitchers/sqitch-oracle-intro/
</pre>
<p>Note that it has picked up on the name and URI of the app we're building. Sqitch uses this data to manage cross-project dependencies. The &quot;%syntax-version&quot; pragma is always set by Sqitch, so that it always knows how to parse the plan, even if the format changes in the future.</p>
<p>Let's commit these changes and start creating the database changes.</p>

<pre>  &gt; git add .
  &gt; git commit -am 'Initialize Sqitch configuration.'
  [main bd82f41] Initialize Sqitch configuration.
   2 files changed, 19 insertions(+)
   create mode 100644 sqitch.conf
   create mode 100644 sqitch.plan
</pre> <h2>Our First Change</h2>
<p>First, our project will need an Oracle user and accompanying schema. This creates a nice namespace for all of the objects that will be part of the flipr app. Run this command:</p>

<pre>  &gt; sqitch add appschema -n 'App user and schema for all flipr objects.'
  Created deploy/appschema.sql
  Created revert/appschema.sql
  Created verify/appschema.sql
  Added &quot;appschema&quot; to sqitch.plan
</pre>
<p>The &quot;add&quot; command adds a database change to the plan and writes deploy, revert, and verify scripts that represent the change. Now we edit these files. The &quot;deploy&quot; script's job is to create the user. So we add this to <i>deploy/appschema.sql</i>:</p>

<pre>  CREATE USER flipr IDENTIFIED BY whatever;
</pre>
<p>The &quot;revert&quot; script's job is to precisely revert the change to the deploy script, so we add this to <i>revert/appschema.sql</i>:</p>

<pre>  DROP USER flipr;
</pre>
<p>Now we can try deploying this change. Before going any further, unless you're using the Docker or VM environments described above, you might need to create the database &lt;https://docs.oracle.com/cd/B28359_01/server.111/b28310/create001.htm#ADMIN11068&gt; and configure the SID. Assuming you have an Oracle SID named &quot;FLIPR_TEST&quot; set up in your &quot;<i>TNSNAMES.ORA</i>|https://www.orafaq.com/wiki/Tnsnames.ora&quot; file, tell Sqitch where to send the change to a target specified as a database URI &lt;https://github.com/libwww-perl/uri-db/&gt;, such as</p>

<pre>  export SQITCH_TARGET=db:oracle://$username:$password@/flipr_test
</pre>
<p>With that URI set up, we can deploy:</p>

<pre>  &gt; sqitch deploy db:oracle://scott:tiger@/flipr_test
  Adding registry tables to db:oracle://scott:@/flipr_test
  Deploying changes to db:oracle://scott:@/flipr_test
    + appschema .. ok
</pre>
<p>First Sqitch created the registry tables used to track database changes. The structure and name of the registry varies between databases, but in Oracle they are simply stored in the current schema -- that is, the schema with the same name as the user you've connected as. In this example, that schema is &quot;scott&quot;. Ideally, only Sqitch data will be stored in this schema, so it probably makes the most sense to create a superuser named &quot;sqitch&quot; or something similar and use it to deploy changes.</p>
<p>If you'd like it to use a different database as the registry database, use &quot;sqitch engine add oracle $name&quot; to configure it (or via the &quot;target&quot; command; more below). This will be useful if you don't want to use the same registry database to manage multiple databases on the same server.</p>
<p>Next, Sqitch deploys changes to the target database, which we specified on the command-line. We only have one change so far; the &quot;+&quot; reinforces the idea that the change is being <i>added</i> to the database.</p>
<p>With this change deployed, if you connect to the database, you'll be able to see the schema:</p>

<pre>  &gt; echo &quot;SELECT username FROM all_users WHERE username = 'FLIPR';&quot; \
  | sqlplus -S scott/tiger@flipr_test
  USERNAME
  ------------------------------
  FLIPR
</pre> <h3>Trust, But Verify</h3>
<p>But that's too much work. Do you really want to do something like that after every deploy?</p>
<p>Here's where the &quot;verify&quot; script comes in. Its job is to test that the deploy did was it was supposed to. It should do so without regard to any data that might be in the database, and should throw an error if the deploy was not successful. In Oracle, the simplest way to do so for schema is probably to simply create an object in the schema. Put this SQL into <i>verify/appschema.sql</i>:</p>

<pre>  CREATE TABLE flipr.verify__ (id int);
  DROP   TABLE flipr.verify__;
</pre>
<p>In truth, you can use <i>any</i> query that generates an SQL error if the schema doesn't exist. This works because Sqitch configures SQL*Plus so that SQL errors cause it to exit with the error code (more on that below). Another handy way to do that is to divide by zero if an object doesn't exist. For example, to throw an error when the &quot;flipr&quot; schema does not exist, you could do something like this:</p>

<pre>  SELECT 1/COUNT(*) FROM sys.all_users WHERE username = 'FLIPR';
</pre>
<p>Either way, run the &quot;verify&quot; script with the &quot;verify&quot; command:</p>

<pre>  &gt; sqitch verify db:oracle://scott:tiger@/flipr_test
  Verifying db:oracle://scott:@/flipr_test
    * appschema .. ok
  Verify successful
</pre>
<p>Looks good! If you want to make sure that the verify script correctly dies if the schema doesn't exist, temporarily change the schema name in the script to something that doesn't exist, something like:</p>

<pre>  CREATE TABLE nonesuch.verify__ (id int);
</pre>
<p>Then &quot;verify&quot; again:</p>

<pre>  &gt; sqitch verify db:oracle://scott:tiger@/flipr_test
  Verifying db:oracle://scott:@/flipr_test
    * appschema .. CREATE TABLE nonesuch.verify__ (id int)
  *
  ERROR at line 1:
  ORA-01918: user 'NONESUCH' does not exist
  # Verify script &quot;verify/appschema.sql&quot; failed.
  not ok
  Verify Summary Report
  ---------------------
  Changes: 1
  Errors:  1
  Verify failed
</pre>
<p>It's even nice enough to tell us what the problem is. Or, for the divide-by-zero example, change the schema name:</p>

<pre>  SELECT 1/COUNT(*) FROM sys.all_users WHERE username = 'NONESUCH';
</pre>
<p>Then the verify will look something like:</p>

<pre>  &gt; sqitch verify db:oracle://scott:tiger@/flipr_test
  Verifying db:oracle://scott:@/flipr_test
    * appschema ..   SELECT 1/COUNT(*) FROM sys.all_users WHERE username = 'NONESUCH'
            *
  ERROR at line 1:
  ORA-01476: divisor is equal to zero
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

<pre>  &gt; sqitch status db:oracle://scott:tiger@/flipr_test
  # On database db:oracle://scott:@/flipr_test
  # Project:  flipr
  # Change:   c59e700589fc03568e8f35f592c0d9b7c638cbdd
  # Name:     appschema
  # Deployed: 2013-12-31 15:25:23 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Let's make sure that we can revert the change:</p>

<pre>  &gt; sqitch revert db:oracle://scott:tiger@/flipr_test 
  Revert all changes from db:oracle://scott:@/flipr_test? [Yes] 
    - appschema .. ok
</pre>
<p>The &quot;revert&quot; command first prompts to make sure that we really do want to revert. This is to prevent unnecessary accidents. You can pass the &quot;-y&quot; option to disable the prompt. Also, notice the &quot;-&quot; before the change name in the output, which reinforces that the change is being <i>removed</i> from the database. And now the schema should be gone:</p>

<pre>  &gt; echo &quot;SELECT username FROM all_users WHERE username = 'FLIPR';&quot; \
  | sqlplus -S scott/tiger@flipr_test
  no rows selected
</pre>
<p>And the status message should reflect as much:</p>

<pre>  &gt; sqitch status db:oracle://scott:tiger@/flipr_test
  # On database db:oracle://scott:@/flipr_test
  No changes deployed
</pre>
<p>Of course, since nothing is deployed, the &quot;verify&quot; command has nothing to verify:</p>

<pre>  &gt; sqitch verify db:oracle://scott:tiger@/flipr_test
  Verifying db:oracle://scott:@/flipr_test
  No changes deployed
</pre>
<p>However, we still have a record that the change happened, visible via the &quot;log&quot; command:</p>

<pre>  &gt; sqitch log db:oracle://scott:tiger@/flipr_test
  On database db:oracle://scott:@/flipr_test
  Revert c59e700589fc03568e8f35f592c0d9b7c638cbdd
  Name:      appschema
  Committer: Marge N. O’Vera &lt;marge@example.com&gt;
  Date:      2013-12-31 16:19:38 -0800
      App user and schema for all flipr objects.
  Deploy c59e700589fc03568e8f35f592c0d9b7c638cbdd
  Name:      appschema
  Committer: Marge N. O’Vera &lt;marge@example.com&gt;
  Date:      2013-12-31 15:25:23 -0800
      App user and schema for all flipr objects.
</pre>
<p>Note that the actions we took are shown in reverse chronological order, with the revert first and then the deploy.</p>
<p>Cool. Now let's commit it.</p>

<pre>  &gt; git add .
  &gt; git commit -m 'Add flipr schema.'
  [main e0e0b11] Add flipr schema.
   4 files changed, 11 insertions(+)
   create mode 100644 deploy/appschema.sql
   create mode 100644 revert/appschema.sql
   create mode 100644 verify/appschema.sql
</pre>
<p>And then deploy again. This time, let's use the &quot;--verify&quot; option, so that the &quot;verify&quot; script is applied when the change is deployed:</p>

<pre>  &gt; sqitch deploy --verify db:oracle://scott:tiger@/flipr_test
  Deploying changes to db:oracle://scott:@/flipr_test
    + appschema .. ok
</pre>
<p>And now the schema should be back:</p>

<pre>  &gt; echo &quot;SELECT username FROM all_users WHERE username = 'FLIPR';&quot; \
  | sqlplus -S scott/tiger@flipr_test
  USERNAME
  ------------------------------
  FLIPR
</pre>
<p>When we look at the status, the deployment will be there:</p>

<pre>  &gt; sqitch status db:oracle://scott:tiger@/flipr_test
  # On database db:oracle://scott:@/flipr_test
  # Project:  flipr
  # Change:   c59e700589fc03568e8f35f592c0d9b7c638cbdd
  # Name:     appschema
  # Deployed: 2013-12-31 16:22:01 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre> <h2>On Target</h2>
<p>I'm getting a little tired of always having to type &quot;db:oracle://scott:tiger@/flipr_test&quot;, aren't you? This database connection URI &lt;https://github.com/libwww-perl/uri-db/&gt; tells Sqitch how to connect to the deployment target, but we don't have to keep using the URI. We can name the target:</p>

<pre>  &gt; sqitch target add flipr_test db:oracle://scott:tiger@/flipr_test
</pre>
<p>The &quot;target&quot; command, inspired by &quot;git-remote&quot; &lt;https://git-scm.com/docs/git-remote&gt;, allows management of one or more named deployment targets. We've just added a target named &quot;flipr_test&quot;, which means we can use the string &quot;flipr_test&quot; for the target, rather than the URI. But since we're doing so much testing, we can also tell Sqitch to deploy to the &quot;flipr_test&quot; target by default:</p>

<pre>  &gt; sqitch engine add oracle flipr_test
</pre>
<p>Now we can omit the target argument altogether, unless we need to deploy to another database. Which we will, eventually, but at least our examples will be simpler from here on in, e.g.:</p>

<pre>  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   c59e700589fc03568e8f35f592c0d9b7c638cbdd
  # Name:     appschema
  # Deployed: 2013-12-31 16:22:01 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Yay, that allows things to be a little more concise. Let's also make sure that changes are verified after deploying them:</p>

<pre>  &gt; sqitch config --bool deploy.verify true
  &gt; sqitch config --bool rebase.verify true
</pre>
<p>We'll see the &quot;rebase&quot; command a bit later. In the meantime, let's commit the new configuration and make some more changes!</p>

<pre>  &gt; git commit -am 'Set default target and always verify.'
  [main c4a308a] Set default target and always verify.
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

<pre>  -- Deploy flipr:users to oracle
  -- requires: appschema
  CREATE TABLE flipr.users (
      nickname  VARCHAR2(512 CHAR) PRIMARY KEY,
      password  VARCHAR2(512 CHAR) NOT NULL,
      timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL
  );
</pre>
<p>A few things to notice here. On the second line, the dependence on the &quot;appschema&quot; change has been listed in a comment. This doesn't do anything, but the default Oracle &quot;deploy&quot; template lists it here for your reference while editing the file. Useful, right?</p>
<p>The table itself will been created in the &quot;flipr&quot; schema. This is why we need to require the &quot;appschema&quot; change.</p>
<p>Notice that we've done nothing about error handling. Sqitch needs SQL*Plus to return failure when a script experiences an error, so one might expect that each script would need to start with lines like these:</p>

<pre>  WHENEVER OSERROR EXIT 9
  WHENEVER SQLERROR EXIT SQL.SQLCODE
</pre>
<p>However, Sqitch always sets these error handling parameters before it executes your scripts, so you don't have to.</p>
<p>Now for the verify script. The simplest way to check that the table was created and has the expected columns without touching the data? Just select from the table with a false &quot;WHERE&quot; clause. Add this to <i>verify/users.sql</i>:</p>

<pre>  SELECT nickname, password, timestamp
    FROM flipr.users
   WHERE 0 = 1;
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

<pre>  &gt; echo &quot;DESCRIBE flipr.users;&quot; | sqlplus -S scott/tiger@flipr_test
   Name                                    Null?    Type
   ----------------------------------------- -------- ----------------------------
   NICKNAME                                NOT NULL VARCHAR2(512 CHAR)
   PASSWORD                                NOT NULL VARCHAR2(512 CHAR)
   TIMESTAMP                               NOT NULL TIMESTAMP(6) WITH TIME ZONE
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
  # Change:   6840dc13beb0cd716b8bd3979b03a259c1e94405
  # Name:     users
  # Deployed: 2013-12-31 16:32:31 -0800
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

<pre>  &gt; echo &quot;DESCRIBE flipr.users;&quot; | sqlplus -S scott/tiger@flipr_test
  ERROR:
  ORA-04043: object flipr.users does not exist
</pre>
<p>The &quot;status&quot; command politely informs us that we have undeployed changes:</p>

<pre>  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   c59e700589fc03568e8f35f592c0d9b7c638cbdd
  # Name:     appschema
  # Deployed: 2013-12-31 16:22:01 -0800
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
  [main 2506312] Add users table.
   4 files changed, 17 insertions(+)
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
  # Change:   6840dc13beb0cd716b8bd3979b03a259c1e94405
  # Name:     users
  # Deployed: 2013-12-31 16:34:28 -0800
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
  %uri=https://github.com/sqitchers/sqitch-oracle-intro/
  appschema 2013-12-31T22:34:42Z Marge N. O’Vera &lt;marge@example.com&gt; # App user and schema for all flipr objects.
  users [appschema] 2014-01-01T00:31:20Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates table to track our users.
  insert_user [users appschema] 2014-01-01T00:35:21Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to insert a user.
  change_pass [users appschema] 2014-01-01T00:35:28Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to change a user password.
</pre>
<p>Each change appears on a single line with the name of the change, a bracketed list of dependencies, a timestamp, the name and email address of the user who planned the change, and a note.</p>
<p>Let's write the code for the new changes. Here's what <i>deploy/insert_user.sql</i> should look like:</p>

<pre>  -- Deploy flipr:insert_user to oracle
  -- requires: users
  -- requires: appschema
  CREATE OR REPLACE PROCEDURE flipr.insert_user(
      nickname VARCHAR2,
      password VARCHAR2
  ) AS
  BEGIN
      INSERT INTO flipr.users VALUES(
          nickname,
          LOWER( RAWTOHEX( UTL_RAW.CAST_TO_RAW(
               sys.dbms_obfuscation_toolkit.md5(input_string =&gt; password)
          ) ) ),
          DEFAULT
      );
  END;
  /
  SHOW ERRORS;
  -- Drop and die on error.
  DECLARE
      l_err_count INTEGER;
  BEGIN
      SELECT COUNT(*)
        INTO l_err_count
        FROM all_errors
       WHERE owner = 'FLIPR'
         AND name  = 'INSERT_USER';
      IF l_err_count &gt; 0 THEN
          EXECUTE IMMEDIATE 'DROP PROCEDURE flipr.insert_user';
          raise_application_error(-20001, 'Errors in FLIPR.INSERT_USER');
      END IF;
  END;
  /
</pre>
<p>The &quot;DECLARE&quot; PL/SQL block is to catch compilation warnings, which are not normally fatal. It's admittedly a bit convoluted &lt;https://stackoverflow.com/a/16429231/79202&gt;, but ensures that errors propagate and a broken function get dropped.</p>
<p>Here's what <i>verify/insert_user.sql</i> might look like:</p>

<pre>  -- Verify flipr:insert_user on oracle
  DESCRIBE flipr.insert_user;
</pre>
<p>We simply take advantage of the fact that &quot;DESCRIBE&quot; throws an exception if the specified function does not exist.</p>
<p>And <i>revert/insert_user.sql</i> should look something like this:</p>

<pre>  -- Revert flipr:insert_user from oracle
  DROP PROCEDURE flipr.insert_user;
</pre>
<p>Now for &quot;change_pass&quot;; <i>deploy/change_pass.sql</i> might look like this:</p>

<pre>  -- Deploy flipr:change_pass to oracle
  -- requires: users
  -- requires: appschema
  CREATE OR REPLACE PROCEDURE flipr.change_pass(
      nick    VARCHAR2,
      oldpass VARCHAR2,
      newpass VARCHAR2
  ) IS
     flipr_auth_failed EXCEPTION;
  BEGIN
      UPDATE flipr.users
         SET password = LOWER( RAWTOHEX( UTL_RAW.CAST_TO_RAW(
                 sys.dbms_obfuscation_toolkit.md5(input_string =&gt; newpass)
             ) ) )
       WHERE nickname = nick
         AND password = LOWER( RAWTOHEX( UTL_RAW.CAST_TO_RAW(
                 sys.dbms_obfuscation_toolkit.md5(input_string =&gt; oldpass)
             ) ) );
       IF SQL%ROWCOUNT = 0 THEN RAISE flipr_auth_failed; END IF;
  END;
  /
  SHOW ERRORS;
  -- Drop and die on error.
  DECLARE
      l_err_count INTEGER;
  BEGIN
      SELECT COUNT(*)
        INTO l_err_count
        FROM all_errors
       WHERE owner = 'FLIPR'
         AND name  = 'CHANGE_PASS';
      IF l_err_count &gt; 0 THEN
          EXECUTE IMMEDIATE 'DROP PROCEDURE flipr.CHANGE_PASS';
          raise_application_error(-20001, 'Errors in FLIPR.CHANGE_PASS');
      END IF;
  END;
  /
</pre>
<p>We again need the &quot;DECLARE&quot; PL/SQL block to detect compilation warnings and make the script die. Use &quot;DESCRIBE&quot; in <i>verify/change_pass.sql</i> again:</p>

<pre>  -- Verify flipr:change_pass on oracle
  DESCRIBE flipr.change_pass;
</pre>
<p>And of course, its &quot;revert&quot; script, <i>revert/change_pass.sql</i>, should look something like:</p>

<pre>  -- Revert flipr:change_pass from oracle
  DROP PROCEDURE flipr.change_pass;
</pre>
<p>Try em out!</p>

<pre>  &gt; sqitch deploy
  Deploying changes to flipr_test
    + insert_user .. No errors.
  ok
    + change_pass .. No errors.
  ok
</pre>
<p>Looks good. The &quot;No errors&quot; notices come from the &quot;SHOW ERRORS&quot; SQL*Plus command. It's not very useful here, but very useful if there are compilation errors. If it bothers you, you can drop the &quot;SHOW ERRORS&quot; line and select the error for display in the &quot;DECLARE&quot; block, instead.</p>
<p>Now, do we have the functions? Of course we do, they were verified. Still, have a look:</p>

<pre>  &gt; echo &quot;DESCRIBE flipr.insert_user;\nDESCRIBE flipr.change_pass;&quot; \
  | sqlplus -S scott/tiger@flipr_test
  PROCEDURE flipr.insert_user
   Argument Name                        Type                    In/Out Default?
   ------------------------------ ----------------------- ------ --------
   NICKNAME                     VARCHAR2                IN
   PASSWORD                     VARCHAR2                IN
  PROCEDURE flipr.change_pass
   Argument Name                        Type                    In/Out Default?
   ------------------------------ ----------------------- ------ --------
   NICK                         VARCHAR2                IN
   OLDPASS                      VARCHAR2                IN
   NEWPASS                      VARCHAR2                IN
</pre>
<p>And what's the status?</p>

<pre>  &gt; sqitch status 
  # On database flipr_test
  # Project:  flipr
  # Change:   e1c9df6a95da835769eb560790588c16174f78df
  # Name:     change_pass
  # Deployed: 2013-12-31 16:37:22 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Looks good. Let's make sure revert works:</p>

<pre>  &gt; sqitch revert -y --to @HEAD^^
  Reverting changes to users from flipr_test
    - change_pass .. ok
    - insert_user .. ok
  &gt; echo &quot;DESCRIBE flipr.insert_user;\nDESCRIBE flipr.change_pass;&quot; \
  | sqlplus -S dwheeler/dwheeler@flipr_test
  ERROR:
  ORA-04043: object flipr.insert_user does not exist
  ERROR:
  ORA-04043: object flipr.change_pass does not exist
</pre>
<p>Note the use of &quot;@HEAD^^&quot; to specify that the revert be to two changes prior the last deployed change. Looks good. Let's do the commit and re-deploy dance:</p>

<pre>  &gt; git add .
  &gt; git commit -m 'Add `insert_user()` and `change_pass()`.'
  [main 6b6797e] Add `insert_user()` and `change_pass()`.
   7 files changed, 92 insertions(+)
   create mode 100644 deploy/change_pass.sql
   create mode 100644 deploy/insert_user.sql
   create mode 100644 revert/change_pass.sql
   create mode 100644 revert/insert_user.sql
   create mode 100644 verify/change_pass.sql
   create mode 100644 verify/insert_user.sql
 
  &gt; sqitch deploy
  Deploying changes to flipr_test
    + insert_user .. No errors.
  ok
    + change_pass .. No errors.
  ok
  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   e1c9df6a95da835769eb560790588c16174f78df
  # Name:     change_pass
  # Deployed: 2013-12-31 16:38:46 -0800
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
  [main eae5f71] Tag the database with v1.0.0-dev1.
   1 file changed, 1 insertion(+)
  &gt; git tag v1.0.0-dev1 -am 'Tag v1.0.0-dev1'
</pre>
<p>We can try deploying to make sure the tag gets picked up by deploying to a new database, like so (assuming you have an Oracle SID named &quot;flipr_dev&quot; that points to a different database):</p>

<pre>  &gt; sqitch deploy db:oracle://scott:tiger@/flipr_dev
  Adding registry tables to db:oracle://scott:@/flipr_dev
  Deploying changes to db:oracle://scott:@/flipr_dev
    + appschema ................. ok
    + users ..................... ok
    + insert_user ............... No errors.
  ok
    + change_pass @v1.0.0-dev1 .. No errors.
  ok
</pre>
<p>Great, all four changes were deployed and &quot;change_pass&quot; was tagged with &quot;@v1.0.0-dev1&quot;. Let's have a look at the status:</p>

<pre>  &gt; sqitch status db:oracle://scott:tiger@/flipr_dev
  # On database db:oracle://scott:tiger@/flipr_dev
  # Project:  flipr
  # Change:   e1c9df6a95da835769eb560790588c16174f78df
  # Name:     change_pass
  # Tag:      @v1.0.0-dev1
  # Deployed: 2013-12-31 16:40:02 -0800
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
<p>Now we can package the <i>bundle</i> directory and distribute it. When it gets installed somewhere, users can use Sqitch to deploy to the database. Let's try deploying it to yet another database (again, assuming you have a SID named &quot;flipr_prod&quot;:</p>

<pre>  &gt; cd bundle
  &gt; sqitch deploy db:oracle://scott:tiger@/flipr_prod
  Adding registry tables to db:oracle://scott:@/flipr_prod
  Deploying changes to flipr_prod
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

<pre>  -- Deploy flipr:flips to oracle
  -- requires: appschema
  -- requires: users
  CREATE TABLE flipr.flips (
      id        INTEGER             PRIMARY KEY,
      nickname  VARCHAR2(512 CHAR)  NOT NULL REFERENCES flipr.users(nickname),
      body      VARCHAR2(180 CHAR)  NOT NULL,
      timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL
  );
  CREATE SEQUENCE flipr.flip_id_seq START WITH 1 INCREMENT BY 1 NOCACHE;
  CREATE OR REPLACE TRIGGER flipr.flip_pk BEFORE INSERT ON flipr.flips
  FOR EACH ROW WHEN (NEW.id IS NULL)
  DECLARE
      v_id flipr.flips.id%TYPE;
  BEGIN
      SELECT flipr.flip_id_seq.nextval INTO v_id FROM DUAL;
      :new.id := v_id;
  END;
  /
</pre>
<p>Edit <i>verify/flips.sql</i>:</p>

<pre>  -- Verify flipr:flips on oracle
  DESCRIBE flipr.flips;
</pre>
<p>And edit <i>revert/flips.sql</i>:</p>

<pre>  -- Revert flipr:flips from oracle
  DROP TRIGGER  flipr.flip_pk;
  DROP SEQUENCE flipr.flip_id_seq;
  DROP TABLE    flipr.flips;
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
  # Change:   8e1573bb5ce5dfc239d5370c33d6e10820234aad
  # Name:     flips
  # Deployed: 2013-12-31 16:51:54 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  # Tag:
  #   @v1.0.0-dev1 - 2013-12-31 16:44:00 -0800 - Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Note the use of &quot;--show-tags&quot; to show all the deployed tags. Now make it so:</p>

<pre>  &gt; git add .
  &gt; git commit -am 'Add flips table.'
  [flips bbea131] Add flips table.
   4 files changed, 32 insertions(+)
   create mode 100644 deploy/flips.sql
   create mode 100644 revert/flips.sql
   create mode 100644 verify/flips.sql
</pre> <h2>Wash, Rinse, Repeat</h2>
<p>Now comes the time to add functions to manage flips. I'm sure you have things nailed down now. Go ahead and add &quot;insert_flip&quot; and &quot;delete_flip&quot; changes and commit them. The &quot;insert_flip&quot; deploy script might look something like:</p>

<pre>  -- Deploy flipr:insert_flip to oracle
  -- requires: flips
  -- requires: appschema
  CREATE OR REPLACE PROCEDURE flipr.insert_flip(
      nickname  VARCHAR2,
      body      VARCHAR2
  ) AS
  BEGIN
      INSERT INTO flipr.flips (nickname, body)
      VALUES (nickname, body);
  END;
  /
  SHOW ERRORS;
  -- Drop and die on error.
  DECLARE
      l_err_count INTEGER;
  BEGIN
      SELECT COUNT(*)
        INTO l_err_count
        FROM all_errors
       WHERE owner = 'FLIPR'
         AND name  = 'INSERT_FLIP';
      IF l_err_count &gt; 0 THEN
          EXECUTE IMMEDIATE 'DROP PROCEDURE flipr.insert_flip';
          raise_application_error(-20001, 'Errors in FLIPR.INSERT_FLIP');
      END IF;
  END;
  /
</pre>
<p>And the &quot;delete_flip&quot; deploy script might look something like:</p>

<pre>  -- Deploy flipr:delete_flip to oracle
  -- requires: flips
  -- requires: appschema
  CREATE OR REPLACE PROCEDURE flipr.delete_flip(
      flip_id INTEGER
  ) IS
      flipr_flip_delete_failed EXCEPTION;
  BEGIN
      DELETE FROM flipr.flips WHERE id = flip_id;
      IF SQL%ROWCOUNT = 0 THEN RAISE flipr_flip_delete_failed; END IF;
  END;
  /
  SHOW ERRORS;
  -- Drop and die on error.
  DECLARE
      l_err_count INTEGER;
  BEGIN
      SELECT COUNT(*)
        INTO l_err_count
        FROM all_errors
       WHERE owner = 'FLIPR'
         AND name  = 'DELETE_FLIP';
      IF l_err_count &gt; 0 THEN
          EXECUTE IMMEDIATE 'DROP PROCEDURE flipr.delete_flip';
          raise_application_error(-20001, 'Errors in FLIPR.DELETE_FLIP');
      END IF;
  END;
  /
</pre>
<p>The &quot;verify&quot; scripts are:</p>

<pre>  -- Verify flipr:insert_flip on oracle
  DESCRIBE flipr.insert_flip;
</pre>
<p>And:</p>

<pre>  -- Verify flipr:delete_flip on oracle
  DESCRIBE flipr.delete_flip;
</pre>
<p>The &quot;revert&quot; scripts are:</p>

<pre>  -- Revert flipr:insert_flip from oracle
  DROP PROCEDURE flipr.insert_flip;
</pre>
<p>And:</p>

<pre>  -- Revert flipr:delete_flip from oracle
  DROP PROCEDURE flipr.delete_flip;
</pre>
<p>Check the example git repository &lt;https://github.com/sqitchers/sqitch-oracle-intro&gt; for the complete details. Test &quot;deploy&quot; and &quot;revert&quot;, then commit it to the repository. The status should end up looking something like this:</p>

<pre>  &gt; sqitch status --show-tags
  # On database flipr_test
  # Project:  flipr
  # Change:   a47be5a474eaad1a28546666eadeb0eba3ac12dc
  # Name:     delete_flip
  # Deployed: 2013-12-31 16:54:31 -0800
  # By:       Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  # Tag:
  #   @v1.0.0-dev1 - 2013-12-31 16:44:00 -0800 - Marge N. O’Vera &lt;marge@example.com&gt;
  # 
  Nothing to deploy (up-to-date)
</pre>
<p>Good, we've finished this feature. Time to merge back into &quot;main&quot;.</p> <h3>Emergency</h3>
<p>Let's do it:</p>

<pre>  &gt; git checkout main
  Switched to branch 'main'
  &gt; git pull
  Updating eae5f71..a16f97c
  Fast-forward
   deploy/delete_list.sql | 35 +++++++++++++++++++++++++++++++++++
   deploy/insert_list.sql | 33 +++++++++++++++++++++++++++++++++
   deploy/lists.sql       | 10 ++++++++++
   revert/delete_list.sql |  3 +++
   revert/insert_list.sql |  3 +++
   revert/lists.sql       |  3 +++
   sqitch.plan            |  4 ++++
   verify/delete_list.sql |  3 +++
   verify/insert_list.sql |  3 +++
   verify/lists.sql       |  5 +++++
   10 files changed, 102 insertions(+)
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
  HEAD is now at a16f97c Merge branch 'lists'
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
  %uri=https://github.com/sqitchers/sqitch-oracle-intro/
  appschema 2013-12-31T22:34:42Z Marge N. O’Vera &lt;marge@example.com&gt; # App user and schema for all flipr objects.
  users [appschema] 2014-01-01T00:31:20Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates table to track our users.
  insert_user [users appschema] 2014-01-01T00:35:21Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to insert a user.
  change_pass [users appschema] 2014-01-01T00:35:28Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to change a user password.
  @v1.0.0-dev1 2014-01-01T00:39:35Z Marge N. O’Vera &lt;marge@example.com&gt; # Tag v1.0.0-dev1.
  lists [appschema users] 2014-01-01T00:43:46Z Marge N. O’Vera &lt;marge@example.com&gt; # Adds table for storing lists.
  insert_list [lists appschema] 2014-01-01T00:45:24Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to insert a list.
  delete_list [lists appschema] 2014-01-01T00:45:43Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to delete a list.
  flips [appschema users] 2014-01-01T00:51:15Z Marge N. O’Vera &lt;marge@example.com&gt; # Adds table for storing flips.
  insert_flip [flips appschema] 2014-01-01T00:53:00Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to insert a flip.
  delete_flip [flips appschema] 2014-01-01T00:53:16Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to delete a flip.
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
    + insert_user ............... No errors.
  ok
    + change_pass @v1.0.0-dev1 .. No errors.
  ok
    + lists ..................... ok
    + insert_list ............... No errors.
  ok
    + delete_list ............... No errors.
  ok
    + flips ..................... ok
    + insert_flip ............... No errors.
  ok
    + delete_flip ............... No errors.
  ok
</pre>
<p>Note the use of &quot;rebase&quot;, which combines a &quot;revert&quot; and a &quot;deploy&quot; into a single command. Handy, right? It correctly reverted our changes, and then deployed them all again in the proper order. So let's commit <i>.gitattributes</i>; seems worthwhile to keep that change:</p>

<pre>  &gt; git add .
  &gt; git commit -m 'Add `.gitattributes` with union merge for `sqitch.plan`.'
  [flips 383691f] Add `.gitattributes` with union merge for `sqitch.plan`.
   1 file changed, 1 insertion(+)
   create mode 100644 .gitattributes
</pre> <h3>Merges Mastered</h3>
<p>And now, finally, we can merge into &quot;main&quot;:</p>

<pre>  &gt; git checkout main
  Switched to branch 'main'
  &gt; git merge --no-ff flips -m &quot;Merge branch 'flips'&quot;
  Merge made by the 'recursive' strategy.
   .gitattributes         |  1 +
   deploy/delete_flip.sql | 32 ++++++++++++++++++++++++++++++++
   deploy/flips.sql       | 22 ++++++++++++++++++++++
   deploy/insert_flip.sql | 32 ++++++++++++++++++++++++++++++++
   revert/delete_flip.sql |  3 +++
   revert/flips.sql       |  5 +++++
   revert/insert_flip.sql |  3 +++
   sqitch.plan            |  3 +++
   verify/delete_flip.sql |  3 +++
   verify/flips.sql       |  3 +++
   verify/insert_flip.sql |  3 +++
   11 files changed, 110 insertions(+)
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
  %uri=https://github.com/sqitchers/sqitch-oracle-intro/
  appschema 2013-12-31T22:34:42Z Marge N. O’Vera &lt;marge@example.com&gt; # App user and schema for all flipr objects.
  users [appschema] 2014-01-01T00:31:20Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates table to track our users.
  insert_user [users appschema] 2014-01-01T00:35:21Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to insert a user.
  change_pass [users appschema] 2014-01-01T00:35:28Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to change a user password.
  @v1.0.0-dev1 2014-01-01T00:39:35Z Marge N. O’Vera &lt;marge@example.com&gt; # Tag v1.0.0-dev1.
  lists [appschema users] 2014-01-01T00:43:46Z Marge N. O’Vera &lt;marge@example.com&gt; # Adds table for storing lists.
  insert_list [lists appschema] 2014-01-01T00:45:24Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to insert a list.
  delete_list [lists appschema] 2014-01-01T00:45:43Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to delete a list.
  flips [appschema users] 2014-01-01T00:51:15Z Marge N. O’Vera &lt;marge@example.com&gt; # Adds table for storing flips.
  insert_flip [flips appschema] 2014-01-01T00:53:00Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to insert a flip.
  delete_flip [flips appschema] 2014-01-01T00:53:16Z Marge N. O’Vera &lt;marge@example.com&gt; # Creates a function to delete a flip.
</pre>
<p>Much much better, a nice clean main now. And because it is now identical to the &quot;flips&quot; branch, we can just carry on. Go ahead and tag it, bundle, and release:</p>

<pre>  &gt; sqitch tag v1.0.0-dev2 -n 'Tag v1.0.0-dev2.'
  Tagged &quot;delete_flip&quot; with @v1.0.0-dev2
  &gt; git commit -am 'Tag the database with v1.0.0-dev2.'
  [main 5427456] Tag the database with v1.0.0-dev2.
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

<pre>  &gt; echo &quot;
      DELETE FROM flipr.users;
      EXECUTE flipr.insert_user('foo', 's3cr3t');
      EXECUTE flipr.insert_user('bar', 's3cr3t');
      SELECT nickname, password FROM flipr.users;
  &quot; | sqlplus -S scott/tiger@flipr_test
  PL/SQL procedure successfully completed.
  PL/SQL procedure successfully completed.
  NICKNAME
  --------------------------------------------------------------------------------
  PASSWORD
  --------------------------------------------------------------------------------
  foo
  a4d80eac9ab26a4a2da04125bc2c096a
  bar
  a4d80eac9ab26a4a2da04125bc2c096a
</pre>
<p>If user &quot;foo&quot; ever got access to the database, she could quickly discover that user &quot;bar&quot; has the same password and thus be able to exploit the account. Not a great idea. So we need to modify the insert_user() and change_pass() functions to fix that. How?</p>
<p>We'll create a function that encrypts passwords using a cryptographic salt &lt;https://en.wikipedia.org/wiki/Salt_(cryptography)&gt;. This will allow the password hashes to be stored with random hashing. So we'll need to add the function. The deploy script should be:</p>

<pre>  -- Deploy flipr:crypt to oracle
  -- requires: appschema
  CREATE OR REPLACE FUNCTION flipr.crypt(
      password VARCHAR2,
      salt     VARCHAR2
  ) RETURN VARCHAR2 IS
      salted CHAR(10) := SUBSTR(salt, 0, 10);
  BEGIN
      RETURN salted || LOWER( RAWTOHEX( UTL_RAW.CAST_TO_RAW(
           sys.dbms_obfuscation_toolkit.md5(input_string =&gt; password || salted)
      ) ) );
  END;
  /
  SHOW ERRORS;
  -- Drop and die on error.
  DECLARE
      l_err_count INTEGER;
  BEGIN
      SELECT COUNT(*)
        INTO l_err_count
        FROM all_errors
       WHERE owner = 'FLIPR'
         AND name  = 'CRYPT';
      IF l_err_count &gt; 0 THEN
          EXECUTE IMMEDIATE 'DROP PROCEDURE flipr.crypt';
          raise_application_error(-20001, 'Errors in FLIPR.CRYPT');
      END IF;
  END;
  /
</pre>
<p>And the revert script should be:</p>

<pre>  -- Revert flipr:crypt. from oracle
  DROP FUNCTION flipr.crypt;
</pre>
<p>And, as usual, the verify script should just use &quot;DESCRIBE&quot;:</p>

<pre>  -- Verify flipr:crypt on oracle
  DESCRIBE flipr.crypt;
</pre>
<p>With that change in place and committed, we're ready to make use of the improved encryption. But how to deploy the changes to insert_user() and change_pass()?</p>
<p>Normally, modifying functions in database changes is a PITA &lt;https://www.urbandictionary.com/define.php?term=pita&gt;. You have to make changes like these:</p>
<dl> 
<dt>1.</dt> 
<dd>Copy <i>deploy/insert_user.sql</i> to <i>deploy/insert_user_crypt.sql</i>.</dd> 
<dt>2.</dt> 
<dd>Edit <i>deploy/insert_user_crypt.sql</i> to switch from &quot;sys.dbms_obfuscation_toolkit.md5()&quot; to &quot;flipr.crypt()&quot; and to add a dependency on the &quot;crypt&quot; change.</dd> 
<dt>3.</dt> 
<dd>Copy <i>deploy/insert_user.sql</i> to <i>revert/insert_user_crypt.sql</i>. Yes, copy the original change script to the new revert change.</dd> 
<dt>4.</dt> 
<dd>Copy <i>verify/insert_user.sql</i> to <i>verify/insert_user_crypt.sql</i>.</dd> 
<dt>5.</dt> 
<dd>Edit <i>verify/insert_user_crypt.sql</i> to test that the function now properly uses &quot;flipr.crypt()&quot;.</dd> 
<dt>6.</dt> 
<dd>Test the changes to make sure you can deploy and revert the &quot;insert_user_crypt&quot; change.</dd> 
<dt>7.</dt> 
<dd>Now do the same for the &quot;change_pass&quot; scripts.</dd>
</dl>
<p>But you can have Sqitch do it for you. The only requirement is that a tag appear between the two instances of a change we want to modify. In general, you're going to make a change like this after a release, which you've tagged anyway, right? Well we have, with &quot;@v1.0.0-dev2&quot; added in the previous section. With that, we can let Sqitch do most of the hard work for us, thanks to the &quot;rework&quot; command, which is similar to &quot;add&quot;, including support for the &quot;--requires&quot; option:</p>

<pre>  &gt; sqitch rework insert_user --requires crypt -n 'Change insert_user to use crypt.'
  Added &quot;insert_user [insert_user@v1.0.0-dev2 crypt]&quot; to sqitch.plan.
  Modify these files as appropriate:
    * deploy/insert_user.sql
    * revert/insert_user.sql
    * verify/insert_user.sql
</pre>
<p>Oh, so we can edit those files in place. Nice! How does Sqitch do it? Well, in point of fact, it has copied the files to stand in for the previous instance of the &quot;insert_user&quot; change, which we can see via &quot;git status&quot;:</p>

<pre>  &gt; git status
  # On branch main
  # Your branch is ahead of 'origin/main' by 2 commits.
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
<p>Fortunately, our function deploy scripts are already idempotent, thanks to the use of the &quot;OR REPLACE&quot; expression. No matter how many times a deployment script is run, the end result will be the same instance of the function, with no duplicates or errors.</p>
<p>As a result, there is no need to explicitly add changes. So go ahead. Modify the script to switch to crypt(). Make this change to <i>deploy/insert_user.sql</i>:</p>

<pre>  @@ -1,6 +1,7 @@
   -- Deploy flipr:insert_user to oracle
   -- requires: users
   -- requires: appschema
  +-- requires: crypt
 
   CREATE OR REPLACE PROCEDURE flipr.insert_user(
       nickname VARCHAR2,
  @@ -9,9 +10,7 @@ CREATE OR REPLACE PROCEDURE flipr.insert_user(
   BEGIN
       INSERT INTO flipr.users VALUES(
           nickname,
  -        LOWER( RAWTOHEX( UTL_RAW.CAST_TO_RAW(
  -             sys.dbms_obfuscation_toolkit.md5(input_string =&gt; password)
  -        ) ) ),
  +        flipr.crypt(password, DBMS_RANDOM.STRING('p', 10)),
           DEFAULT
       );
   END;
</pre>
<p>Go ahead and rework the &quot;change_pass&quot; change, too:</p>

<pre>  &gt; sqitch rework change_pass --requires crypt -n 'Change change_pass to use crypt.' 
  Added &quot;change_pass [change_pass@v1.0.0-dev2 crypt]&quot; to sqitch.plan.
  Modify these files as appropriate:
    * deploy/change_pass.sql
    * revert/change_pass.sql
    * verify/change_pass.sql
</pre>
<p>And make this change to <i>deploy/change_pass.sql</i>:</p>

<pre>  @@ -1,6 +1,7 @@
   -- Deploy flipr:change_pass to oracle
   -- requires: users
   -- requires: appschema
  +-- requires: crypt
 
   CREATE OR REPLACE PROCEDURE flipr.change_pass(
       nick    VARCHAR2,
  @@ -10,13 +11,9 @@ CREATE OR REPLACE PROCEDURE flipr.change_pass(
      flipr_auth_failed EXCEPTION;
   BEGIN
       UPDATE flipr.users
  -       SET password = LOWER( RAWTOHEX( UTL_RAW.CAST_TO_RAW(
  -               sys.dbms_obfuscation_toolkit.md5(input_string =&gt; newpass)
  -           ) ) )
  +       SET password = flipr.crypt(newpass, DBMS_RANDOM.STRING('p', 10))
        WHERE nickname = nick
  -       AND password = LOWER( RAWTOHEX( UTL_RAW.CAST_TO_RAW(
  -               sys.dbms_obfuscation_toolkit.md5(input_string =&gt; oldpass)
  -           ) ) );
  +       AND password = flipr.crypt(oldpass, password);
        IF SQL%ROWCOUNT = 0 THEN RAISE flipr_auth_failed; END IF;
   END;
   /
</pre>
<p>And then try a deployment:</p>

<pre>  &gt; sqitch deploy
  Deploying changes to flipr_test
    + insert_user .. No errors.
  ok
    + change_pass .. No errors.
  ok
</pre>
<p>So, are the changes deployed?</p>

<pre>  &gt; echo &quot;
      DELETE FROM flipr.users;
      EXECUTE flipr.insert_user('foo', 's3cr3t');
      EXECUTE flipr.insert_user('bar', 's3cr3t');
      SELECT nickname, password FROM flipr.users;
  &quot; | sqlplus -S scott/tiger@flipr_test
  PL/SQL procedure successfully completed.
  PL/SQL procedure successfully completed.
  NICKNAME
  --------------------------------------------------------------------------------
  PASSWORD
  --------------------------------------------------------------------------------
  foo
  cP?.eR!V[pf3d91ce9b7dcfe9260c6f4bb94ed0b22
  bar
  Z+l&quot;_W_JiSefb62b789c0ff114cddcccc69c422e78
</pre>
<p>Awesome, the stored passwords are different now. But can we revert, even though we haven't written any reversion scripts?</p>

<pre>  &gt; sqitch revert --to @HEAD^^ -y
  Reverting changes to crypt from flipr_test
    - change_pass .. No errors.
  ok
    - insert_user .. No errors.
  ok
</pre>
<p>Did that work, are the MD5 passwords back?</p>

<pre>  &gt; echo &quot;
      DELETE FROM flipr.users;
      EXECUTE flipr.insert_user('foo', 's3cr3t');
      EXECUTE flipr.insert_user('bar', 's3cr3t');
      SELECT nickname, password FROM flipr.users;
  &quot; | sqlplus -S scott/tiger@flipr_test
  PL/SQL procedure successfully completed.
  PL/SQL procedure successfully completed.
  NICKNAME
  --------------------------------------------------------------------------------
  PASSWORD
  --------------------------------------------------------------------------------
  foo
  a4d80eac9ab26a4a2da04125bc2c096a
  bar
  a4d80eac9ab26a4a2da04125bc2c096a
</pre>
<p>Yes, it works! Sqitch properly finds the original instances of these changes in the new script files that include tags.</p>
<p>But what about the verify script? How can we verify that the functions have been modified to use crypt()? I think the simplest thing to do is to examine the body of the function by querying the &quot;all_source&quot; &lt;https://docs.oracle.com/cd/B19306_01/server.102/b14237/statviews_2063.htm&gt; view. So the &quot;insert_user&quot; verify script looks like this:</p>

<pre>  -- Verify flipr:insert_user on oracle
  DESCRIBE flipr.insert_user;
  SELECT 1/COUNT(*)
    FROM all_source
   WHERE type = 'PROCEDURE'
     AND name = 'INSERT_USER'
     AND text LIKE '%flipr.crypt(password, DBMS_RANDOM.STRING(''p'', 10))%';
</pre>
<p>And the &quot;change_pass&quot; verify script looks like this:</p>

<pre>  -- Verify flipr:change_pass on oracle
  DESCRIBE flipr.change_pass;
  SELECT 1/COUNT(*)
    FROM all_source
   WHERE type = 'PROCEDURE'
     AND name = 'CHANGE_PASS'
     AND text LIKE '%password = flipr.crypt(newpass, DBMS_RANDOM.STRING(''p'', 10))%';
</pre>
<p>Make sure these pass by re-deploying:</p>

<pre>  &gt; sqitch deploy
  Deploying changes to flipr_test
    + insert_user .. No errors.
  ok
    + change_pass .. No errors.
  ok
</pre>
<p>Excellent. Let's go ahead and commit these changes:</p>

<pre>  &gt; git add .
  &gt; git commit -m 'Use crypt to encrypt passwords.'
  [main be46175] Use crypt to encrypt passwords.
   13 files changed, 181 insertions(+), 15 deletions(-)
   create mode 100644 deploy/change_pass@v1.0.0-dev2.sql
   create mode 100644 deploy/insert_user@v1.0.0-dev2.sql
   rewrite revert/change_pass.sql (98%)
   rename revert/{change_pass.sql =&gt; change_pass@v1.0.0-dev2.sql} (100%)
   rewrite revert/insert_user.sql (98%)
   rename revert/{insert_user.sql =&gt; insert_user@v1.0.0-dev2.sql} (100%)
   create mode 100644 verify/change_pass@v1.0.0-dev2.sql
   create mode 100644 verify/insert_user@v1.0.0-dev2.sql
  &gt; sqitch status
  # On database flipr_test
  # Project:  flipr
  # Change:   8367dc3bff7a563ec27f145421a1ffdf724cb6de
  # Name:     change_pass
  # Deployed: 2013-12-31 17:18:28 -0800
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
