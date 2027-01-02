---
title: "DBIx::Class::DeploymentHandler::HandlesVersionStorage(3)"
name: "dbix-class-deploymenthandler-handlesversionstorage"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-deploymenthandler-handlesversionstorage/"
description: "DBIx::Class::DeploymentHandler::HandlesVersionStorage – Interface for version storage methods"
---

<p>DBIx::Class::DeploymentHandler::HandlesVersionStorage – Interface for version storage methods</p> <h2>DESCRIPTION</h2>
<p>Typically VersionStorages will be implemented with a simple DBIx::Class::Result. Take a look at the two existing implementations for examples of what you might want to do in your own storage.</p> <h2>KNOWN IMPLEMENTATIONS</h2>
<ul> <li>DBIx::Class::DeploymentHandler::VersionStorage::Standard</li> <li>DBIx::Class::DeploymentHandler::VersionStorage::Deprecated</li>
</ul> <h2>METHODS</h2> <h3>add_database_version</h3>
<pre> $dh-&gt;add_database_version({
   version     =&gt; '1.02',
   ddl         =&gt; $ddl, # can be undef
   upgrade_sql =&gt; $sql, # can be undef
 });
</pre>
<p>Store a new version into the version storage</p> <h3>database_version</h3>
<pre> my $db_version = $version_storage-&gt;database_version
</pre>
<p>Returns the most recently installed version in the database.</p> <h3>delete_database_version</h3>
<pre> $dh-&gt;delete_database_version({ version =&gt; '1.02' })
</pre>
<p>Deletes given database version from the version storage</p> <h3>version_storage_is_installed</h3>
<pre> warn q(I can't version this database!)
   unless $dh-&gt;version_storage_is_installed
</pre>
<p>return true if the version storage is installed.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
