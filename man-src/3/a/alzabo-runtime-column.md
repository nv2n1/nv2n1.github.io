---
title: "Alzabo::Runtime::Column(3)"
name: "alzabo-runtime-column"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-runtime-column/"
description: "Alzabo::Runtime::Column – Column objects"
---

<p>Alzabo::Runtime::Column – Column objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::Runtime::Column;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents a column. It holds data specific to a column.</p> <h2>INHERITS FROM</h2>
<p>&quot;Alzabo::Column&quot;</p>
<p>Note: all relevant documentation from the superclass has been merged into this document.</p> <h2>METHODS</h2> <h3>table</h3>
<p>Returns the table object to which this column belongs.</p> <h3>name</h3>
<p>Returns the column's name as a string.</p> <h3>nullable</h3>
<p>Returns a boolean value indicating whether or not NULLs are allowed in this column.</p> <h3>attributes</h3>
<p>A column's attributes are strings describing the column (for example, valid attributes in MySQL are 'UNSIGNED' or 'ZEROFILL'.</p>
<p>This method returns a list of strings of such strings.</p> <h3>has_attribute</h3>
<p>This method can be used to test whether or not a column has a particular attribute. By default, the check is case-insensitive.</p>
<p>It takes the following parameters:</p>
<ul> <li>attribute =&gt; $attribute</li> <li>case_sensitive =&gt; 0 or 1 (defaults to 0)</li>
</ul>
<p>It returns a boolean value indicating whether or not the column has this particular attribute.</p> <h3>type</h3>
<p>Returns the column's type as a string.</p> <h3>sequenced</h3>
<p>The meaning of a sequenced column varies from one RDBMS to another. In those with sequences, it means that a sequence is created and that values for this column will be drawn from it for inserts into this table. In databases without sequences, the nearest analog for a sequence is used (in MySQL the column is given the AUTO_INCREMENT attribute, in Sybase the identity attribute).</p>
<p>In general, this only has meaning for the primary key column of a table with a single column primary key. Setting the column as sequenced means its value never has to be provided to when calling &quot;Alzabo::Runtime::Table-&gt;insert&quot;.</p>
<p>Returns a boolean value indicating whether or not this column is sequenced.</p> <h3>default</h3>
<p>Returns the default value of the column as a string, or undef if there is no default.</p> <h3>default_is_raw</h3>
<p>Returns true if the default is intended to be provided to the DBMS as-is, without quoting, fore example &quot;NOW()&quot; or &quot;current_timestamp&quot;.</p> <h3>length</h3>
<p>Returns the length attribute of the column, or undef if there is none.</p> <h3>precision</h3>
<p>Returns the precision attribute of the column, or undef if there is none.</p> <h3>is_primary_key</h3>
<p>Returns a boolean value indicating whether or not this column is part of its table's primary key.</p> <h3>is_numeric</h3>
<p>Returns a boolean value indicating whether the column is a numeric type column.</p> <h3>is_integer</h3>
<p>Returns a boolean value indicating whether the column is a numeric type column.</p> <h3>is_floating_point</h3>
<p>Returns a boolean value indicating whether the column is a numeric type column.</p> <h3>is_character</h3>
<p>Returns a boolean value indicating whether the column is a character type column.</p>
<p>This is true only for any columns which are defined to hold <i>text</i> data, regardless of size.</p> <h3>is_date</h3>
<p>Returns a boolean value indicating whether the column is a date type column.</p> <h3>is_datetime</h3>
<p>Returns a boolean value indicating whether the column is a datetime type column.</p> <h3>is_time</h3>
<p>Returns a boolean value indicating whether the column is a time type column.</p> <h3>is_time_interval</h3>
<p>Returns a boolean value indicating whether the column is a time interval type column.</p> <h3>is_blob</h3>
<p>Returns a boolean value indicating whether the column is a blob column.</p>
<p>This is true for any columns defined to hold binary data, regardless of size.</p> <h3>generic_type</h3>
<p>This methods returns one of the following strings:</p>
<dl> 
<dt>integer</dt> 
 
<dt>floating_point</dt> 
 
<dt>character</dt> 
 
<dt>date</dt> 
 
<dt>datetime</dt> 
 
<dt>time</dt> 
 
<dt>blob</dt> 
 
<dt>unknown</dt> 

</dl> <h3>definition</h3>
<p>The definition object is very rarely of interest. Use the &quot;type()&quot; method if you are only interested in the column's type.</p>
<p>This methods returns the &quot;Alzabo::Runtime::ColumnDefinition&quot; object which holds this column's type information.</p> <h3>comment</h3>
<p>Returns the comment associated with the column object, if any.</p> <h3>alias</h3>
<p>Takes the following parameters:</p>
<dl> 
<dt>•</dt> 
<dd>as =&gt; $name</dd>
</dl>
<p>This method returns an object that can be used in calls to the table and schema &quot;select()&quot; methods in order to change the name given to the column if &quot;next_as_hash()&quot; is called on the &quot;Alzabo::DriverStatement&quot; returned by the aforementioned &quot;select()&quot; method.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
