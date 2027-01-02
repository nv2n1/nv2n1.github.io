---
title: "DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator(3)"
name: "dbix-class-deploymenthandler-deploymethod-sql-translator"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-deploymenthandler-deploymethod-sql-translator/"
description: "DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator – Manage your SQL and Perl migrations in nicely laid out directories"
---

<p>DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator – Manage your SQL and Perl migrations in nicely laid out directories</p> <h2>DESCRIPTION</h2>
<p>This class is the meat of DBIx::Class::DeploymentHandler. It takes care of generating serialized schemata as well as sql files to move from one version of a schema to the rest. One of the hallmark features of this class is that it allows for multiple sql files for deploy and upgrade, allowing developers to fine tune deployment. In addition it also allows for perl files to be run at any stage of the process.</p>
<p>For basic usage see DBIx::Class::DeploymentHandler::HandlesDeploy. What's documented here is extra fun stuff or private methods.</p> <h2>DIRECTORY LAYOUT</h2>
<p>Arguably this is the best feature of DBIx::Class::DeploymentHandler. It's spiritually based upon DBIx::Migration::Directories, but has a lot of extensions and modifications, so even if you are familiar with it, please read this. I feel like the best way to describe the layout is with the following example:</p>

<pre> $sql_migration_dir
 |- _source
 |  |- deploy
 |     |- 1
 |     |  `- 001-auto.yml
 |     |- 2
 |     |  `- 001-auto.yml
 |     `- 3
 |        `- 001-auto.yml
 |- SQLite
 |  |- downgrade
 |  |  `- 2-1
 |  |     `- 001-auto.sql
 |  |- deploy
 |  |  `- 1
 |  |     `- 001-auto.sql
 |  `- upgrade
 |     |- 1-2
 |     |  `- 001-auto.sql
 |     `- 2-3
 |        `- 001-auto.sql
 |- _common
 |  |- downgrade
 |  |  `- 2-1
 |  |     `- 002-remove-customers.pl
 |  `- upgrade
 |     `- 1-2
 |     |  `- 002-generate-customers.pl
 |     `- _any
 |        `- 999-bump-action.pl
 `- MySQL
    |- downgrade
    |  `- 2-1
    |     `- 001-auto.sql
    |- initialize
    |  `- 1
    |     |- 001-create_database.pl
    |     `- 002-create_users_and_permissions.pl
    |- deploy
    |  `- 1
    |     `- 001-auto.sql
    `- upgrade
       `- 1-2
          `- 001-auto.sql
</pre>
<p>So basically, the code</p>

<pre> $dm-&gt;deploy(1)
</pre>
<p>on an &quot;SQLite&quot; database that would simply run &quot;$sql_migration_dir/SQLite/deploy/1/001-auto.sql&quot;. Next,</p>

<pre> $dm-&gt;upgrade_single_step([1,2])
</pre>
<p>would run &quot;$sql_migration_dir/SQLite/upgrade/1-2/001-auto.sql&quot; followed by &quot;$sql_migration_dir/_common/upgrade/1-2/002-generate-customers.pl&quot;, and finally punctuated by &quot;$sql_migration_dir/_common/upgrade/_any/999-bump-action.pl&quot;.</p>
<p>&quot;.pl&quot; files don't have to be in the &quot;_common&quot; directory, but most of the time they should be, because perl scripts are generally database independent.</p>
<p>Note that unlike most steps in the process, &quot;initialize&quot; will not run SQL, as there may not even be an database at initialize time. It will run perl scripts just like the other steps in the process, but nothing is passed to them. Until people have used this more it will remain freeform, but a recommended use of initialize is to have it prompt for username and password, and then call the appropriate &quot;CREATE DATABASE&quot; commands etc.</p> <h3>Directory Specification</h3>
<p>The following subdirectories are recognized by this DeployMethod:</p>
<dl> 
<dt>&quot;_source&quot;</dt> 
<dd>This directory can contain the following directories:</dd>
</dl> <dl> 
<dt>&quot;deploy&quot;</dt> 
<dd>This directory merely contains directories named after schema versions, which in turn contain &quot;yaml&quot; files that are serialized versions of the schema at that version. These files are not for editing by hand.</dd>
</dl> 
<dl> 
<dt>&quot;_preprocess_schema&quot;</dt> 
<dd>This directory can contain the following directories:</dd>
</dl> <dl> 
<dt>&quot;downgrade&quot;</dt> 
<dd>This directory merely contains directories named after migrations, which are of the form &quot;$from_version-$to_version&quot;. Inside of these directories you may put Perl scripts which are to return a subref that takes the arguments &quot;$from_schema, $to_schema&quot;, which are SQL::Translator::Schema objects.</dd> 
<dt>&quot;upgrade&quot;</dt> 
<dd>This directory merely contains directories named after migrations, which are of the form &quot;$from_version-$to_version&quot;. Inside of these directories you may put Perl scripts which are to return a subref that takes the arguments &quot;$from_schema, $to_schema&quot;, which are SQL::Translator::Schema objects.</dd>
</dl> <p>A typical usage of &quot;_preprocess_schema&quot; is to define indices or other non-DBIC type metadata. Here is an example of how one might do that:</p>
<p>The following coderef could be placed in a file called <i>_preprocess_schema/1-2/001-add-user-index.pl</i></p>

<pre> sub {
    my ($from, $to) = @_;
    $to-&gt;get_table('Users')-&gt;add_index(
       name =&gt; 'idx_Users_name',
       fields =&gt; ['name'],
    )
 }
</pre>
<p>This would ensure that in version 2 of the schema the generated migrations include an index on &quot;Users.name&quot;. Frustratingly, due to the nature of SQL::Translator, you'll need to add this to each migration or it will detect that it was left out and kindly remove the index for you.</p>
<p>An alternative to the above, which is likely to be a lot less annoying, is to define such data in your schema directly, and only change it as you need to:</p>

<pre> package MyApp::Schema::Result::User;
 #[...]
 sub sqlt_deploy_hook ( $self, $sqlt_table ) {
    $sqlt_table-&gt;add_index(name =&gt; 'idx_Users_name', fields =&gt; [ 'name' ]);
 }
</pre> <dl> 
<dt>$storage_type</dt> 
<dd>This is a set of scripts that gets run depending on what your storage type is. If you are not sure what your storage type is, take a look at the producers listed for SQL::Translator. Also note, &quot;_common&quot; is a special case. &quot;_common&quot; will get merged into whatever other files you already have. This directory can contain the following directories itself:</dd>
</dl> <dl> 
<dt>&quot;initialize&quot;</dt> 
<dd>If you are using the &quot;initialize&quot; functionality, you should call <b>initialize()</b> before calling &quot;install&quot;. This has the same structure as the &quot;deploy&quot; subdirectory as well; that is, it has a directory for each schema version. Unlike &quot;deploy&quot;, &quot;upgrade&quot;, and &quot;downgrade&quot; though, it can only run &quot;.pl&quot; files, and the coderef in the perl files get no arguments passed to them.</dd> 
<dt>&quot;deploy&quot;</dt> 
<dd>Gets run when the schema is &quot;deploy&quot;ed. Structure is a directory per schema version, and then files are merged with &quot;_common&quot; and run in filename order. &quot;.sql&quot; files are merely run, as expected. &quot;.pl&quot; files are run according to &quot;PERL SCRIPTS&quot;.</dd> 
<dt>&quot;upgrade&quot;</dt> 
<dd>Gets run when the schema is &quot;upgrade&quot;d. Structure is a directory per upgrade step, (for example, &quot;1-2&quot; for upgrading from version 1 to version 2,) and then files are merged with &quot;_common&quot; and run in filename order. &quot;.sql&quot; files are merely run, as expected. &quot;.pl&quot; files are run according to &quot;PERL SCRIPTS&quot;.</dd> 
<dt>&quot;downgrade&quot;</dt> 
<dd>Gets run when the schema is &quot;downgrade&quot;d. Structure is a directory per downgrade step, (for example, &quot;2-1&quot; for downgrading from version 2 to version 1,) and then files are merged with &quot;_common&quot; and run in filename order. &quot;.sql&quot; files are merely run, as expected. &quot;.pl&quot; files are run according to &quot;PERL SCRIPTS&quot;.</dd>
</dl> 
<p>Note that there can be an &quot;_any&quot; in the place of any of the versions (like &quot;1-2&quot; or 1), which means those scripts will be run <b>every</b> time. So if you have an &quot;_any&quot; in &quot;_common/upgrade&quot;, that script will get run for every upgrade.</p> <h2>PERL SCRIPTS</h2>
<p>A perl script for this tool is very simple. It merely needs to contain an anonymous sub that takes a DBIx::Class::Schema and the version set as it's arguments.</p>
<p>A very basic perl script might look like:</p>

<pre> #!perl
 use strict;
 use warnings;
 use DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator::ScriptHelpers
    'schema_from_schema_loader';
 schema_from_schema_loader({ naming =&gt; 'v4' }, sub {
   my $schema = shift;
   # [1] for deploy, [1,2] for upgrade or downgrade, probably used with _any
   my $versions = shift;
   $schema-&gt;resultset('Users')-&gt;create({
     name =&gt; 'root',
     password =&gt; 'root',
   })
 })
</pre>
<p>Note that the above uses &quot;schema_from_schema_loader&quot; in DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator::ScriptHelpers. Using a raw coderef is strongly discouraged as it is likely to break as you modify your schema.</p> <h2>SEE ALSO</h2>
<p>This class is an implementation of DBIx::Class::DeploymentHandler::HandlesDeploy. Pretty much all the documentation is there.</p> <h2>ATTRIBUTES</h2> <h3>ignore_ddl</h3>
<p>This attribute will, when set to true (default is false), cause the DM to use SQL::Translator to use the &quot;_source&quot;'s serialized SQL::Translator::Schema instead of any pregenerated SQL. If you have a development server this is probably the best plan of action as you will not be putting as many generated files in your version control. Goes well with with &quot;databases&quot; of &quot;[]&quot;.</p> <h3>force_overwrite</h3>
<p>When this attribute is true generated files will be overwritten when the methods which create such files are run again. The default is false, in which case the program will die with a message saying which file needs to be deleted.</p> <h3>schema</h3>
<p>The DBIx::Class::Schema (<b>required</b>) that is used to talk to the database and generate the DDL.</p> <h3>storage</h3>
<p>The DBIx::Class::Storage that is <i>actually</i> used to talk to the database and generate the DDL. This is automatically created with &quot;_build_storage&quot;.</p> <h3>sql_translator_args</h3>
<p>The arguments that get passed to SQL::Translator when it's used.</p> <h3>script_directory</h3>
<p>The directory (default 'sql') that scripts are stored in</p> <h3>databases</h3>
<p>The types of databases (default &quot;[qw( MySQL SQLite PostgreSQL )]&quot;) to generate files for</p> <h3>txn_prep</h3>
<p>This attribute will, when set to false (default is true), cause the DM to <i>generate</i> SQL without enclosing &quot;BEGIN&quot; and &quot;COMMIT&quot; statements.</p>
<p>The (current) default behavior is to create DDLs wrapped in transactions and to remove anything that looks like a transaction from the generated DDLs later <i>when running the deployment</i>.</p>
<p>Since this default behavior is error prone it is strictly recommended to set the &quot;txn_prep&quot; attribute to false and remove all transaction statements from previously generated DDLs.</p> <h3>txn_wrap</h3>
<p>Set to true (which is the default) to wrap all upgrades and deploys in a single transaction. This option should be false if the DDL files contain transaction statements.</p>
<p>Keep in mind that not all DBMSes support transactions over DDL statements.</p> <h3>schema_version</h3>
<p>The version the schema on your harddrive is at. Defaults to &quot;$self-&gt;schema-&gt;schema_version&quot;.</p> <h3>version_source</h3>
<p>The source name used to register the version storage with &quot;schema&quot;. Defaults to &quot;__VERSION&quot;.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
