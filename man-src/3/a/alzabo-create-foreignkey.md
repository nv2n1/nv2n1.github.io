---
title: "Alzabo::Create::ForeignKey(3)"
name: "alzabo-create-foreignkey"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-create-foreignkey/"
description: "Alzabo::Create::ForeignKey – Foreign key objects for schema creation."
---

<p>Alzabo::Create::ForeignKey – Foreign key objects for schema creation.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::Create::ForeignKey;</code></pre><h2>DESCRIPTION</h2>
<p>A foreign key is an object defined by several properties. It represents a relationship from a column or columns in one table to a column or columns in another table.</p>
<p>This relationship is defined by its cardinality (one to one, one to many, or many to one) and its dependencies (whether or not table X is dependent on table Y, and vice versa).</p>
<p>Many to many relationships are not allowed. However, you may indicate such a relationship when using the Alzabo::Create::Schema-&gt;add_relation method method, and it will create the necessary intermediate linking table for you.</p> <h2>INHERITS FROM</h2>
<p>&quot;Alzabo::ForeignKey&quot;</p>
<p>Note: all relevant documentation from the superclass has been merged into this document.</p> <h2>METHODS</h2> <h3>new</h3>
<p>The constructor takes the following parameters:</p>
<ul> <li>columns_from =&gt; &quot;Alzabo::Create::Column&quot; object(s)</li> <li>columns_to =&gt; &quot;Alzabo::Create::Column&quot; object(s) <p>These two parameters may be either a single column or a reference to an array columns. The number of columns in the two parameters must match.</p> </li> <li>cardinality =&gt; [1, 1], [1, 'n'], or ['n', 1]</li> <li>from_is_dependent =&gt; $boolean</li> <li>to_is_dependent =&gt; $boolean</li> <li>comment =&gt; $comment <p>An optional comment.</p> </li>
</ul>
<p>It returns a new &quot;Alzabo::Create::ForeignKey&quot; object.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>table_from</h3> <h3>table_to</h3>
<p>Returns the relevant &quot;Alzabo::Create::Table&quot; object.</p> <h3>columns_from</h3> <h3>columns_to</h3>
<p>Returns the relevant &quot;Alzabo::Create::Column&quot; object(s) for the property as an array.</p> <h3>column_pairs</h3>
<p>Returns an array of array references. The references are to two column array of &quot;Alzabo::Create::Column&quot; objects. These two columns correspond in the tables being linked together.</p> <h3>set_columns_from (&quot;Alzabo::Create::Column&quot; object(s))</h3>
<p>Sets the column(s) that the relation is from. This can be either a single column object or a reference to an array of column objects.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>set_columns_to (&quot;Alzabo::Create::Column&quot; object(s))</h3>
<p>Sets the column(s) that the relation is to. This can be either a single column object or a reference to an array of column objects.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>cardinality</h3>
<p>Returns a two element array containing the two portions of the cardinality of the relationship. Each portion will be either '1' or 'n'.</p> <h3>from_is_dependent</h3> <h3>to_is_dependent</h3>
<p>Returns a boolean value indicating whether there is a dependency from one table to the other.</p> <h3>is_one_to_one</h3> <h3>is_one_to_many</h3> <h3>is_many_to_one</h3>
<p>Returns a boolean value indicating what kind of relationship the object represents.</p> <h3>set_cardinality (\@cardinality) see above for details</h3>
<p>Sets the cardinality of the foreign key.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>set_from_is_dependent ($boolean)</h3>
<p>Indicates whether or not the first table in the foreign key is dependent on the other (i.e. whether the 'from' table is dependent on the 'to' table).</p> <h3>set_to_is_dependent ($boolean)</h3>
<p>Indicates whether or not the second table in the foreign key is dependent on the other (i.e. whether the 'to' table is dependent on the 'from' table).</p> <h3>id</h3>
<p>Returns a string uniquely identifying the foreign key.</p> <h3>is_same_relationship_as ($fk)</h3>
<p>Given a foreign key object, this returns true if the two objects represent the same relationship. However, the two objects may represent the same relationship from different table's points of view.</p> <h3>comment</h3>
<p>Returns the comment associated with the foreign key object, if any.</p> <h3>set_comment ($comment)</h3>
<p>Sets the comment for the foreign key object.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
