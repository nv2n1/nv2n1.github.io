---
title: "Test::DBIx::Class::SchemaManager::Trait::SQLite(3)"
name: "test-dbix-class-schemamanager-trait-sqlite"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-dbix-class-schemamanager-trait-sqlite/"
description: "Test::DBIx::Class::SchemaManager::Trait::SQLite – The Default Role"
---

<p>Test::DBIx::Class::SchemaManager::Trait::SQLite – The Default Role</p> <h2>DESCRIPTION</h2>
<p>The default Storage trait which provides the ability to deploy to a SQLite database. It also sets some %ENV and or configuration options that you can use to specify alternative database setup.</p>
<p>In addition to the documented %ENV settings, this Trait adds the following:</p>
<dl> 
<dt>DBNAME</dt> 
<dd>Defaults to ':memory:' to create an in memory database. Provide a string suitable for the &quot;dbname=XXX&quot; part of your connect string. Typically this should be the path to a location on the filesystem you want the datbase file to be stored. <p>Please note that this file will automatically be deleted unless you have specified to 'keep_db' in the config or via the $ENV{KEEP_DB} setting.</p> <p>Also note that if you specify a path that already exists, we will automatically add the option 'force_drop_table', on the assumption you are roundtripping tests to the same database file. This way you can avoid having to specifically tell the system to delete the file each time.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>John Napiorkowski &quot;&lt;jjnapiork@cpan.org&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<p>Tristan Pratt</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009, John Napiorkowski &quot;&lt;jjnapiork@cpan.org&gt;&quot;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
