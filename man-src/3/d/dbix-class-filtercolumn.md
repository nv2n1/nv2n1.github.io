---
title: "DBIx::Class::FilterColumn(3)"
name: "dbix-class-filtercolumn"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-filtercolumn/"
description: "DBIx::Class::FilterColumn – Automatically convert column data"
---

<p>DBIx::Class::FilterColumn – Automatically convert column data</p> <h2>SYNOPSIS</h2>
<p>In your Schema or DB class add "FilterColumn" to the top of the component list.</p><pre><code>  __PACKAGE__-&gt;load_components(qw( FilterColumn ... ));</code></pre><p>Set up filters for the columns you want to convert.</p><pre><code> __PACKAGE__-&gt;filter_column( money =&gt; {
     filter_to_storage =&gt; 'to_pennies',
     filter_from_storage =&gt; 'from_pennies',
 });
 sub to_pennies   { $_[1] * 100 }
 sub from_pennies { $_[1] / 100 }
 1;</code></pre><h2>DESCRIPTION</h2>
<p>This component is meant to be a more powerful, but less DWIM-y, DBIx::Class::InflateColumn. One of the major issues with said component is that it <b>only</b> works with references. Generally speaking anything that can be done with DBIx::Class::InflateColumn can be done with this component.</p> <h2>METHODS</h2> <h3>filter_column</h3>
<pre> __PACKAGE__-&gt;filter_column( colname =&gt; {
     filter_from_storage =&gt; 'method'|\&amp;coderef,
     filter_to_storage   =&gt; 'method'|\&amp;coderef,
 })
</pre>
<p>This is the method that you need to call to set up a filtered column. It takes exactly two arguments; the first being the column name the second being a hash reference with &quot;filter_from_storage&quot; and &quot;filter_to_storage&quot; set to either a method name or a code reference. In either case the filter is invoked as:</p>

<pre>  $result-&gt;$filter_specification ($value_to_filter)
</pre>
<p>with $filter_specification being chosen depending on whether the $value_to_filter is being retrieved from or written to permanent storage.</p>
<p>If a specific directional filter is not specified, the original value will be passed to/from storage unfiltered.</p> <h3>get_filtered_column</h3>
<pre> $obj-&gt;get_filtered_column('colname')
</pre>
<p>Returns the filtered value of the column</p> <h3>set_filtered_column</h3>
<pre> $obj-&gt;set_filtered_column(colname =&gt; 'new_value')
</pre>
<p>Sets the filtered value of the column</p> <h2>EXAMPLE OF USE</h2>
<p>Some databases have restrictions on values that can be passed to boolean columns, and problems can be caused by passing value that perl considers to be false (such as &quot;undef&quot;).</p>
<p>One solution to this is to ensure that the boolean values are set to something that the database can handle - such as numeric zero and one, using code like this:-</p>

<pre>    __PACKAGE__-&gt;filter_column(
        my_boolean_column =&gt; {
            filter_to_storage   =&gt; sub { $_[1] ? 1 : 0 },
        }
    );
</pre>
<p>In this case the &quot;filter_from_storage&quot; is not required, as just passing the database value through to perl does the right thing.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
