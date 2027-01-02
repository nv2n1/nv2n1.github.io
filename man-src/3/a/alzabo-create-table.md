---
title: "Alzabo::Create::Table(3)"
name: "alzabo-create-table"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-create-table/"
description: "Alzabo::Create::Table – Table objects for schema creation"
---

<p>Alzabo::Create::Table – Table objects for schema creation</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::Create::Table;</code></pre><h2>DESCRIPTION</h2>
<p>This class represents tables in the schema. It contains column, index, and foreign key objects.</p> <h2>INHERITS FROM</h2>
<p>&quot;Alzabo::Table&quot;</p>
<p>Note: all relevant documentation from the superclass has been merged into this document.</p> <h2>METHODS</h2> <h3>new</h3>
<p>The constructor takes the following parameters:</p>
<ul> <li>schema =&gt; &quot;Alzabo::Create::Schema&quot; object <p>The schema to which this table belongs.</p> </li> <li>name =&gt; $name</li> <li>attributes =&gt; \@attributes</li> <li>comment =&gt; $comment <p>An optional comment.</p> </li>
</ul>
<p>It returns a new &quot;Alzabo::Create::Table&quot; object.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>schema</h3>
<p>Returns the &quot;Alzabo::Create::Schema&quot; object to which this table belongs.</p> <h3>name</h3>
<p>Returns the name of the table.</p> <h3>set_name ($name)</h3>
<p>Changes the name of the table.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;, &quot;Alzabo::Exception::RDBMSRules&quot;</p> <h3>column ($name)</h3>
<p>Returns the &quot;Alzabo::Create::Column&quot; object that matches the name given.</p>
<p>An &quot;Alzabo::Exception::Params&quot; exception is throws if the table does not contain the column.</p> <h3>columns (@optional_list_of_column_names)</h3>
<p>If no arguments are given, returns a list of all &quot;Alzabo::Create::Column&quot; objects in the schema, or in a scalar context the number of such tables. If one or more arguments are given, returns a list of table objects with those names, in the same order given.</p>
<p>An &quot;Alzabo::Exception::Params&quot; exception is throws if the table does not contain one or more of the specified columns.</p> <h3>has_column ($name)</h3>
<p>Returns a voolean value indicating whether the column exists in the table.</p> <h3>make_column</h3>
<p>Creates a new &quot;Alzabo::Create::Column&quot; object and adds it to the table. This object is the function's return value.</p>
<p>In addition, if a &quot;before&quot; or &quot;after&quot; parameter is given, the &quot;move_column()&quot; method is called to move the new column.</p>
<p>This method takes all of the same parameters as the &quot;Alzabo::Create::Column-&gt;new()&quot; method except the &quot;table&quot; parameter, which is automatically supplied.</p>
<p>This method also accepts an additional parameter, &quot;primary_key&quot;, indicating whether or not the column is part of the table's primary key.</p>
<p>Returns a new &quot;Alzabo::Create::Column&quot; object.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;, &quot;Alzabo::Exception::RDBMSRules&quot;</p> <h3>add_column</h3>
<p>Adds a column to the table. If a &quot;before&quot; or &quot;after&quot; parameter is given then the &quot;move_column()&quot; method will be called to move the new column to the appropriate position.</p>
<p>It takes the following parameters:</p>
<ul> <li>column =&gt; &quot;Alzabo::Create::Column&quot; object</li> <li>after =&gt; &quot;Alzabo::Create::Column&quot; object (optional) <p>... or ...</p> </li> <li>before =&gt; &quot;Alzabo::Create::Column&quot; object (optional)</li>
</ul>
<p>Throws: &quot;Alzabo::Exception::Params&quot;, &quot;Alzabo::Exception::RDBMSRules&quot;</p> <h3>delete_column (&quot;Alzabo::Create::Column&quot; object)</h3>
<p>Deletes a column from the table.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>move_column</h3>
<p>This method takes the following parameters:</p>
<ul> <li>column =&gt; &quot;Alzabo::Create::Column&quot; object <p>The column to move.</p> <p>and either ...</p> </li> <li>before =&gt; &quot;Alzabo::Create::Column&quot; object <p>Move the column before this column</p> <p>... or ...</p> </li> <li>after =&gt; &quot;Alzabo::Create::Column&quot; object <p>Move the column after this column.</p> </li>
</ul>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>primary_key</h3>
<p>In array context, return an ordered list of column objects that make up the primary key for the table. In scalar context, it returns the first element of that list.</p> <h3>primary_key_size</h3>
<p>The number of columns in the table's primary key.</p> <h3>add_primary_key (&quot;Alzabo::Create::Column&quot; object)</h3>
<p>Make the given column part of the table's primary key. The primary key is an ordered list of columns. The given column will be added to the end of this list.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>delete_primary_key (&quot;Alzabo::Create::Column&quot; object)</h3>
<p>Delete the given column from the primary key.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>foreign_keys</h3>
<p>Thie method takes two parameters:</p>
<ul> <li>column =&gt; &quot;Alzabo::Create::Column&quot; object</li> <li>table =&gt; &quot;Alzabo::Create::Table&quot; object</li>
</ul>
<p>It returns a list of &quot;Alzabo::Create::ForeignKey&quot; objects <b>from</b> the given column <b>to</b> the given table, if they exist. In scalar context, it returns the first item in the list. There is no guarantee as to what the first item will be.</p>
<p>An &quot;Alzabo::Exception::Params&quot; exception is throws if the table does not contain the specified column.</p> <h3>foreign_keys_by_table (&quot;Alzabo::Create::Table&quot; object)</h3>
<p>Returns a list of all the &quot;Alzabo::Create::ForeignKey&quot; objects <b>to</b> the given table. In scalar context, it returns the first item in the list. There is no guarantee as to what the first item will be.</p> <h3>foreign_keys_by_column (&quot;Alzabo::Create::Column&quot; object)</h3>
<p>Returns a list of all the &quot;Alzabo::Create::ForeignKey&quot; objects that the given column is a part of, if any. In scalar context, it returns the first item in the list. There is no guarantee as to what the first item will be.</p>
<p>An &quot;Alzabo::Exception::Params&quot; exception is throws if the table does not contain the specified column.</p> <h3>all_foreign_keys</h3>
<p>Returns a list of all the &quot;Alzabo::Create::ForeignKey&quot; objects for this table. In scalar context, it returns the first item in the list. There is no guarantee as to what the first item will be.</p> <h3>make_foreign_key (see below)</h3>
<p>Takes the same parameters as the &quot;Alzabo::Create::ForeignKey-&gt;new&quot; method except for the table parameter, which is automatically added. The foreign key object that is created is then added to the table.</p>
<p>If the foreign key being made is 1..1 or 1..n, then a unique index will be created on the columns involved in the &quot;1&quot; side of the foreign key, unless they are the table's primary key.</p>
<p>Returns a new &quot;Alzabo::Create::ForeignKey&quot; object.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>add_foreign_key (&quot;Alzabo::Create::ForeignKey&quot; object)</h3>
<p>Adds the given foreign key to the table.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>delete_foreign_key (&quot;Alzabo::Create::ForeignKey&quot; object)</h3>
<p>Deletes the given foreign key from the table</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>index ($index_id)</h3>
<p>This method expects an index id as returned by the &quot;Alzabo::Create::Index-&gt;id&quot; method as its parameter.</p>
<p>The &quot;Alzabo::Create::Index&quot; object matching this id, if it exists in the table.</p>
<p>An &quot;Alzabo::Exception::Params&quot; exception is throws if the table does not contain the specified index.</p> <h3>has_index ($index_id)</h3>
<p>This method expects an index id as returned by the &quot;Alzabo::Create::Index-&gt;id&quot; method as its parameter.</p>
<p>Returns a boolean indicating whether the table has an index with the same id.</p> <h3>indexes</h3>
<p>Returns all the &quot;Alzabo::Create::Index&quot; objects for the table.</p> <h3>make_index</h3>
<p>Takes the same parameters as the &quot;Alzabo::Create::Index-&gt;new()&quot; method except for the &quot;table&quot; parameter, which is automatically added. The index object that is created is then added to the table.</p>
<p>Returns the new &quot;Alzabo::Create::Index&quot; object.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>add_index (&quot;Alzabo::Create::Index&quot; object)</h3>
<p>Adds the given index to the table.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>delete_index (&quot;Alzabo::Create::Index&quot; object)</h3>
<p>Deletes the specified index from the table.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>attributes</h3>
<p>A table's attributes are strings describing the table (for example, valid attributes in MySQL are thing like &quot;TYPE = INNODB&quot;.</p>
<p>Returns a list of strings.</p> <h3>has_attribute</h3>
<p>This method can be used to test whether or not a table has a particular attribute. By default, the check is case-insensitive.</p>
<ul> <li>attribute =&gt; $attribute</li> <li>case_sensitive =&gt; 0 or 1 (defaults to 0)</li>
</ul>
<p>Returns a boolean value indicating whether the table has this particular attribute.</p> <h3>set_attributes (@attributes)</h3>
<p>Sets the tables's attributes. These are strings describing the table (for example, valid attributes in MySQL are &quot;TYPE = INNODB&quot; or &quot;AUTO_INCREMENT = 100&quot;).</p>
<p>You can also set table constraints as attributes. Alzabo will generate correct SQL for both actual attributes and constraints.</p> <h3>add_attribute ($attribute)</h3>
<p>Add an attribute to the column's list of attributes.</p> <h3>delete_attribute ($attribute)</h3>
<p>Delete the given attribute from the column's list of attributes.</p>
<p>&quot;Alzabo::Exception::Params&quot;</p> <h3>former_name</h3>
<p>If the table's name has been changed since the last time the schema was instantiated, this method returns the table's previous name.</p> <h3>comment</h3>
<p>Returns the comment associated with the table object, if any.</p> <h3>set_comment ($comment)</h3>
<p>Set the comment for the table object.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
