---
title: "DBIx::Class::DeploymentHandler::Manual::CatalystIntro(3)"
name: "dbix-class-deploymenthandler-manual-catalystintro"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-deploymenthandler-manual-catalystintro/"
description: "DBIx::Class::DeploymentHandler::Manual::CatalystIntro – Introduction to using DBIx::Class::DeploymentHandler with a new Catalyst Project"
---

<p>DBIx::Class::DeploymentHandler::Manual::CatalystIntro – Introduction to using DBIx::Class::DeploymentHandler with a new Catalyst Project</p> <h2>Background</h2>
<p>This introduction will use PostgreSQL and Catalyst. Background information on using PostgreSQL with Catalyst can be found at Catalyst::Manual::Tutorial::10_Appendices. This guide will assume that you have some understanding of Catalyst. Please go through the Catalyst tutorials first if you have not yet done so.</p> <h2>Database Setup</h2>
<p>Start by creating a user &quot;catalyst&quot;, with password &quot;catalyst&quot;</p>

<pre> $ sudo -u postgres createuser -P catalyst
 Enter password for new role: &lt;catalyst&gt;
 Enter it again: &lt;catalyst&gt;
 Shall the new role be a superuser? (y/n) n
 Shall the new role be allowed to create databases? (y/n) n
 Shall the new role be allowed to create more new roles? (y/n) n
</pre>
<p>Then create a new database called &quot;deploymentintro&quot;</p>

<pre> sudo -u postgres createdb -O catalyst deploymentintro
</pre> <h2>Create the project</h2>
<pre> $ catalyst.pl DeploymentIntro
 $ cd DeploymentIntro
 $ perl Makefile.PL
</pre> <h2>Create the Schema</h2>
<pre> $ script/deploymentintro_create.pl model DB DBIC::Schema DeploymentIntro::Schema \
     create=static 'dbi:Pg:dbname=deploymentintro' 'catalyst' 'catalyst' '{ AutoCommit =&gt; 1 }'
 $ mkdir -p lib/Schema/Result
</pre>
<p>Remove the following from &quot;lib/DeploymentIntro/Model/DB.pm&quot;:</p>

<pre> connect_info =&gt; {
   dsn =&gt; 'dbi:Pg:dbname=deploymentintro',
   user =&gt; 'catalyst',
   password =&gt; 'catalyst',
   AutoCommit =&gt; q{1},
 }
</pre>
<p>Remove &quot;deploymentintro.conf&quot; and create a new file called &quot;deploymentintro_local.pl&quot; with the following:</p>

<pre>    {
        name =&gt; &quot;DeploymentIntro&quot;,
        &quot;Model::DB&quot; =&gt; {
            schema_class =&gt; 'DeploymentIntro::Schema',
            connect_info =&gt; {
                dsn        =&gt; 'dbi:Pg:dbname=deploymentintro',
                user       =&gt; 'catalyst',
                password   =&gt; 'catalyst',
                AutoCommit =&gt; 1,
            }
        }
    }
</pre>
<p>Copy the following program into scripts, under the name &quot;deploymentintro_dbicdh.pl&quot;</p>

