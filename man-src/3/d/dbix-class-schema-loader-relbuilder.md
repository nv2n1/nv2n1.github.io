---
title: "DBIx::Class::Schema::Loader::RelBuilder(3)"
name: "dbix-class-schema-loader-relbuilder"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-loader-relbuilder/"
description: "DBIx::Class::Schema::Loader::RelBuilder – Builds relationships for DBIx::Class::Schema::Loader"
---

<p>DBIx::Class::Schema::Loader::RelBuilder – Builds relationships for DBIx::Class::Schema::Loader</p> <h2>SYNOPSIS</h2>
<pre><code>See DBIx::Class::Schema::Loader and DBIx::Class::Schema::Loader::Base.</code></pre><h2>DESCRIPTION</h2>
<p>This class builds relationships for DBIx::Class::Schema::Loader. This is module is not (yet) for external use.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Arguments: $loader object</p> <h3>generate_code</h3>
<p>Arguments:</p>

<pre>    [
        [ local_moniker1 (scalar), fk_info1 (arrayref), uniq_info1 (arrayref) ]
        [ local_moniker2 (scalar), fk_info2 (arrayref), uniq_info2 (arrayref) ]
        ...
    ]
</pre>
<p>This generates the code for the relationships of each table.</p>
<p>&quot;local_moniker&quot; is the moniker name of the table which had the REFERENCES statements. The fk_info arrayref's contents should take the form:</p>

<pre>    [
        {
            local_table    =&gt; 'some_table',
            local_moniker  =&gt; 'SomeTable',
            local_columns  =&gt; [ 'col2', 'col3' ],
            remote_table   =&gt; 'another_table_moniker',
            remote_moniker =&gt; 'AnotherTableMoniker',
            remote_columns =&gt; [ 'col5', 'col7' ],
        },
        {
            local_table    =&gt; 'some_other_table',
            local_moniker  =&gt; 'SomeOtherTable',
            local_columns  =&gt; [ 'col1', 'col4' ],
            remote_table   =&gt; 'yet_another_table_moniker',
            remote_moniker =&gt; 'YetAnotherTableMoniker',
            remote_columns =&gt; [ 'col1', 'col2' ],
        },
        # ...
    ],
</pre>
<p>The uniq_info arrayref's contents should take the form:</p>

<pre>    [
        [
            uniq_constraint_name         =&gt; [ 'col1', 'col2' ],
        ],
        [
            another_uniq_constraint_name =&gt; [ 'col1', 'col2' ],
        ],
    ],
</pre>
<p>This method will return the generated relationships as a hashref keyed on the class names. The values are arrayrefs of hashes containing method name and arguments, like so:</p>

<pre>    {
        'Some::Source::Class' =&gt; [
            { method =&gt; 'belongs_to', arguments =&gt; [
              'col1', 'Another::Source::Class' ] },
            { method =&gt; 'has_many', arguments =&gt; [
              'anothers', 'Yet::Another::Source::Class', 'col15' ] },
        ],
        'Another::Source::Class' =&gt; [
            # ...
        ],
        # ...
    }
</pre> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in DBIx::Class::Schema::Loader.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
