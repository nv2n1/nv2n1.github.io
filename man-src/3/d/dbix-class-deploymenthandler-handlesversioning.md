---
title: "DBIx::Class::DeploymentHandler::HandlesVersioning(3)"
name: "dbix-class-deploymenthandler-handlesversioning"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-deploymenthandler-handlesversioning/"
description: "DBIx::Class::DeploymentHandler::HandlesVersioning – Interface for version methods"
---

<p>DBIx::Class::DeploymentHandler::HandlesVersioning – Interface for version methods</p> <h2>DESCRIPTION</h2>
<p>Typically a VersionHandler will take a &quot;to_version&quot; and yield an iterator of version sets.</p>
<p>Typically a call to a VersionHandler's &quot;next_version_set&quot; with a &quot;db_version&quot; of 1 and a &quot;to_version&quot; of 5 will iterate over something like the following:</p>

<pre> [1, 2]
 [2, 3]
 [3, 4]
 [4, 5]
 undef
</pre>
<p>or maybe just</p>

<pre> [1, 5]
 undef
</pre>
<p>Really how the version sets are arranged is up to the VersionHandler being used.</p>
<p>In some cases users will not want versions to have inherent &quot;previous versions,&quot; which is why the version set is an &quot;ArrayRef&quot;. In those cases the user should opt to returning merely the version that the database is being upgraded to in each step.</p>
<p>One idea that has been suggested to me has been to have a form of dependency management of the database &quot;versions.&quot; In this case the versions are actually more like features that may or may not be applied. For example, one might start with version 1 and have a feature (version) &quot;users&quot;.</p>
<p>Each feature might require that the database be upgraded to another version first. If one were to implement a system like this, here is how the VersionHandler's &quot;next_version_set&quot; might look.</p>

<pre> to_version = &quot;users&quot;, db_version = 1
 [3]
 [5]
 [&quot;users&quot;]
 undef
</pre>
<p>So what just happened there is that &quot;users&quot; depends on version 5, which depends on version 3, which depends on version 1, which is already installed. To be clear, the reason we use single versions instead of version pairs is because there is no inherent order for this type of database upgraded.</p> <h3>Downgrades</h3>
<p>For the typical case downgrades should be easy for users to perform and understand. That means that with the first two examples given above we can use the &quot;previous_version_set&quot; iterator to yield the following:</p>

<pre> db_version = 5, to_version=1
 [5, 4]
 [4, 3]
 [3, 2]
 [2, 1]
 undef
</pre>
<p>or maybe just</p>

<pre> [5, 1]
 undef
</pre>
<p>Note that we do not swap the version number order. This allows us to remain consistent in our version set abstraction, since a version set really just describes a version change, and not necessarily a defined progression.</p> <h2>VERSION SET</h2>
<p>A version set could be defined as:</p>

<pre> subtype 'Version', as 'Str';
 subtype 'VersionSet', as 'ArrayRef[Str]';
</pre>
<p>A version set should uniquely identify a migration.</p> <h2>KNOWN IMPLEMENTATIONS</h2>
<ul> <li>DBIx::Class::DeploymentHandler::VersionHandler::Monotonic</li> <li>DBIx::Class::DeploymentHandler::VersionHandler::DatabaseToSchemaVersions</li> <li>DBIx::Class::DeploymentHandler::VersionHandler::ExplicitVersions</li>
</ul> <h2>METHODS</h2> <h3>next_version_set</h3>
<pre> print 'versions to install: ';
 while (my $vs = $dh-&gt;next_version_set) {
   print join q(, ), @{$vs}
 }
 print qq(\n);
</pre>
<p>Return a version set describing each version that needs to be installed to upgrade to &quot;$dh-&gt;to_version&quot;.</p> <h3>previous_version_set</h3>
<pre> print 'versions to uninstall: ';
 while (my $vs = $dh-&gt;previous_version_set) {
   print join q(, ), @{$vs}
 }
 print qq(\n);
</pre>
<p>Return a version set describing each version that needs to be &quot;installed&quot; to downgrade to &quot;$dh-&gt;to_version&quot;.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
