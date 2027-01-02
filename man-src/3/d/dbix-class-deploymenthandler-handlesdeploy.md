---
title: "DBIx::Class::DeploymentHandler::HandlesDeploy(3)"
name: "dbix-class-deploymenthandler-handlesdeploy"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-deploymenthandler-handlesdeploy/"
description: "DBIx::Class::DeploymentHandler::HandlesDeploy – Interface for deploy methods"
---

<p>DBIx::Class::DeploymentHandler::HandlesDeploy – Interface for deploy methods</p> <h2>KNOWN IMPLEMENTATIONS</h2>
<ul> <li>DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator</li> <li>DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator::Deprecated</li>
</ul> <h2>METHODS</h2> <h3>initialize</h3>
<pre> $dh-&gt;initialize({
   version      =&gt; 1,
   storage_type =&gt; 'SQLite'
 });
</pre>
<p>Run scripts before deploying to the database</p> <h3>prepare_deploy</h3>
<pre> $dh-&gt;prepare_deploy
</pre>
<p>Generate the needed data files to install the schema to the database.</p> <h3>deploy</h3>
<pre> $dh-&gt;deploy({ version =&gt; 1 })
</pre>
<p>Deploy the schema to the database.</p> <h3>prepare_resultsource_install</h3>
<pre> $dh-&gt;prepare_resultsource_install({
   result_source =&gt; $resultset-&gt;result_source,
 })
</pre>
<p>Takes a DBIx::Class::ResultSource and generates a single migration file to create the resultsource's table.</p> <h3>install_resultsource</h3>
<pre> $dh-&gt;install_resultsource({
   result_source =&gt; $resultset-&gt;result_source,
   version       =&gt; 1,
 })
</pre>
<p>Takes a DBIx::Class::ResultSource and runs a single migration file to deploy the resultsource's table.</p> <h3>prepare_upgrade</h3>
<pre> $dh-&gt;prepare_upgrade({
   from_version =&gt; 1,
   to_version   =&gt; 2,
   version_set  =&gt; [1, 2]
 });
</pre>
<p>Takes two versions and a version set. This basically is supposed to generate the needed &quot;SQL&quot; to migrate up from the first version to the second version. The version set uniquely identifies the migration.</p> <h3>prepare_downgrade</h3>
<pre> $dh-&gt;prepare_downgrade({
   from_version =&gt; 2,
   to_version   =&gt; 1,
   version_set  =&gt; [1, 2]
 });
</pre>
<p>Takes two versions and a version set. This basically is supposed to generate the needed &quot;SQL&quot; to migrate down from the first version to the second version. The version set uniquely identifies the migration and should match its respective upgrade version set.</p> <h3>upgrade_single_step</h3>
<pre> my ($ddl, $sql) = @{
   $dh-&gt;upgrade_single_step({ version_set =&gt; $version_set })
 ||[]}
</pre>
<p>Call a single upgrade migration. Takes a version set as an argument. Optionally return &quot;[ $ddl, $upgrade_sql ]&quot; where $ddl is the DDL for that version of the schema and $upgrade_sql is the SQL that was run to upgrade the database.</p> <h3>downgrade_single_step</h3>
<pre> $dh-&gt;downgrade_single_step($version_set);
</pre>
<p>Call a single downgrade migration. Takes a version set as an argument. Optionally return &quot;[ $ddl, $upgrade_sql ]&quot; where $ddl is the DDL for that version of the schema and $upgrade_sql is the SQL that was run to upgrade the database.</p> <h3>txn_do</h3>
<pre> $dh-&gt;txn_do(sub { ... })
</pre>
<p>Wrap the passed coderef in a transaction (if transactions are enabled.)</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
