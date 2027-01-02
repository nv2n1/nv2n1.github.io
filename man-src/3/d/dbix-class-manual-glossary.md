---
title: "DBIx::Class::Manual::Glossary(3)"
name: "dbix-class-manual-glossary"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-manual-glossary/"
description: "DBIx::Class::Manual::Glossary – Clarification of terms used."
---

<p>DBIx::Class::Manual::Glossary – Clarification of terms used.</p> <h2>INTRODUCTION</h2>
<p>This document lists various terms used in DBIx::Class and attempts to explain them.</p> <h2>DBIx::Class TERMS</h2> <h3>DB schema</h3>
<p>Refers to a single physical schema within an RDBMS. Synonymous with the terms 'database', for MySQL; and 'schema', for most other RDBMS(s).</p>
<p>In other words, it's the 'xyz' _thing_ you're connecting to when using any of the following DSN(s):</p>

<pre>  dbi:DriverName:xyz@hostname:port
  dbi:DriverName:database=xyz;host=hostname;port=port
</pre> <h3>Inflation</h3>
<p>The act of turning database row data into objects in language-space. DBIx::Class result classes can be set up to inflate your data into perl objects which more usefully represent their contents. For example: DBIx::Class::InflateColumn::DateTime for datetime or timestamp column data.</p>
<p>See also DBIx::Class::InflateColumn.</p> <h3>Deflation</h3>
<p>The opposite of &quot;Inflation&quot;. Existing perl objects that represent column values can be passed to DBIx::Class methods to store into the database. For example a DateTime object can be automatically deflated into a datetime string for insertion.</p>
<p>See DBIx::Class::InflateColumn and other modules in that namespace.</p> <h3>ORM</h3>
<p>Object-relational mapping, or Object-relationship modelling. Either way it's a method of mapping the contents of database tables (rows), to objects in programming-language-space. DBIx::Class is an ORM.</p> <h3>Relationship</h3>
<p>In DBIx::Class a relationship defines the connection between exactly two tables. The relationship condition lists the columns in each table that contain the same values. It is used to output an SQL JOIN condition between the tables.</p> <h3>Relationship bridge</h3>
<p>A relationship bridge, such as &quot;many_to_many&quot; defines an accessor to retrieve row contents across multiple relationships.</p>
<p>The difference between a bridge and a relationship is, that the bridge cannot be used to &quot;join&quot; tables in a &quot;search&quot;, instead its component relationships must be used.</p> <h3>Schema</h3>
<p>A Schema object represents your entire table collection, plus the connection to the database. You can create one or more schema objects, connected to various databases, with various users, using the same set of table &quot;Result Class&quot; definitions.</p>
<p>At least one DBIx::Class::Schema class is needed per database.</p> <h3>Result Class</h3>
<p>A Result class defines both a source of data (usually one per table), and the methods that will be available in the &quot;Result&quot; objects created using that source.</p>
<p>One Result class is needed per data source (table, view, query) used in your application, they should inherit from DBIx::Class::Core.</p>
<p>See also: DBIx::Class::Manual::ResultClass</p> <h3>ResultSource</h3>
<p>ResultSource objects represent the source of your data, these are sometimes (incorrectly) called table objects.</p>
<p>ResultSources do not need to be directly created, a ResultSource instance is created for each &quot;Result Class&quot; in your &quot;Schema&quot;, by the proxied methods &quot;table&quot; and &quot;add_columns&quot;.</p>
<p>See also: &quot;METHODS&quot; in DBIx::Class::ResultSource</p> <h3>ResultSet</h3>
<p>This is an object representing a set of conditions to filter data. It can either be an entire table, or the results of a query. The actual data is not held in the ResultSet, it is only a description of how to fetch the data.</p>
<p>See also: &quot;METHODS&quot; in DBIx::Class::ResultSet</p> <h3>Result</h3>
<p>Result objects contain your actual data. They are returned from ResultSet objects. These are sometimes (incorrectly) called row objects, including older versions of the DBIC documentation.</p>
<p>See also: DBIx::Class::Manual::ResultClass</p> <h3>Row</h3>
<p>See Result.</p> <h3>Object</h3>
<p>See Result.</p> <h3>Record</h3>
<p>See Result.</p> <h3>prefetch</h3>
<p>Similar to a join, except the related result objects are fetched and cached for future use, instead of used directly from the ResultSet. This allows you to jump to different relationships within a Result without worrying about generating a ton of extra SELECT statements.</p> <h2>SQL TERMS</h2> <h3>CRUD</h3>
<p>Create, Read, Update, Delete. A general concept of something that can do all four operations (INSERT, SELECT, UPDATE, DELETE), usually at a row-level.</p> <h3>Join</h3>
<p>This is an SQL keyword, it is used to link multiple tables in one SQL statement. This enables us to fetch data from more than one table at once, or filter data based on content in another table, without having to issue multiple SQL queries.</p> <h3>Normalisation</h3>
<p>A normalised database is a sane database. Each table contains only data belonging to one concept, related tables refer to the key field or fields of each other. Some links to webpages about normalisation can be found in the FAQ.</p> <h3>Related data</h3>
<p>In SQL, related data actually refers to data that are normalised into the same table. (Yes. DBIC does mis-use this term.)</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
