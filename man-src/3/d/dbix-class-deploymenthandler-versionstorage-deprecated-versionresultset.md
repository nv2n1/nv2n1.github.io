---
title: "DBIx::Class::DeploymentHandler::VersionStorage::Deprecated::VersionResultSet(3)"
name: "dbix-class-deploymenthandler-versionstorage-deprecated-versionresultset"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-deploymenthandler-versionstorage-deprecated-versionresultset/"
description: "DBIx::Class::DeploymentHandler::VersionStorage::Deprecated::VersionResultSet – (DEPRECATED) Predefined searches to find what you want from the version storage"
---

<p>DBIx::Class::DeploymentHandler::VersionStorage::Deprecated::VersionResultSet – (DEPRECATED) Predefined searches to find what you want from the version storage</p> <h2>DEPRECATED</h2>
<p>This component has been suplanted by DBIx::Class::DeploymentHandler::VersionStorage::Standard::VersionResultSet. In the next major version (1) we will begin issuing a warning on it's use. In the major version after that (2) we will remove it entirely.</p> <h2>METHODS</h2> <h3>version_storage_is_installed</h3>
<p>True if (!!!) the version storage has been installed</p> <h3>database_version</h3>
<p>The version of the database</p> <h3>create</h3>
<p>Overridden to default &quot;installed&quot; to the current time. (take a look, it's yucky)</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
