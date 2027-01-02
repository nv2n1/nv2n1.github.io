---
title: "Alzabo::Table(3)"
name: "alzabo-table"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-table/"
description: "Alzabo::Table – Table objects"
---

<p>Alzabo::Table – Table objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::Table;
  my $t = $schema-&gt;table('foo');
  foreach $pk ($t-&gt;primary_keys)
  {
     print $pk-&gt;name;
  }</code></pre><h2>DESCRIPTION</h2>
<p>Objects in this class represent tables. They contain foreign key, index, and column objects.</p> <h2>METHODS</h2> <h3>schema</h3>
<p>Returns the &quot;Alzabo::Schema&quot; object to which this table belongs.</p> <h3>name</h3>
<p>Returns the name of the table.</p> <h3>column ($name)</h3>
<p>Returns the &quot;Alzabo::Column&quot; object that matches the name given.</p>
<p>An &quot;Alzabo::Exception::Params&quot; exception is throws if the table does not contain the column.</p> <h3>columns (@optional_list_of_column_names)</h3>
<p>If no arguments are given, returns a list of all &quot;Alzabo::Column&quot; objects in the schema, or in a scalar context the number of such tables. If one or more arguments are given, returns a list of table objects with those names, in the same order given.</p>
<p>An &quot;Alzabo::Exception::Params&quot; exception is throws if the table does not contain one or more of the specified columns.</p> <h3>has_column ($name)</h3>
<p>Returns a voolean value indicating whether the column exists in the table.</p> <h3>primary_key</h3>
<p>In array context, return an ordered list of column objects that make up the primary key for the table. In scalar context, it returns the first element of that list.</p> <h3>primary_key_size</h3>
<p>The number of columns in the table's primary key.</p> <h3>column_is_primary_key (&quot;Alzabo::Column&quot; object)</h3>
<p>Returns a boolean value indicating whether the column given is part of the table's primary key.</p>
<p>This method is really only needed if you're not sure that the column belongs to the table. Otherwise just call the &quot;Alzabo::Column-&gt;is_primary_key&quot; method on the column object.</p> <h3>attributes</h3>
<p>A table's attributes are strings describing the table (for example, valid attributes in MySQL are thing like &quot;TYPE = INNODB&quot;.</p>
<p>Returns a list of strings.</p> <h3>has_attribute</h3>
<p>This method can be used to test whether or not a table has a particular attribute. By default, the check is case-insensitive.</p>
<ul> <li>attribute =&gt; $attribute</li> <li>case_sensitive =&gt; 0 or 1 (defaults to 0)</li>
</ul>
<p>Returns a boolean value indicating whether the table has this particular attribute.</p> <h3>foreign_keys</h3>
<p>Thie method takes two parameters:</p>
<ul> <li>column =&gt; &quot;Alzabo::Column&quot; object</li> <li>table =&gt; &quot;Alzabo::Table&quot; object</li>
</ul>
<p>It returns a list of &quot;Alzabo::ForeignKey&quot; objects <b>from</b> the given column <b>to</b> the given table, if they exist. In scalar context, it returns the first item in the list. There is no guarantee as to what the first item will be.</p>
<p>An &quot;Alzabo::Exception::Params&quot; exception is throws if the table does not contain the specified column.</p> <h3>foreign_keys_by_table (&quot;Alzabo::Table&quot; object)</h3>
<p>Returns a list of all the &quot;Alzabo::ForeignKey&quot; objects <b>to</b> the given table. In scalar context, it returns the first item in the list. There is no guarantee as to what the first item will be.</p> <h3>foreign_keys_by_column (&quot;Alzabo::Column&quot; object)</h3>
<p>Returns a list of all the &quot;Alzabo::ForeignKey&quot; objects that the given column is a part of, if any. In scalar context, it returns the first item in the list. There is no guarantee as to what the first item will be.</p>
<p>An &quot;Alzabo::Exception::Params&quot; exception is throws if the table does not contain the specified column.</p> <h3>all_foreign_keys</h3>
<p>Returns a list of all the &quot;Alzabo::ForeignKey&quot; objects for this table. In scalar context, it returns the first item in the list. There is no guarantee as to what the first item will be.</p> <h3>index ($index_id)</h3>
<p>This method expects an index id as returned by the &quot;Alzabo::Index-&gt;id&quot; method as its parameter.</p>
<p>The &quot;Alzabo::Index&quot; object matching this id, if it exists in the table.</p>
<p>An &quot;Alzabo::Exception::Params&quot; exception is throws if the table does not contain the specified index.</p> <h3>has_index ($index_id)</h3>
<p>This method expects an index id as returned by the &quot;Alzabo::Index-&gt;id&quot; method as its parameter.</p>
<p>Returns a boolean indicating whether the table has an index with the same id.</p> <h3>indexes</h3>
<p>Returns all the &quot;Alzabo::Index&quot; objects for the table.</p> <h3>comment</h3>
<p>Returns the comment associated with the table object, if any.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
