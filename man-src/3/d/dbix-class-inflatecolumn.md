---
title: "DBIx::Class::InflateColumn(3)"
name: "dbix-class-inflatecolumn"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-inflatecolumn/"
description: "DBIx::Class::InflateColumn – Automatically create references from column data"
---

<p>DBIx::Class::InflateColumn – Automatically create references from column data</p> <h2>SYNOPSIS</h2>
<pre><code>  # In your table classes
  __PACKAGE__-&gt;inflate_column('column_name', {
    inflate =&gt; sub {
      my ($raw_value_from_db, $result_object) = @_;
      ...
    },
    deflate =&gt; sub {
      my ($inflated_value_from_user, $result_object) = @_;
      ...
    },
  });</code></pre><h2>DESCRIPTION</h2>
<p>This component translates column data into references, i.e. &quot;inflating&quot; the column data. It also &quot;deflates&quot; references into an appropriate format for the database.</p>
<p>It can be used, for example, to automatically convert to and from DateTime objects for your date and time fields. There's a convenience component to actually do that though, try DBIx::Class::InflateColumn::DateTime.</p>
<p>It will handle all types of references except scalar references. It will not handle scalar values, these are ignored and thus passed through to SQL::Abstract::Classic. This is to allow setting raw values to &quot;just work&quot;. Scalar references are passed through to the database to deal with, to allow such settings as &quot; \'year + 1'&quot; and &quot; \'DEFAULT' &quot; to work.</p>
<p>If you want to filter plain scalar values and replace them with something else, see DBIx::Class::FilterColumn.</p> <h2>METHODS</h2> <h3>inflate_column</h3>
<p>Instruct DBIx::Class to inflate the given column.</p>
<p>In addition to the column name, you must provide &quot;inflate&quot; and &quot;deflate&quot; methods. The &quot;inflate&quot; method is called when you access the field, while the &quot;deflate&quot; method is called when the field needs to used by the database.</p>
<p>For example, if you have a table &quot;events&quot; with a timestamp field named &quot;insert_time&quot;, you could inflate the column in the corresponding table class using something like:</p>

<pre>    __PACKAGE__-&gt;inflate_column('insert_time', {
        inflate =&gt; sub {
          my ($insert_time_raw_value, $event_result_object) = @_;
          DateTime-&gt;from_epoch( epoch =&gt; $insert_time_raw_value );
        },
        deflate =&gt; sub {
          my ($insert_time_dt_object, $event_result_object) = @_;
          $insert_time_dt_object-&gt;epoch;
        },
    });
</pre>
<p>The coderefs you set for inflate and deflate are called with two parameters, the first is the value of the column to be inflated/deflated, the second is the result object itself.</p>
<p>In this example, calls to an event's &quot;insert_time&quot; accessor return a DateTime object. This DateTime object is later &quot;deflated&quot; back to the integer epoch representation when used in the database layer. For a much more thorough handling of the above example, please see DBIx::Class::DateTime::Epoch</p> <h3>get_inflated_column</h3>
<pre>  my $val = $obj-&gt;get_inflated_column($col);
</pre>
<p>Fetch a column value in its inflated state. This is directly analogous to &quot;get_column&quot; in DBIx::Class::Row in that it only fetches a column already retrieved from the database, and then inflates it. Throws an exception if the column requested is not an inflated column.</p> <h3>set_inflated_column</h3>
<pre>  my $copy = $obj-&gt;set_inflated_column($col =&gt; $val);
</pre>
<p>Sets a column value from an inflated value. This is directly analogous to &quot;set_column&quot; in DBIx::Class::Row.</p> <h3>store_inflated_column</h3>
<pre>  my $copy = $obj-&gt;store_inflated_column($col =&gt; $val);
</pre>
<p>Sets a column value from an inflated value without marking the column as dirty. This is directly analogous to &quot;store_column&quot; in DBIx::Class::Row.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>DBIx::Class::Core - This component is loaded as part of the &quot;core&quot; DBIx::Class components; generally there is no need to load it directly</dt> 

</dl> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
