---
title: "Test::DBIx::Class::FixtureCommand::PopulateMore(3)"
name: "test-dbix-class-fixturecommand-populatemore"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-dbix-class-fixturecommand-populatemore/"
description: "Test::DBIx::Class::FixtureCommand::PopulateMore – Install fixtures using PopulateMore"
---

<p>Test::DBIx::Class::FixtureCommand::PopulateMore – Install fixtures using PopulateMore</p> <h2>SYNOPSIS</h2>
<pre><code>        my $command = Test::DBIx::Class::FixtureComand::PopulateMore-&gt;new(schema=&gt;$schema);
        $command-&gt;install_fixtures($fixtures);</code></pre><h2>DESCRIPTION</h2>
<p>This uses the DBIx::Class::Schema::PopulateMore to install fixtures. Please review the documentation for that module for more.</p> <h2>METHODS</h2>
<p>This class defines the following methods</p> <h3>install_fixtures</h3>
<p>Takes an Array or ArrayRef of arguments and installs them into your target database. Returns as DBIx::Class::Schema::PopulateMore.</p> <h2>AUTHOR</h2>
<p>John Napiorkowski &quot;&lt;jjnapiork@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009, John Napiorkowski &quot;&lt;jjnapiork@cpan.org&gt;&quot;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
