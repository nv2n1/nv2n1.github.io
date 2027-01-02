---
title: "DBIx::Class::Schema::Versioned(3)"
name: "dbix-class-schema-versioned"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-versioned/"
description: "DBIx::Class::Schema::Versioned – DBIx::Class::Schema plugin for Schema upgrades"
---

<p>DBIx::Class::Schema::Versioned – DBIx::Class::Schema plugin for Schema upgrades</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Schema;
  use base qw/DBIx::Class::Schema/;
  our $VERSION = 0.001;
  # load MyApp::Schema::CD, MyApp::Schema::Book, MyApp::Schema::DVD
  __PACKAGE__-&gt;load_classes(qw/CD Book DVD/);
  __PACKAGE__-&gt;load_components(qw/Schema::Versioned/);
  __PACKAGE__-&gt;upgrade_directory('/path/to/upgrades/');</code></pre><h2>DESCRIPTION</h2>
<p>This module provides methods to apply DDL changes to your database using SQL diff files. Normally these diff files would be created using &quot;create_ddl_dir&quot; in DBIx::Class::Schema.</p>
<p>A table called <i>dbix_class_schema_versions</i> is created and maintained by the module. This is used to determine which version your database is currently at. Similarly the $VERSION in your DBIC schema class is used to determine the current DBIC schema version.</p>
<p>The upgrade is initiated manually by calling &quot;upgrade&quot; on your schema object, this will attempt to upgrade the database from its current version to the current schema version using a diff from your <i>upgrade_directory</i>. If a suitable diff is not found then no upgrade is possible.</p> <h2>SEE ALSO</h2>
<p>DBIx::Class::DeploymentHandler is a much more powerful alternative to this module. Examples of things it can do that this module cannot do include</p>
<ul> <li>Downgrades in addition to upgrades</li> <li>Multiple sql files per upgrade/downgrade/install</li> <li>Perl scripts allowed for upgrade/downgrade/install</li> <li>Just one set of files needed for upgrade, unlike this module where one might need to generate &quot;factorial(scalar @versions)&quot;</li>
</ul> <h2>GETTING STARTED</h2>
<p>Firstly you need to setup your schema class as per the &quot;SYNOPSIS&quot;, make sure you have specified an upgrade_directory and an initial $VERSION.</p>
<p>Then you'll need two scripts, one to create DDL files and diffs and another to perform upgrades. Your creation script might look like a bit like this:</p>

<pre>  use strict;
  use Pod::Usage;
  use Getopt::Long;
  use MyApp::Schema;
  my ( $preversion, $help );
  GetOptions(
    'p|preversion:s'  =&gt; \$preversion,
  ) or die pod2usage;
  my $schema = MyApp::Schema-&gt;connect(
    $dsn,
    $user,
    $password,
  );
  my $sql_dir = './sql';
  my $version = $schema-&gt;schema_version();
  $schema-&gt;create_ddl_dir( 'MySQL', $version, $sql_dir, $preversion );
</pre>
<p>Then your upgrade script might look like so:</p>

<pre>  use strict;
  use MyApp::Schema;
  my $schema = MyApp::Schema-&gt;connect(
    $dsn,
    $user,
    $password,
  );
  if (!$schema-&gt;get_db_version()) {
    # schema is unversioned
    $schema-&gt;deploy();
  } else {
    $schema-&gt;upgrade();
  }
</pre>
<p>The script above assumes that if the database is unversioned then it is empty and we can safely deploy the DDL to it. However things are not always so simple.</p>
<p>if you want to initialise a pre-existing database where the DDL is not the same as the DDL for your current schema version then you will need a diff which converts the database's DDL to the current DDL. The best way to do this is to get a dump of the database schema (without data) and save that in your SQL directory as version 0.000 (the filename must be as with &quot;ddl_filename&quot; in DBIx::Class::Schema) then create a diff using your create DDL script given above from version 0.000 to the current version. Then hand check and if necessary edit the resulting diff to ensure that it will apply. Once you have done all that you can do this:</p>

<pre>  if (!$schema-&gt;get_db_version()) {
    # schema is unversioned
    $schema-&gt;install(&quot;0.000&quot;);
  }
  # this will now apply the 0.000 to current version diff
  $schema-&gt;upgrade();
</pre>
<p>In the case of an unversioned database the above code will create the dbix_class_schema_versions table and write version 0.000 to it, then upgrade will then apply the diff we talked about creating in the previous paragraph and then you're good to go.</p> <h2>METHODS</h2> <h3>upgrade_directory</h3>
<p>Use this to set the directory your upgrade files are stored in.</p> <h3>backup_directory</h3>
<p>Use this to set the directory you want your backups stored in (note that backups are disabled by default).</p> <h3>install</h3>
<dl> 
<dt>Arguments: $db_version</dt> 

