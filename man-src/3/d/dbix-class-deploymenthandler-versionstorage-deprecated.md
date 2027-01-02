---
title: "DBIx::Class::DeploymentHandler::VersionStorage::Deprecated(3)"
name: "dbix-class-deploymenthandler-versionstorage-deprecated"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-deploymenthandler-versionstorage-deprecated/"
description: "DBIx::Class::DeploymentHandler::VersionStorage::Deprecated – (DEPRECATED) Use this if you are stuck in the past"
---

<p>DBIx::Class::DeploymentHandler::VersionStorage::Deprecated – (DEPRECATED) Use this if you are stuck in the past</p> <h2>DEPRECATED</h2>
<p>I begrudgingly made this module (and other related modules) to keep porting from DBIx::Class::Schema::Versioned relatively simple. I will make changes to ensure that it works with output from DBIx::Class::Schema::Versioned etc, but I will not add any new features to it.</p>
<p>Once I hit major version 1 usage of this module will emit a warning. On version 2 it will be removed entirely.</p> <h2>THIS SUCKS</h2>
<p>Here's how to convert from that crufty old Deprecated VersionStorage to a shiny new Standard VersionStorage:</p>

<pre> my $s  = My::Schema-&gt;connect(...);
 my $dh = DeploymentHandler({
   schema =&gt; $s,
 });
 $dh-&gt;prepare_version_storage_install;
 $dh-&gt;install_version_storage;
 my @versions = $s-&gt;{vschema}-&gt;resultset('Table')-&gt;search(undef, {
   order_by =&gt; 'installed',
 })-&gt;get_column('version')-&gt;all;
 $dh-&gt;version_storage-&gt;add_database_vesion({ version =&gt; $_ })
   for @versions;
</pre> <h2>SEE ALSO</h2>
<p>This class is an implementation of DBIx::Class::DeploymentHandler::HandlesVersionStorage. Pretty much all the documentation is there.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
