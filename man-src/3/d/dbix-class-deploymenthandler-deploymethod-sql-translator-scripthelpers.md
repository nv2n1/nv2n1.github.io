---
title: "DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator::ScriptHelpers(3)"
name: "dbix-class-deploymenthandler-deploymethod-sql-translator-scripthelpers"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-deploymenthandler-deploymethod-sql-translator-scripthelpers/"
description: "DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator::ScriptHelpers – CodeRef Transforms for common use-cases in DBICDH Migrations"
---

<p>DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator::ScriptHelpers – CodeRef Transforms for common use-cases in DBICDH Migrations</p> <h2>SYNOPSIS</h2>
<pre><code> use DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator::ScriptHelpers
   'schema_from_schema_loader';
   schema_from_schema_loader({ naming =&gt; 'v4' }, sub {
      my ($schema, $version_set) = @_;
      ...
   });</code></pre><h2>DESCRIPTION</h2>
<p>This package is a set of coderef transforms for common use-cases in migrations. The subroutines are simply helpers for creating coderefs that will work for &quot;PERL SCRIPTS&quot; in DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator, yet have some argument other than the current schema that you as a user might prefer.</p> <h2>EXPORTED SUBROUTINES</h2> <h3>dbh($coderef)</h3>
<pre> dbh(sub {
   my ($dbh, $version_set) = @_;
   ...
 });
</pre>
<p>For those times when you almost exclusively need access to &quot;the bare metal&quot;. Simply gives you the correct database handle and the expected version set.</p> <h3>schema_from_schema_loader($sl_opts, $coderef)</h3>
<pre> schema_from_schema_loader({ naming =&gt; 'v4' }, sub {
   my ($schema, $version_set) = @_;
   ...
 });
</pre>
<p>Any time you write a perl migration script that uses a DBIx::Class::Schema you should probably use this. Otherwise you'll run into problems if you remove a column from your schema yet still populate to it in an older population script.</p>
<p>Note that $sl_opts requires that you specify something for the &quot;naming&quot; option.</p> <h2>CUSTOM SCRIPT HELPERS</h2>
<p>If you find that in your scripts you need to always pass the same arguments to your script helpers, you may want to define a custom set of script helpers. I am not sure that there is a better way than just using Perl and other modules that are already installed when you install DBIx::Class::DeploymentHandler.</p>
<p>The following is a pattern that will get you started; if anyone has ideas on how to make this even easier let me know.</p>

<pre> package MyApp::DBICDH::ScriptHelpers;
 use strict;
 use warnings;
 use DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator::ScriptHelpers
    dbh =&gt; { -as =&gt; '_old_dbh' },
    schema_from_schema_loader =&gt; { -as =&gt; '_old_sfsl' };
 use Sub::Exporter::Progressive -setup =&gt; {
    exports =&gt; [qw(dbh schema_from_schema_loader)],
 };
 sub dbh {
    my $coderef = shift;
    _old_dbh(sub {
       my ($dbh) = @_;
       $dbh-&gt;do(q(SET search_path TO 'myapp_db'));
       $coderef-&gt;(@_);
    });
 }
 sub schema_from_schema_loader {
    my ($config, $coderef) = @_;
    $config-&gt;{naming} ||= 'v7';
    _old_sfsl(sub {
       my ($schema) = @_;
       $schema-&gt;storage-&gt;dbh-&gt;do(q(SET search_path TO 'myapp_db'));
       $coderef-&gt;(@_);
    });
 }
</pre>
<p>The above will default the naming to &quot;v7&quot; when using &quot;schema_from_schema_loader&quot;. And in both cases it will set the schema for PostgreSQL. Of course if you do that you will not be able to switch to MySQL or something else, so I recommended looking into my DBIx::Introspector to only do that for the database in question.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
