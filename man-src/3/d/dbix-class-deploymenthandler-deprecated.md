---
title: "DBIx::Class::DeploymentHandler::Deprecated(3)"
name: "dbix-class-deploymenthandler-deprecated"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-deploymenthandler-deprecated/"
description: "DBIx::Class::DeploymentHandler::Deprecated – (DEPRECATED) Use this if you are stuck in the past"
---

<p>DBIx::Class::DeploymentHandler::Deprecated – (DEPRECATED) Use this if you are stuck in the past</p> <h2>SYNOPSIS</h2>
<p>Look at "SYNPOSIS" in DBIx::Class::DeploymentHandler. I won't repeat it here to emphasize, yet again, that this should not be used unless you really want to live in the past.</p><h2>DEPRECATED</h2>
<p>I begrudgingly made this module (and other related modules) to make porting from DBIx::Class::Schema::Versioned relatively simple. I will make changes to ensure that it works with output from DBIx::Class::Schema::Versioned etc, but I will not add any new features to it. It already lacks numerous features that the full version provides in style:</p>
<ul> <li>Downgrades</li> <li>Multiple files for migrations</li> <li>Perl files in migrations</li> <li>Shared Perl/SQL for different databases</li>
</ul>
<p>And there's probably more.</p>
<p>At version 1.000000 usage of this module will emit a warning. At version 2.000000 it will be removed entirely.</p>
<p>To migrate to the New Hotness take a look at: &quot;THIS SUCKS&quot; in DBIx::Class::DeploymentHandler::VersionStorage::Deprecated and &quot;THIS SUCKS&quot; in DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator::Deprecated.</p> <h2>WHERE IS ALL THE DOC?!</h2>
<p>&quot;DBIx::Class::DeploymentHandler::Deprecated&quot; extends DBIx::Class::DeploymentHandler::Dad, so that's probably the first place to look when you are trying to figure out how everything works.</p>
<p>Next would be to look at all the pieces that fill in the blanks that DBIx::Class::DeploymentHandler::Dad expects to be filled. They would be DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator::Deprecated, DBIx::Class::DeploymentHandler::VersionStorage::Deprecated, and DBIx::Class::DeploymentHandler::WithReasonableDefaults. Also, this class is special in that it applies either DBIx::Class::DeploymentHandler::VersionHandler::ExplicitVersions or DBIx::Class::DeploymentHandler::VersionHandler::DatabaseToSchemaVersions depending on your schema.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
