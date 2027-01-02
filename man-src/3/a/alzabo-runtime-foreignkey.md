---
title: "Alzabo::Runtime::ForeignKey(3)"
name: "alzabo-runtime-foreignkey"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-runtime-foreignkey/"
description: "Alzabo::Runtime::ForeignKey – Foreign key objects"
---

<p>Alzabo::Runtime::ForeignKey – Foreign key objects</p> <h2>SYNOPSIS</h2>
<pre><code>  $fk-&gt;register_insert( $value_for_column );
  $fk-&gt;register_update( $new_value_for_column );
  $fk-&gt;register_delete( $row_being_deleted );</code></pre><h2>DESCRIPTION</h2>
<p>Objects in this class maintain referential integrity. This is really only useful when your RDBMS can't do this itself (like MySQL without InnoDB).</p> <h2>INHERITS FROM</h2>
<p>&quot;Alzabo::ForeignKey&quot;</p>
<p>Note: all relevant documentation from the superclass has been merged into this document.</p> <h2>METHODS</h2> <h3>table_from</h3> <h3>table_to</h3>
<p>Returns the relevant &quot;Alzabo::Runtime::Table&quot; object.</p> <h3>columns_from</h3> <h3>columns_to</h3>
<p>Returns the relevant &quot;Alzabo::Runtime::Column&quot; object(s) for the property as an array.</p> <h3>cardinality</h3>
<p>Returns a two element array containing the two portions of the cardinality of the relationship. Each portion will be either '1' or 'n'.</p> <h3>from_is_dependent</h3> <h3>to_is_dependent</h3>
<p>Returns a boolean value indicating whether there is a dependency from one table to the other.</p> <h3>is_one_to_one</h3> <h3>is_one_to_many</h3> <h3>is_many_to_one</h3>
<p>Returns a boolean value indicating what kind of relationship the object represents.</p> <h3>is_same_relationship_as ($fk)</h3>
<p>Given a foreign key object, this returns true if the two objects represent the same relationship. However, the two objects may represent the same relationship from different table's points of view.</p> <h3>register_insert ($new_value)</h3>
<p>This method takes the proposed column value for a new row and makes sure that it is valid based on relationship that this object represents.</p>
<p>Throws: &quot;Alzabo::Exception::ReferentialIntegrity&quot;</p> <h3>register_update ($new_value)</h3>
<p>This method takes the proposed new value for a column and makes sure that it is valid based on relationship that this object represents.</p>
<p>Throws: &quot;Alzabo::Exception::ReferentialIntegrity&quot;</p> <h3>register_delete (&quot;Alzabo::Runtime::Row&quot; object)</h3>
<p>Allows the foreign key to delete rows dependent on the row being deleted. Note, this can lead to a chain reaction of cascading deletions. You have been warned.</p>
<p>Throws: &quot;Alzabo::Exception::ReferentialIntegrity&quot;</p> <h3>id</h3>
<p>Returns a string uniquely identifying the foreign key.</p> <h3>comment</h3>
<p>Returns the comment associated with the foreign key object, if any.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
