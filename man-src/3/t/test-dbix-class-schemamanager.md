---
title: "Test::DBIx::Class::SchemaManager(3)"
name: "test-dbix-class-schemamanager"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-dbix-class-schemamanager/"
description: "Test::DBIx::Class::SchemaManager – Manages a DBIx::Class::SchemaManager for Testing"
---

<p>Test::DBIx::Class::SchemaManager – Manages a DBIx::Class::SchemaManager for Testing</p> <h2>DESCRIPTION</h2>
<p>this class is a helper for Test::DBIx::Class. Basically it is a type of wrapper or adaptor for your schema so we can more easily and quickly deploy it and cleanup it for the purposes of automated testing.</p>
<p>You shouldn't need to use anything here. However, we do define %ENV variables that you might be interested in using (although its probably best to define inline configuration or use a configuration file).</p>
<dl> 
<dt>FORCE_DROP_TABLE</dt> 
<dd>Set to a true value will force dropping tables in the deploy phase. This will generate warnings in a database (like sqlite) that can't detect if a table exists before attempting to drop it. Safe for Mysql though.</dd> 
<dt>KEEP_DB</dt> 
<dd>Usually at the end of tests we cleanup your database and remove all the tables created, etc. Sometimes you might want to preserve the database after testing so that you can 'poke around'. Personally I think it's better to write tests for the poking, but sometimes you just need a quick look. <p>Please Note that KEEP_DB is not intended for use as a way to preserve deployed databases across tests or test runs. I realize you may wish to try this as a way to reduce testing time, since starting and deploying databases can be time consuming, however it negates the goal we have to properly isolate the test cases.</p> <p>If there is tremendous need for this type of feature, we may in the future try to develop a good working system. For now I recomment using the &quot;reset_schema&quot; (see &quot;reset_schema&quot; in Test::DBIx::Class for more) and subtests if you want to try this for a given test run..</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>The following modules or resources may be of interest.</p>
<p>DBIx::Class, Test::DBIx::Class</p> <h2>AUTHOR</h2>
<p>John Napiorkowski &quot;&lt;jjnapiork@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009, John Napiorkowski &quot;&lt;jjnapiork@cpan.org&gt;&quot;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
