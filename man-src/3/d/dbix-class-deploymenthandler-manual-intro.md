---
title: "DBIx::Class::DeploymentHandler::Manual::Intro(3)"
name: "dbix-class-deploymenthandler-manual-intro"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-deploymenthandler-manual-intro/"
description: "DBIx::Class::DeploymentHandler::Manual::Intro – Introduction to DBIx::Class::DeploymentHandler"
---

<p>DBIx::Class::DeploymentHandler::Manual::Intro – Introduction to DBIx::Class::DeploymentHandler</p> <h2>Why is DBIx::Class::DeploymentHandler worth using?</h2>
<p>The most obvious reasons for using DBIx::Class::DeploymentHandler are that it can run multiple SQL scripts as well as Perl scripts, unlike DBIx::Class::Schema::Versioned, which only allows for a single SQL script. It is also extremely extensible, and is an opportunity for a break from backwards compatibility, so some regrettable decisions are avoided.</p> <h2>Sample database</h2>
<p>Follow DBIx::Class::Manual::Intro except for the parts setting up the database. After you are done, You should have the following files.</p>

<pre> MyDatabase/
 |-- Main
 |   |-- Result
 |   |   |-- Artist.pm
 |   |   |-- Cd.pm
 |   |   `-- Track.pm
 |   `-- ResultSet
 `-- Main.pm
</pre>
<p>Add a line like the following in your MyDatabase::Main file:</p>

<pre> our $VERSION = 1;
</pre>
<p>or if you are using a newer Perl you can use the prettier syntax:</p>

<pre> package MyDatabase::Main 1;
</pre>
<p>By default DBIx::Class::DeploymentHandler only uses integers for versions, this makes versioning much simpler for figuring out what version is next (or previous.) However, if you are using decimal numbers for versioning, you will need to create a separate DeploymentHandler class, as per DBIx::Class::DeploymentHandler::Cookbook::CustomResultSource, and set the VersionHandler class_name from Monotonic to ExplicitVersions or DatabaseToSchemaVersions, as these handle version numbers as strings instead of integers.</p> <h2>install.pl</h2>
<p>Our first script, &quot;install.pl&quot; reads our schema file and creates the tables in the database.</p>

<pre> #!/usr/bin/env perl
 use strict;
 use warnings;
 use aliased 'DBIx::Class::DeploymentHandler' =&gt; 'DH';
 use Getopt::Long;
 use FindBin;
 use lib &quot;$FindBin::Bin/../lib&quot;;
 use MyDatabase::Main;
 my $force_overwrite = 0;
 unless ( GetOptions( 'force_overwrite!' =&gt; \$force_overwrite ) ) {
     die &quot;Invalid options&quot;;
 }
 my $schema = MyDatabase::Main-&gt;connect('dbi:SQLite:mydb.db');
 my $dh = DH-&gt;new(
     {
         schema              =&gt; $schema,
         script_directory    =&gt; &quot;$FindBin::Bin/../dbicdh&quot;,
         databases           =&gt; 'SQLite',
         sql_translator_args =&gt; { add_drop_table =&gt; 0 },
         force_overwrite     =&gt; $force_overwrite,
     }
 );
 $dh-&gt;prepare_install;
 $dh-&gt;install;
</pre> <h3>dbicdh - Our migration scripts</h3>
<p>Running &quot;install.pl&quot; should create the following:</p>

<pre> dbicdh/
 |-- SQLite
 |   `-- deploy
 |       `-- 1
 |           `-- 001-auto.sql
 `-- _source
     `-- deploy
         `-- 1
             `-- 001-auto.yml
</pre>
<p>You may wish to turn on debug logging before running this script by setting the environment variable &quot;DBICDH_TRACE&quot; to 1.</p>
<p><i>001-auto.sql</i></p>
<p>DBIx::Class::DeploymentHandler automatically generates SQL from our schema that is suitable for SQLite</p>
<p><i>001-auto.yml</i></p>
<p>This contains all of the raw information about our schema that is then translated into the sql.</p>
<p><i>Population</i></p>
<p>To truly take advantage of all DBIx::Class::DeploymentHandler offers, you should probably be using it for population. To do that all you need to do is create a file called &quot;dbicdh/_common/deploy/1/create_artists.pl&quot;:</p>

<pre>  sub {
     my $schema = shift;
     $schema-&gt;resultset('Artist')-&gt;populate([
        ['artistid', 'name'],
        [1,          'Marillion'],
        [2,          'The Moutain Goats'],
        [3,          'Ladyhawke'],
     ]);
  };
</pre> <h2>Upgrading</h2>
<p>Add a line to MyDatabase/Main/Result/Cd.pm below</p>

<pre> __PACKAGE__-&gt;add_columns(qw/ cdid artist title /);
</pre>
<p>with</p>

<pre> __PACKAGE__-&gt;add_column(isbn =&gt; { is_nullable =&gt; 1 });
</pre>
<p>Aside: It must be nullable or have a default - otherwise the upgrade will fail for logical reasons. To be clear, if you add a column to a database and it is not nullable and has no default, what will the existing rows contain for that column?</p>
<p>Now you need to modify the schema version in your MyDatabase::Main file to tell DBIx::Class::DeploymentHandler the new schema version number. You will want to remember the earlier advice about integer version numbers.</p>

<pre> our $VERSION = 2;
</pre>
<p>So here is our next script, &quot;upgrade.pl&quot;:</p>

<pre> #!/usr/bin/env perl
 use strict;
 use warnings;
 use aliased 'DBIx::Class::DeploymentHandler' =&gt; 'DH';
 use FindBin;
 use lib &quot;$FindBin::Bin/../lib&quot;;
 use MyDatabase::Main;
 my $schema = MyDatabase::Main-&gt;connect('dbi:SQLite:mydb');
 my $dh = DH-&gt;new({
    schema              =&gt; $schema,
    script_directory    =&gt; &quot;$FindBin::Bin/../dbicdh&quot;,
    databases           =&gt; 'SQLite',
    sql_translator_args =&gt; { add_drop_table =&gt; 0 },
 });
 $dh-&gt;prepare_deploy;
 $dh-&gt;prepare_upgrade({ from_version =&gt; 1, to_version =&gt; 2});
 $dh-&gt;upgrade;
</pre>
<p>Our script directory now looks like:</p>

<pre>  dbicdh/
  |-- SQLite
  |   |-- deploy
  |   |   |-- 1
  |   |   |   `-- 001-auto.sql
  |   |   `-- 2
  |   |       `-- 001-auto.sql
  |   `-- upgrade
  |       `-- 1-2
  |           `-- 001-auto.sql
  `-- _source
      `-- deploy
          |-- 1
          |   `-- 001-auto.yml
          `-- 2
              `-- 001-auto.yml
</pre>
<p>The new &quot;deploy/001-auto.sql&quot; and &quot;deploy/001-auto.yml&quot; files are the state of the db as at that version. The &quot;upgrade/1-2/001-auto.sql&quot; file is the most interesting one; it is what gets your database from version 1 to 2.</p>
<p>And again, you can create a Perl file like we did previously with the deploy stage.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
