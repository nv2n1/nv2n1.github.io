---
title: "DBIx::Class::DeploymentHandler::Dad(3)"
name: "dbix-class-deploymenthandler-dad"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-deploymenthandler-dad/"
description: "DBIx::Class::DeploymentHandler::Dad – Parent class for DeploymentHandlers"
---

<p>DBIx::Class::DeploymentHandler::Dad – Parent class for DeploymentHandlers</p> <h2>METHODS THAT ARE REQUIRED IN SUBCLASSES</h2> <h3>deploy</h3>
<p>See &quot;deploy&quot; in DBIx::Class::DeploymentHandler::HandlesDeploy.</p> <h3>version_storage_is_installed</h3>
<p>See &quot;version_storage_is_installed&quot; in DBIx::Class::DeploymentHandler::HandlesVersionStorage.</p> <h3>add_database_version</h3>
<p>See &quot;add_database_version&quot; in DBIx::Class::DeploymentHandler::HandlesVersionStorage.</p> <h3>delete_database_version</h3>
<p>See &quot;delete_database_version&quot; in DBIx::Class::DeploymentHandler::HandlesVersionStorage.</p> <h3>next_version_set</h3>
<p>See &quot;next_version_set&quot; in DBIx::Class::DeploymentHandler::HandlesVersioning.</p> <h3>previous_version_set</h3>
<p>See &quot;previous_version_set&quot; in DBIx::Class::DeploymentHandler::HandlesVersioning.</p> <h3>upgrade_single_step</h3>
<p>See &quot;upgrade_single_step&quot; in DBIx::Class::DeploymentHandler::HandlesDeploy.</p> <h3>downgrade_single_step</h3>
<p>See &quot;downgrade_single_step&quot; in DBIx::Class::DeploymentHandler::HandlesDeploy.</p> <h3>txn_do</h3>
<p>See &quot;txn_do&quot; in DBIx::Class::DeploymentHandler::HandlesDeploy.</p> <h2>ORTHODOX METHODS</h2>
<p>These methods are not actually <b>required</b> as things will probably still work if you don't implement them, but if you want your subclass to get along with other subclasses (or more likely, tools made to use another subclass), you should probably implement these too, even if they are no-ops.</p> <h3>database_version</h3>
<p>see &quot;database_version&quot; in DBIx::Class::DeploymentHandler::HandlesVersionStorage</p> <h3>prepare_deploy</h3>
<p>see &quot;prepare_deploy&quot; in DBIx::Class::DeploymentHandler::HandlesDeploy</p> <h3>prepare_resultsource_install</h3>
<p>see &quot;prepare_resultsource_install&quot; in DBIx::Class::DeploymentHandler::HandlesDeploy</p> <h3>install_resultsource</h3>
<p>see &quot;install_resultsource&quot; in DBIx::Class::DeploymentHandler::HandlesDeploy</p> <h3>prepare_upgrade</h3>
<p>see &quot;prepare_upgrade&quot; in DBIx::Class::DeploymentHandler::HandlesDeploy</p> <h3>prepare_downgrade</h3>
<p>see &quot;prepare_downgrade&quot; in DBIx::Class::DeploymentHandler::HandlesDeploy</p> <h3>SUBCLASSING</h3>
<p>All of the methods mentioned in &quot;METHODS THAT ARE REQUIRED IN SUBCLASSES&quot; and &quot;ORTHODOX METHODS&quot; can be implemented in any fashion you choose. In the spirit of code reuse I have used roles to implement them in my two subclasses, DBIx::Class::DeploymentHandler and DBIx::Class::DeploymentHandler::Deprecated, but you are free to implement them entirely in a subclass if you so choose to.</p>
<p>For in-depth documentation on how methods are supposed to work, see the roles DBIx::Class::DeploymentHandler::HandlesDeploy, DBIx::Class::DeploymentHandler::HandlesVersioning, and DBIx::Class::DeploymentHandler::HandlesVersionStorage.</p> <h2>ATTRIBUTES</h2> <h3>schema</h3>
<p>The DBIx::Class::Schema (<b>required</b>) that is used to talk to the database and generate the DDL.</p> <h3>schema_version</h3>
<p>The version that the schema is currently at. Defaults to &quot;$self-&gt;schema-&gt;schema_version&quot;.</p> <h3>backup_directory</h3>
<p>The directory where backups are stored</p> <h3>to_version</h3>
<p>The version (defaults to schema's version) to migrate the database to</p> <h2>METHODS</h2> <h3>install</h3>
<pre> $dh-&gt;install
</pre>
<p>or</p>

<pre> $dh-&gt;install({ version =&gt; 1 })
</pre>
<p>Deploys the requested version into the database Version defaults to &quot;schema_version&quot;. Populates &quot;version_storage&quot; with &quot;version&quot; and &quot;ddl&quot;.</p>
<p><b>Note</b>: you typically need to call &quot;$dh-&gt;prepare_deploy&quot; before you call this method.</p>
<p><b>Note</b>: you cannot install on top of an already installed database</p> <h3>upgrade</h3>
<pre> $dh-&gt;upgrade
</pre>
<p>Upgrades the database one step at a time till &quot;next_version_set&quot; returns &quot;undef&quot;. Each upgrade step will add a &quot;version&quot;, &quot;ddl&quot;, and &quot;upgrade_sql&quot; to the version storage (if &quot;ddl&quot; and/or &quot;upgrade_sql&quot; are returned from &quot;upgrade_single_step&quot;.</p> <h3>downgrade</h3>
<pre> $dh-&gt;downgrade
</pre>
<p>Downgrades the database one step at a time till &quot;previous_version_set&quot; returns &quot;undef&quot;. Each downgrade step will delete a &quot;version&quot; from the version storage.</p> <h3>backup</h3>
<pre> $dh-&gt;backup
</pre>
<p>Simply calls backup on the &quot;$schema-&gt;storage&quot;, passing in &quot;$self-&gt;backup_directory&quot; as an argument. Please test yourself before assuming it will work.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
