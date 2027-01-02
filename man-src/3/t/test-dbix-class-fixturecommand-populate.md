---
title: "Test::DBIx::Class::FixtureCommand::Populate(3)"
name: "test-dbix-class-fixturecommand-populate"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-dbix-class-fixturecommand-populate/"
description: "Test::DBIx::Class::FixtureCommand::Populate – Install fixtures using Populate"
---

<p>Test::DBIx::Class::FixtureCommand::Populate – Install fixtures using Populate</p> <h2>SYNOPSIS</h2>
<pre><code>        my $command = Test::DBIx::Class::FixtureComand::Populate-&gt;new(schema=&gt;$schema);
        $command-&gt;install_fixtures($fixtures);</code></pre><h2>DESCRIPTION</h2>
<p>This uses the &quot;populate&quot; in DBIx::Class::Schema method to install fixture data. Expects an hash of &quot;Source =&gt; [\@fields, \@rows]&quot;. Please see the 'populate' method for more information. Examples:</p>

<pre>        -&gt;install_fixtures(
                Person =&gt; [
                        ['name', 'age'],
                        ['john', 40],
                        ['vincent', 15],
                ],
                Job =&gt; [
                        [title =&gt; 'description'],
                        [programmer =&gt; 'Who wrote the code'],
                        [marketer =&gt; 'Who sold the code'],
                ],
        );
</pre>
<p>You may include as many Sources as you like, and even the same one more than once.</p>
<p>For additional flexibility with various configuration formats, we accept three variations of the incoming arguments:</p>

<pre>        ## Array of HashRefs
        -&gt;install_fixtures(
                {Person =&gt; [
                        ['name', 'age'],
                        ['john', 40],
                        ['vincent', 15],
                ]},
                {Job =&gt; [
                        [title =&gt; 'description'],
                        [programmer =&gt; 'Who wrote the code'],
                        [marketer =&gt; 'Who sold the code'],
                ]},
        );
        ## ArrayRef
        -&gt;install_fixtures([
                Person =&gt; [
                        ['name', 'age'],
                        ['john', 40],
                        ['vincent', 15],
                ],
                Job =&gt; [
                        [title =&gt; 'description'],
                        [programmer =&gt; 'Who wrote the code'],
                        [marketer =&gt; 'Who sold the code'],
                ],
        ]);
        ## ArrayRef of HashRefs
        -&gt;install_fixtures([
                {Person =&gt; [
                        ['name', 'age'],
                        ['john', 40],
                        ['vincent', 15],
                ]},
                {Job =&gt; [
                        [title =&gt; 'description'],
                        [programmer =&gt; 'Who wrote the code'],
                        [marketer =&gt; 'Who sold the code'],
                ]},
        ]);
</pre>
<p>This should allow you to model your fixtures in your configuration format of choice without a lot of trouble.</p> <h2>METHODS</h2>
<p>This class defines the following methods</p> <h3>install_fixtures</h3>
<p>Takes an Array or ArrayRef of arguments and installs them into your target database. Returns an array of hashrefs, where each hashref is a {$source =&gt; @rows} pair.</p> <h2>AUTHOR</h2>
<p>John Napiorkowski &quot;&lt;jjnapiork@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009, John Napiorkowski &quot;&lt;jjnapiork@cpan.org&gt;&quot;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
