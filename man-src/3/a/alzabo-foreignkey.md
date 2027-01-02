---
title: "Alzabo::ForeignKey(3)"
name: "alzabo-foreignkey"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-foreignkey/"
description: "Alzabo::ForeignKey – Foreign key (relation) objects"
---

<p>Alzabo::ForeignKey – Foreign key (relation) objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::ForeignKey;
  foreach my $fk ($table-&gt;foreign_keys)
  {
      print $fk-&gt;cardinality;
  }</code></pre><h2>DESCRIPTION</h2>
<p>A foreign key is an object defined by several properties. It represents a relationship from a column or columns in one table to a column or columns in another table.</p>
<p>This relationship is defined by its cardinality (one to one, one to many, or many to one) and its dependencies (whether or not table X is dependent on table Y, and vice versa).</p>
<p>Many to many relationships are not allowed. However, you may indicate such a relationship when using the Alzabo::Create::Schema-&gt;add_relation method method, and it will create the necessary intermediate linking table for you.</p> <h2>METHODS</h2> <h3>table_from</h3> <h3>table_to</h3>
<p>Returns the relevant &quot;Alzabo::Table&quot; object.</p> <h3>columns_from</h3> <h3>columns_to</h3>
<p>Returns the relevant &quot;Alzabo::Column&quot; object(s) for the property as an array.</p> <h3>column_pairs</h3>
<p>Returns an array of array references. The references are to two column array of &quot;Alzabo::Column&quot; objects. These two columns correspond in the tables being linked together.</p> <h3>cardinality</h3>
<p>Returns a two element array containing the two portions of the cardinality of the relationship. Each portion will be either '1' or 'n'.</p> <h3>from_is_dependent</h3> <h3>to_is_dependent</h3>
<p>Returns a boolean value indicating whether there is a dependency from one table to the other.</p> <h3>is_one_to_one</h3> <h3>is_one_to_many</h3> <h3>is_many_to_one</h3>
<p>Returns a boolean value indicating what kind of relationship the object represents.</p> <h3>is_same_relationship_as ($fk)</h3>
<p>Given a foreign key object, this returns true if the two objects represent the same relationship. However, the two objects may represent the same relationship from different table's points of view.</p> <h3>id</h3>
<p>Returns a string uniquely identifying the foreign key.</p> <h3>comment</h3>
<p>Returns the comment associated with the foreign key object, if any.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
