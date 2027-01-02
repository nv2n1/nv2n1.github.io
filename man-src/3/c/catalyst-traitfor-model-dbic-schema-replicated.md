---
title: "Catalyst::TraitFor::Model::DBIC::Schema::Replicated(3)"
name: "catalyst-traitfor-model-dbic-schema-replicated"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-traitfor-model-dbic-schema-replicated/"
description: "Catalyst::TraitFor::Model::DBIC::Schema::Replicated – Replicated storage support for Catalyst::Model::DBIC::Schema"
---

<p>Catalyst::TraitFor::Model::DBIC::Schema::Replicated – Replicated storage support for Catalyst::Model::DBIC::Schema</p> <h2>SYNOPSiS</h2>
<pre><code>    __PACKAGE__-&gt;config({
        traits =&gt; ['Replicated']
        connect_info =&gt;
            ['dbi:mysql:master', 'user', 'pass'],
        replicants =&gt; [
            ['dbi:mysql:slave1', 'user', 'pass'],
            ['dbi:mysql:slave2', 'user', 'pass'],
            ['dbi:mysql:slave3', 'user', 'pass'],
        ],
        balancer_args =&gt; {
          master_read_weight =&gt; 0.3
        }
    });</code></pre><h2>DESCRIPTION</h2>
<p>Sets your storage_type to DBIx::Class::Storage::DBI::Replicated and connects replicants provided in config. See that module for supported resultset attributes.</p>
<p>The default &quot;balancer_type&quot; in DBIx::Class::Storage::DBI::Replicated is &quot;::Random&quot;.</p>
<p>Sets the &quot;master_read_weight&quot; in DBIx::Class::Storage::DBI::Replicated::Balancer::Random to 1 by default, meaning that you have the same chance of reading from master as you do from replicants. Set to 0 to turn off reads from master.</p> <h2>CONFIG PARAMETERS</h2> <h3>replicants</h3>
<p>Array of connect_info settings for every replicant.</p>
<p>The following can be set via &quot;connect_info&quot; in Catalyst::Model::DBIC::Schema, or as their own parameters. If set via separate parameters, they will override the settings in &quot;connect_info&quot;.</p> <h3>pool_type</h3>
<p>See &quot;pool_type&quot; in DBIx::Class::Storage::DBI::Replicated.</p> <h3>pool_args</h3>
<p>See &quot;pool_args&quot; in DBIx::Class::Storage::DBI::Replicated.</p> <h3>balancer_type</h3>
<p>See &quot;balancer_type&quot; in DBIx::Class::Storage::DBI::Replicated.</p> <h3>balancer_args</h3>
<p>See &quot;balancer_args&quot; in DBIx::Class::Storage::DBI::Replicated.</p> <h2>SEE ALSO</h2>
<p>Catalyst::Model::DBIC::Schema, DBIx::Class, DBIx::Class::Storage::DBI::Replicated, Catalyst::TraitFor::Model::DBIC::Schema::Caching</p> <h2>AUTHOR</h2>
<p>See &quot;AUTHOR&quot; in Catalyst::Model::DBIC::Schema and &quot;CONTRIBUTORS&quot; in Catalyst::Model::DBIC::Schema.</p> <h2>COPYRIGHT</h2>
<p>See &quot;COPYRIGHT&quot; in Catalyst::Model::DBIC::Schema.</p> <h2>LICENSE</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
