---
title: "Alzabo::Create::Column(3)"
name: "alzabo-create-column"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-create-column/"
description: "Alzabo::Create::Column – Column objects for use in schema creation"
---

<p>Alzabo::Create::Column – Column objects for use in schema creation</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::Create::Column;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents a column. It holds data specific to a column. Additional data is held in a &quot;Alzabo::Create::ColumnDefinition&quot; object, which is used to allow two columns to share a type (which is good when two columns in different tables are related as it means that if the type of one is changed, the other is also.)</p> <h2>INHERITS FROM</h2>
<p>&quot;Alzabo::Column&quot;</p>
<p>Note: all relevant documentation from the superclass has been merged into this document.</p> <h2>METHODS</h2> <h3>new</h3>
<p>The constructor accepts the following parameters:</p>
<ul> <li>table =&gt; &quot;Alzabo::Create::Table&quot; object</li> <li>name =&gt; $name</li> <li>nullable =&gt; 0 or 1 (optional) <p>Defaults to false.</p> </li> <li>sequenced =&gt; 0 or 1 (optional) <p>Defaults to false.</p> </li> <li>default =&gt; $default (optional)</li> <li>default_is_raw =&gt; $boolean (optional) <p>If &quot;default_is_raw&quot; is true, then it will not be quoted when passed to the DBMS in SQL statements. This should be used to allow a default which is a function, like &quot;NOW()&quot;.</p> </li> <li>attributes =&gt; \@attributes (optional)</li> <li>length =&gt; $length (optional)</li> <li>precision =&gt; $precision (optional) <p>One of either ...</p> </li> <li>type =&gt; $type <p>... or ...</p> </li> <li>definition =&gt; &quot;Alzabo::Create::ColumnDefinition&quot; object</li> <li>comment =&gt; $comment <p>An optional comment.</p> </li>
</ul>
<p>It returns a new &quot;Alzabo::Create::Column&quot; object.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>type</h3>
<p>Returns the column's type as a string.</p> <h3>alter</h3>
<p>This method allows you to change a column's type, length, and precision as a single operation. It should be instead of calling &quot;set_type()&quot; followed by &quot;set_length()&quot;.</p>
<p>It takes the following parameters:</p>
<ul> <li>type =&gt; $type</li> <li>length =&gt; $length (optional)</li> <li>precision =&gt; $precision (optional)</li>
</ul>
<p>Throws: &quot;Alzabo::Exception::Params&quot;, &quot;Alzabo::Exception::RDBMSRules&quot;</p> <h3>set_type ($type)</h3>
<p>Sets the column's type.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;, &quot;Alzabo::Exception::RDBMSRules&quot;</p> <h3>set_table (&quot;Alzabo::Create::Table&quot; object)</h3>
<p>Sets the &quot;Alzabo::Create::Table&quot; object in which this column is located.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>name</h3>
<p>Returns the column's name as a string.</p> <h3>set_name ($name)</h3>
<p>Sets the column's name (a string).</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;, &quot;Alzabo::Exception::RDBMSRules&quot;</p> <h3>nullable</h3>
<p>Returns a boolean value indicating whether or not NULLs are allowed in this column.</p> <h3>set_nullable (0 or 1)</h3>
<p>Sets the nullability of the column (this determines whether nulls are allowed in the column or not). Must be 0 or 1.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>attributes</h3>
<p>A column's attributes are strings describing the column (for example, valid attributes in MySQL are 'UNSIGNED' or 'ZEROFILL'.</p>
<p>This method returns a list of strings of such strings.</p> <h3>has_attribute</h3>
<p>This method can be used to test whether or not a column has a particular attribute. By default, the check is case-insensitive.</p>
<p>It takes the following parameters:</p>
<ul> <li>attribute =&gt; $attribute</li> <li>case_sensitive =&gt; 0 or 1 (defaults to 0)</li>
</ul>
<p>It returns a boolean value indicating whether or not the column has this particular attribute.</p> <h3>set_attributes (@attributes)</h3>
<p>Sets the column's attributes. These are strings describing the column (for example, valid attributes in MySQL are &quot;PRIMARY KEY&quot; or &quot;AUTO_INCREMENT&quot;).</p>
<p>Throws: &quot;Alzabo::Exception::RDBMSRules&quot;</p> <h3>add_attribute ($attribute)</h3>
<p>Add an attribute to the column's list of attributes.</p>
<p>Throws: &quot;Alzabo::Exception::RDBMSRules&quot;</p> <h3>delete_attribute ($attribute)</h3>
<p>Delete the given attribute from the column's list of attributes.</p>
<p>Throws: Throws: &quot;Alzabo::Exception::Params&quot;, &quot;Alzabo::Exception::RDBMSRules&quot;</p> <h3>default</h3>
<p>Returns the default value of the column as a string, or undef if there is no default.</p> <h3>set_default ($default)</h3>
<p>Sets the column's default value.</p> <h3>length</h3>
<p>Returns the length attribute of the column, or undef if there is none.</p> <h3>precision</h3>
<p>Returns the precision attribute of the column, or undef if there is none.</p> <h3>set_length</h3>
<p>This method takes the following parameters:</p>
<ul> <li>length =&gt; $length</li> <li>precision =&gt; $precision (optional)</li>
</ul>
<p>This method sets the column's length and precision. The precision parameter is optional (though some column types may require it if the length is set).</p>
<p>Throws: &quot;Alzabo::Exception::RDBMSRules&quot;</p> <h3>sequenced</h3>
<p>The meaning of a sequenced column varies from one RDBMS to another. In those with sequences, it means that a sequence is created and that values for this column will be drawn from it for inserts into this table. In databases without sequences, the nearest analog for a sequence is used (in MySQL the column is given the AUTO_INCREMENT attribute, in Sybase the identity attribute).</p>
<p>In general, this only has meaning for the primary key column of a table with a single column primary key. Setting the column as sequenced means its value never has to be provided to when calling &quot;Alzabo::Runtime::Table-&gt;insert&quot;.</p>
<p>Returns a boolean value indicating whether or not this column is sequenced.</p> <h3>set_sequenced (0 or 1)</h3>
<p>Sets the value of the column's sequenced attribute.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;, &quot;Alzabo::Exception::RDBMSRules&quot;</p> <h3>is_primary_key</h3>
<p>Returns a boolean value indicating whether or not this column is part of its table's primary key.</p> <h3>is_numeric</h3>
<p>Returns a boolean value indicating whether the column is a numeric type column.</p> <h3>is_character</h3>
<p>Returns a boolean value indicating whether the column is a character type column.</p>
<p>This is true only for any columns which are defined to hold <i>text</i> data, regardless of size.</p> <h3>is_blob</h3>
<p>Returns a boolean value indicating whether the column is a blob column.</p>
<p>This is true for any columns defined to hold binary data, regardless of size.</p> <h3>definition</h3>
<p>The definition object is very rarely of interest. Use the &quot;type()&quot; method if you are only interested in the column's type.</p>
<p>This methods returns the &quot;Alzabo::Create::ColumnDefinition&quot; object which holds this column's type information.</p> <h3>set_definition (&quot;Alzabo::Create::ColumnDefinition&quot; object)</h3>
<p>Sets the &quot;Alzabo::Create::ColumnDefinition&quot; object which holds this column's type information.</p> <h3>former_name</h3>
<p>If the column's name has been changed since the last time the schema was instantiated, this method returns the column's previous name.</p> <h3>comment</h3>
<p>Returns the comment associated with the column object, if any.</p> <h3>set_comment ($comment)</h3>
<p>Set the comment for the column object.</p>