</dl>
<p>Call this to initialise a previously unversioned database. The table 'dbix_class_schema_versions' will be created which will be used to store the database version.</p>
<p>Takes one argument which should be the version that the database is currently at. Defaults to the return value of &quot;schema_version&quot;.</p>
<p>See &quot;GETTING STARTED&quot; for more details.</p> <h3>deploy</h3>
<p>Same as &quot;deploy&quot; in DBIx::Class::Schema but also calls &quot;install&quot;.</p> <h3>create_upgrade_path</h3>
<dl> 
<dt>Arguments: { upgrade_file =&gt; $file }</dt> 

</dl>
<p>Virtual method that should be overridden to create an upgrade file. This is useful in the case of upgrading across multiple versions to concatenate several files to create one upgrade file.</p>
<p>You'll probably want the db_version retrieved via $self-&gt;get_db_version and the schema_version which is retrieved via $self-&gt;schema_version</p> <h3>ordered_schema_versions</h3>
<dl> 
<dt>Return Value: a list of version numbers, ordered from lowest to highest</dt> 

</dl>
<p>Virtual method that should be overridden to return an ordered list of schema versions. This is then used to produce a set of steps to upgrade through to achieve the required schema version.</p>
<p>You may want the db_version retrieved via $self-&gt;get_db_version and the schema_version which is retrieved via $self-&gt;schema_version</p> <h3>upgrade</h3>
<p>Call this to attempt to upgrade your database from the version it is at to the version this DBIC schema is at. If they are the same it does nothing.</p>
<p>It will call &quot;ordered_schema_versions&quot; to retrieve an ordered list of schema versions (if ordered_schema_versions returns nothing then it is assumed you can do the upgrade as a single step). It then iterates through the list of versions between the current db version and the schema version applying one update at a time until all relevant updates are applied.</p>
<p>The individual update steps are performed by using &quot;upgrade_single_step&quot;, which will apply the update and also update the dbix_class_schema_versions table.</p> <h3>upgrade_single_step</h3>
<dl> 
<dt>Arguments: db_version - the version currently within the db</dt> 
 
<dt>Arguments: target_version - the version to upgrade to</dt> 

</dl>
<p>Call this to attempt to upgrade your database from the <i>db_version</i> to the <i>target_version</i>. If they are the same it does nothing.</p>
<p>It requires an SQL diff file to exist in your <i>upgrade_directory</i>, normally you will have created this using &quot;create_ddl_dir&quot; in DBIx::Class::Schema.</p>
<p>If successful the dbix_class_schema_versions table is updated with the <i>target_version</i>.</p>
<p>This method may be called repeatedly by the upgrade method to upgrade through a series of updates.</p> <h3>do_upgrade</h3>
<p>This is an overwritable method used to run your upgrade. The freeform method allows you to run your upgrade any way you please, you can call &quot;run_upgrade&quot; any number of times to run the actual SQL commands, and in between you can sandwich your data upgrading. For example, first run all the <b>CREATE</b> commands, then migrate your data from old to new tables/formats, then issue the DROP commands when you are finished. Will run the whole file as it is by default.</p> <h3>run_upgrade</h3>
<pre> $self-&gt;run_upgrade(qr/create/i);
</pre>
<p>Runs a set of SQL statements matching a passed in regular expression. The idea is that this method can be called any number of times from your &quot;do_upgrade&quot; method, running whichever commands you specify via the regex in the parameter. Probably won't work unless called from the overridable do_upgrade method.</p> <h3>apply_statement</h3>
<p>Takes an SQL statement and runs it. Override this if you want to handle errors differently.</p> <h3>get_db_version</h3>
<p>Returns the version that your database is currently at. This is determined by the values in the dbix_class_schema_versions table that &quot;upgrade&quot; and &quot;install&quot; write to.</p> <h3>schema_version</h3>
<p>Returns the current schema class' $VERSION</p> <h3>backup</h3>
<p>This is an overwritable method which is called just before the upgrade, to allow you to make a backup of the database. Per default this method attempts to call &quot;$self-&gt;storage-&gt;backup&quot;, to run the standard backup on each database type.</p>
<p>This method should return the name of the backup file, if appropriate..</p>
<p>This method is disabled by default. Set $schema-&gt;<b>do_backup</b>(1) to enable it.</p> <h3>connection</h3>
<p>Overloaded method. This checks the DBIC schema version against the DB version and warns if they are not the same or if the DB is unversioned. It also provides compatibility between the old versions table (SchemaVersions) and the new one (dbix_class_schema_versions).</p>
<p>To avoid the checks on connect, set the environment var DBIC_NO_VERSION_CHECK or alternatively you can set the ignore_version attr in the forth argument like so:</p>

<pre>  my $schema = MyApp::Schema-&gt;connect(
    $dsn,
    $user,
    $password,
    { ignore_version =&gt; 1 },
  );
</pre> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
