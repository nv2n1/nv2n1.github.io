---
title: "DBIx::SearchBuilder::SchemaGenerator(3)"
name: "dbix-searchbuilder-schemagenerator"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-searchbuilder-schemagenerator/"
description: "DBIx::SearchBuilder::SchemaGenerator – Generate table schemas from DBIx::SearchBuilder records"
---

<h3>new HANDLE</h3>
<p>Creates a new &quot;DBIx::SearchBuilder::SchemaGenerator&quot; object. The single required argument is a &quot;DBIx::SearchBuilder::Handle&quot;.</p>
<p>Adds a new model class to the SchemaGenerator. Model should either be an object of a subclass of &quot;DBIx::SearchBuilder::Record&quot;, or the name of such a subclass; in the latter case, &quot;AddModel&quot; will instantiate an object of the subclass.</p>
<p>The model must define the instance methods &quot;Schema&quot; and &quot;Table&quot;.</p>
<p>Returns true if the model was added successfully; returns a false &quot;Class::ReturnValue&quot; error otherwise.</p>
<p>Returns a list of SQL statements (as strings) to create tables for all of the models added to the SchemaGenerator.</p>
<p>Returns a string containing a sequence of SQL statements to create tables for all of the models added to the SchemaGenerator.</p>
<p>Takes an object of a subclass of DBIx::SearchBuilder::Record; returns a new &quot;DBIx::DBSchema::Table&quot; object corresponding to the model.</p>
<p>Takes in a string and returns it as a Class::ReturnValue error object.</p> <h2>NAME</h2>
<p>DBIx::SearchBuilder::SchemaGenerator - Generate table schemas from DBIx::SearchBuilder records</p> <h2>SYNOPSIS</h2>
<pre><code>    use DBIx::SearchBuilder::SchemaGenerator;</code></pre>