<pre> #!/usr/bin/env perl
 use strict;
 use warnings;
 use feature &quot;:5.10&quot;;
 use aliased 'DBIx::Class::DeploymentHandler' =&gt; 'DH';
 use FindBin;
 use lib &quot;$FindBin::Bin/../lib&quot;;
 use DeploymentIntro::Schema;
 use Config::JFDI;
 my $config = Config::JFDI-&gt;new( name =&gt; 'DeploymentIntro' );
 my $config_hash  = $config-&gt;get;
 my $connect_info = $config_hash-&gt;{&quot;Model::DB&quot;}{&quot;connect_info&quot;};
 my $schema       = DeploymentIntro::Schema-&gt;connect($connect_info);
 my $dh = DH-&gt;new({
   schema           =&gt; $schema,
   script_directory =&gt; &quot;$FindBin::Bin/../dbicdh&quot;,
   databases        =&gt; 'PostgreSQL',
 });
 sub install {
   $dh-&gt;prepare_install;
   $dh-&gt;install;
 }
 sub upgrade {
   die &quot;Please update the version in Schema.pm&quot;
     if ( $dh-&gt;version_storage-&gt;version_rs-&gt;search({version =&gt; $dh-&gt;schema_version})-&gt;count );
   die &quot;We only support positive integers for versions around these parts.&quot;
     unless $dh-&gt;schema_version =~ /^\d+$/;
   $dh-&gt;prepare_deploy;
   $dh-&gt;prepare_upgrade;
   $dh-&gt;upgrade;
 }
 sub current_version {
   say $dh-&gt;database_version;
 }
 sub help {
 say &lt;&lt;'OUT';
 usage:
   install
   upgrade
   current-version
 OUT
 }
 help unless $ARGV[0];
 given ( $ARGV[0] ) {
     when ('install')         { install()         }
     when ('upgrade')         { upgrade()         }
     when ('current-version') { current_version() }
 }
</pre>
<p>Copy the following files into &quot;lib/DeploymentIntro/Schema/Result&quot;:</p>
<p>&quot;Cd.pm&quot;</p>

<pre> package DeploymentIntro::Schema::Result::Cd;
 use strict;
 use warnings;
 use parent 'DBIx::Class::Core';
 __PACKAGE__-&gt;load_components(qw(InflateColumn::DateTime));
 __PACKAGE__-&gt;table('cd');
 __PACKAGE__-&gt;add_columns(
   id =&gt; {
     data_type =&gt; 'integer',
     is_auto_increment =&gt; 1,
   },
   artist_id =&gt; {
     data_type =&gt; 'integer'
   },
   title =&gt; {
     data_type =&gt; 'text'
   },
 );
 __PACKAGE__-&gt;set_primary_key('id');
 __PACKAGE__-&gt;belongs_to(
   artist =&gt; 'DeploymentIntro::Schema::Result::Artist', 'artist_id' );
 __PACKAGE__-&gt;has_many(
   tracks =&gt; 'DeploymentIntro::Schema::Result::Track', 'cd_id' );
 1;
</pre>
<p>&quot;Artist.pm&quot;</p>

<pre> package DeploymentIntro::Schema::Result::Artist;
 use strict;
 use warnings;
 use parent 'DBIx::Class::Core';
 __PACKAGE__-&gt;table('artist');
 __PACKAGE__-&gt;add_columns(
   id =&gt; {
     data_type =&gt; 'integer',
     is_auto_increment =&gt; 1,
   },
   name =&gt; {
     data_type =&gt; 'text'
   },
 );
 __PACKAGE__-&gt;set_primary_key('id');
 __PACKAGE__-&gt;has_many(
   cds =&gt; 'DeploymentIntro::Schema::Result::Cd', 'artist_id' );
 1;
</pre>
<p>&quot;Track.pm&quot;</p>

<pre> package DeploymentIntro::Schema::Result::Track;
 use strict;
 use warnings;
 use parent 'DBIx::Class::Core';
 __PACKAGE__-&gt;table('track');
 __PACKAGE__-&gt;add_columns(
   id =&gt; {
     data_type =&gt; 'integer',
     is_auto_increment =&gt; 1,
   },
   cd_id =&gt; {
     data_type =&gt; 'integer',
   },
   title =&gt; {
     data_type =&gt; 'text',
   }
 );
 __PACKAGE__-&gt;set_primary_key('id');
 __PACKAGE__-&gt;belongs_to(
   cd =&gt; 'DeploymentIntro::Schema::Result::Cd', 'cd_id' );
 1;
</pre>
<p>And then edit &quot;lib/DeploymentIntro/Schema.pm&quot; and add the following above the 1 at the bottom</p>

<pre> our $VERSION = 1;
</pre>
<p>Now it is just a matter of running</p>

<pre> ./script/deploymentintro_dbicdh.pl install
</pre> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
