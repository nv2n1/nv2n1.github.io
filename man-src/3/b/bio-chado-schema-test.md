---
title: "Bio::Chado::Schema::Test(3)"
name: "bio-chado-schema-test"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-chado-schema-test/"
description: "Bio::Chado::Schema::Test – Library to be used by Bio::Chado::Schema test scripts."
---

<p>Bio::Chado::Schema::Test – Library to be used by Bio::Chado::Schema test scripts.</p> <h2>SYNOPSIS</h2>
<pre><code>  use lib qw(t/lib);
  use Bio::Chado::Schema::Test;
  use Test::More;
  my $schema = Bio::Chado::Schema::Test-&gt;init_schema();</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the basic utilities to write tests against Bio::Chado::Schema.</p> <h2>METHODS</h2> <h3>init_schema</h3>
<pre>  my $schema = Bio::Chado::Schema::Test-&gt;init_schema(
    deploy            =&gt; 1,
    populate          =&gt; 1,
    storage_type      =&gt; '::DBI::Replicated',
    storage_type_args =&gt; {
      balancer_type=&gt;'DBIx::Class::Storage::DBI::Replicated::Balancer::Random'
    },
  );
</pre>
<p>This method removes the test SQLite database in t/var/BCS.db and then creates a new, empty database.</p>
<p>This method will call <b>deploy_schema()</b> by default, unless the deploy flag is set to 0.</p>
<p>This method will call <b>populate_schema()</b> if the populate argument is set to a true value.</p> <h3>has_custom_dsn</h3>
<p>Returns true if the BCS_TEST_DSN environment variable is set.</p> <h3>deploy_schema</h3>
<pre>  Bio::Chado::Schema::Test-&gt;deploy_schema( $schema );
</pre>
<p>This method does one of two things to the schema. It can either call the experimental $schema-&gt;<b>deploy()</b> if the BCSTEST_SQLT_DEPLOY environment variable is set, otherwise the default is to read in the t/lib/sqlite.sql file and execute the SQL within. Either way you end up with a fresh set of tables for testing.</p> <h3>populate_schema</h3>
<pre>  Bio::Chado::Schema::Test-&gt;populate_schema( $schema );
</pre>
<p>After you deploy your schema you can use this method to populate the tables with test data.</p>
