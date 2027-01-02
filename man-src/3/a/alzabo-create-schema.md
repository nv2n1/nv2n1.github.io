---
title: "Alzabo::Create::Schema(3)"
name: "alzabo-create-schema"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-create-schema/"
description: "Alzabo::Create::Schema – Schema objects for schema creation"
---

<p>Alzabo::Create::Schema – Schema objects for schema creation</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::Create::Schema;</code></pre><h2>DESCRIPTION</h2>
<p>This class represents the whole schema. It contains table objects, which in turn contain columns, indexes, etc. It contains methods that act globally on the schema, including methods to save it to disk, create itself in an RDBMS, create relationships between tables, etc.</p> <h3>Instantiation</h3>
<p>Every schema keeps track of whether it has been instantiated or not. A schema that is instantiated is one that exists in an RDBMS backend. This can be done explicitly by calling the schema's &quot;create()&quot; method. It is also implicitly set when a schema is created as the result of reverse engineering.</p>
<p>The most important effect of instantiation is that once a schema is instantiated, the way it generates SQL for itself changes. Before it is instantiated, if you ask it to generate SQL via the &quot;make_sql()&quot; the method, it will generate the set of SQL statements that are needed to create the schema from scratch.</p>
<p>After it is instantiated, the schema will instead generate the SQL necessary to convert the version in the RDBMS backend to match the object's current state. This can be thought of as a SQL 'diff'.</p>
<p>While this feature is quite useful, it can be confusing too. The most surprising aspect of this is that if you create a schema via reverse engineering and then call the &quot;make_sql()&quot; method, you will not get any SQL. This is because the schema knows that it is instantiated and it also knows that it is the same as the version in the RDBMS, so no SQL is necessary.</p>
<p>You can use the &quot;set_instantiated()&quot; method method to change whether or not the schem thinks it is instantiated.</p> <h2>INHERITS FROM</h2>
<p>&quot;Alzabo::Schema&quot;</p>
<p>Note: all relevant documentation from the superclass has been merged into this document.</p> <h2>METHODS</h2> <h3>Constructors</h3> <h3>new</h3>
<p>This constructor takes the following parameters:</p>
<ul> <li>name =&gt; $name <p>This is the name of the schema, and will be the name of the database in the RDBMS.</p> </li> <li>rdbms =&gt; $rdbms <p>This is a string identifying the RDBMS. The allowed values are returned from the &quot;Alzabo::RDBMSRules-&gt;available&quot; method. These are values such as 'MySQL', 'PostgreSQL', etc.</p> </li>
</ul>
<p>It returns a new &quot;Alzabo::Create::Schema&quot; object.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;, &quot;Alzabo::Exception::System&quot;</p> <h3>load_from_file</h3>
<p>This constructor takes the following parameters:</p>
<dl> 
<dt>•</dt> 
<dd>name =&gt; $schema_name</dd>
</dl>
<p>Returns a schema object previously saved to disk, as specified by the &quot;name&quot; parameters.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;, &quot;Alzabo::Exception::System&quot;</p> <h3>reverse_engineer</h3>
<p>Attempts to connect to a database and instantiate a new schema object based on information in the specified database. The returned object will have its instantiated value set to true so that subsequent changes will lead to SQL diffs, as opposed to SQL to create the database from scratch.</p>
<p>The schema object returned by this method will have its instantiated attribute set as true.</p>
<p>It takes the following parameters:</p>
<ul> <li>name =&gt; $name <p>The name of the database with which to connect.</p> </li> <li>rdbms =&gt; $rdbms <p>See the &quot;new&quot; method documentation for an explanation of this parameter.</p> </li>
</ul>
<p>In addition, this method takes any parameters that can be used when connecting to the RDBMS, including &quot;user&quot;, &quot;password&quot;, &quot;host&quot;, and &quot;port&quot;.</p>
<p>Returns a new &quot;Alzabo::Create::Schema&quot; object.</p> <h3>Other Methods</h3> <h3>name</h3>
<p>Returns a string containing the name of the schema.</p> <h3>set_name ($name)</h3>
<p>Changes the schema name. Since schemas are saved on disk with filenames based on the schema name, this deletes the files for the old name. Call &quot;save_to_file()&quot; immediately afterwards if you want to make sure you have a copy of the schema saved.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;, &quot;Alzabo::Exception::RDBMSRules&quot;, &quot;Alzabo::Exception::System&quot;</p> <h3>table ($name)</h3>
<p>Returns an &quot;Alzabo::Create::Table&quot; object representing the specified table.</p>
<p>An &quot;Alzabo::Exception::Params&quot; exception is throws if the schema does not contain the table.</p> <h3>tables (@optional_list)</h3>
<p>If no arguments are given, this method returns a list of all &quot;Alzabo::Create::Table&quot; objects in the schema, or in a scalar context the number of such tables. If one or more arguments are given, returns a list of table objects with those names, in the same order given (or the number of such tables in a scalar context, but this isn't terribly useful).</p>
<p>An &quot;Alzabo::Exception::Params&quot; exception is throws if the schema does not contain one or more of the specified tables.</p> <h3>has_table ($name)</h3>
<p>Returns a boolean value indicating whether the table exists in the schema.</p> <h3>make_table</h3>
<p>This method makes a new table and adds it to the schema, the parameters given are passed directly to the &quot;Alzabo::Create::Table-&gt;new()&quot; method. The &quot;schema&quot; parameter is filled in automatically.</p>
<p>If a &quot;before&quot; or &quot;after&quot; parameter is given then the &quot;move_table()&quot; method will be called to move the new table to the appropriate position.</p>
<p>Returns a new &quot;Alzabo::Create::Table&quot; object.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;, &quot;Alzabo::Exception::RDBMSRules&quot;</p> <h3>delete_table (&quot;Alzabo::Create::Table&quot; object)</h3>
<p>Removes the given table from the schema. This method will also delete all foreign keys in other tables that point at the given table.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>add_table</h3>
<p>Add a table to the schema.</p>
<p>This methods takes the following parameters:</p>
<ul> <li>table =&gt; &quot;Alzabo::Create::Table&quot; object</li> <li>after =&gt; &quot;Alzabo::Create::Table&quot; object (optional) <p>... or ...</p> </li> <li>before =&gt; &quot;Alzabo::Create::Table&quot; object (optional)</li>
</ul>
<p>Returns a new &quot;Alzabo::Create::Table&quot; object.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>move_table</h3>
<p>Allows you to change the order of the tables as they are stored in the schema.</p>
<p>This method takes the following parameters:</p>
<ul> <li>table =&gt; &quot;Alzabo::Create::Table&quot; object <p>The table to move.</p> <p>and either ...</p> </li> <li>before =&gt; &quot;Alzabo::Create::Table&quot; object <p>Move the table before this table</p> <p>... or ...</p> </li> <li>after =&gt; &quot;Alzabo::Create::Table&quot; object <p>Move the table after this table.</p> </li>
</ul>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>add_relationship</h3>
<p>Creates a relationship between two tables. This involves creating &quot;Alzabo::Create::ForeignKey&quot; objects in both tables. If the &quot;columns_from&quot; and &quot;columns_to&quot; parameters are not specified then the schema object attempts to calculate the proper values for these attributes.</p>
<p>To do this, Alzabo attempts to determine the dependencies of the tables. If you have specified a cardinality of 1..1, or n..1, in cases where both tables are independent, or where they are both dependent then the &quot;table_from&quot; is treated as being the dependent table for the purposes of determining</p>
<p>If no columns with the same names exist in the other table, then columns with those names will be created. Otherwise, &quot;add_relationship()&quot; changes the dependent columns so that their &quot;Alzabo::Create::ColumnDefinition&quot; objects are the same as the columns in the table upon which they are dependent, meaning that changes to the type of one column affects both at the same time.</p>
<p>If you want to make a multi-column relationship, the assumption is that the order of the columns is significant. In other words, the first column in the &quot;columns_from&quot; parameter should correspond to the first column in hte &quot;columns_to&quot; parameter and so on.</p>
<p>The number of columns given in &quot;columns_from&quot; and &quot;columns_to&quot; must be the same except when creating a many to many relationship.</p>
<p>If the cardinality is many to many then a new table will be created to link the two tables together. This table will contain the primary keys of both the tables passed into this function. It will contain foreign keys to both of these tables as well, and these tables will be linked to this new table.</p>
<p>This method takes the following parameters:</p>
<ul> <li>table_from =&gt; &quot;Alzabo::Create::Table&quot; object (optional if columns_from is provided)</li> <li>table_to =&gt; &quot;Alzabo::Create::Table&quot; object (optional if columns_to is provided)</li> <li>columns_from =&gt; &quot;Alzabo::Create::Column&quot; object (optional if table_from is provided)</li> <li>columns_to =&gt; &quot;Alzabo::Create::Column&quot; object (optional if table_to is provided)</li> <li>cardinality =&gt; [1, 1], [1, 'n'], ['n', 1], or ['n', 'n']</li> <li>name =&gt; $name <p>If provided, and if the specified cardinality requires the creation of a linking table, this string will be used to name that linking table. Otherwise, the new table's name will be synthesized from the names of those it's linking.</p> </li> <li>from_is_dependent =&gt; $boolean</li> <li>to_is_dependent =&gt; $boolean</li> <li>comment =&gt; $comment</li>
</ul>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>create</h3>
<p>This method causes the schema to connect to the RDBMS, create a new database if necessary, and then execute whatever SQL is necessary to make that database match the current state of the schema object. If the schema has been instantiated previously, then it will generate the SQL necessary to change the database. This may be destructive (dropping tables, columns, etc) so be careful. This will cause the schema to be marked as instantiated.</p>
<p>Wherever possible, existing data will be preserved.</p>
<p>This method takes any parameters that can be used when connecting to the RDBMS, including &quot;schema_name&quot;, &quot;user&quot;, &quot;password&quot;, &quot;host&quot;, and &quot;port&quot;.</p>
<p>If a &quot;schema_name&quot; parameter is given, then this will be the name given to the schema in the RDBMS.</p>
<p><b>Warning</b>: Every time you call &quot;create()&quot; or &quot;sync_backend()&quot;, the schema will consider itself to have been instantiated. This will affect how schema diffs are generated. After this, you will almost certainly need to use &quot;sync_backend()&quot; to sync the RDBMS schema, since the schema's internal notion of it's state may be incorrect.</p> <h3>instantiated</h3>
<p>Returns a boolean value indicating whether the schema has been created in an RDBMS backend, otherwise it is false.</p> <h3>set_instantiated ($bool)</h3>
<p>Set the schema's instantiated attribute as true or false.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>make_sql</h3>
<p>Returns an array containing the SQL statements necessary to either create the database from scratch or update the database to match the schema object. See the &quot;create()&quot; method for more details.</p> <h3>drop</h3>
<p>Drops the database/schema from the RDBMS. This will cause the schema to be marked as not instantiated. This method does not delete the Alzabo files from disk. To do this, call the &quot;delete()&quot; method.</p>
<p>This method takes any parameters that can be used when connecting to the RDBMS, including &quot;schema_name&quot;, &quot;user&quot;, &quot;password&quot;, &quot;host&quot;, and &quot;port&quot;.</p>
<p>Throws: &quot;Alzabo::Exception::Driver&quot;</p> <h3>sync_backend</h3>
<p>This method will look at the schema as it exists in the RDBMS backend, and make any changes that are necessary in order to make this backend schema match the Alzabo schema object. If there is no corresponding schema in the RDBMS backend, then this method is equivalent to the &quot;create()&quot; method.</p>
<p>After this method is called, the schema will be considered to be instantiated.</p>
<p>This method will never be perfect because some RDBMS backends alter table definitions as they are created. For example, MySQL has default column &quot;lengths&quot; for all of its integer columns. Alzabo tries to account for these.</p>
<p>In the end, this means that Alzabo may never think that a schema in the RDBMS exactly matches the state of the Alzabo schema object. Even immediately after running this method, running it again may still cause it to execute SQL commands. Fortunately, the SQL it generates will not cause anything to break.</p>
<p>This method takes any parameters that can be used when connecting to the RDBMS, including &quot;schema_name&quot;, &quot;user&quot;, &quot;password&quot;, &quot;host&quot;, and &quot;port&quot;.</p>
<p>Throws: &quot;Alzabo::Exception::Driver&quot;</p> <h3>sync_backend_sql</h3>
<p>If there is no corresponding schema in the RDBMS backend, then this method returns the SQL necessary to create the schema from scratch.</p>
<p>This method takes any parameters that can be used when connecting to the RDBMS, including &quot;schema_name&quot;, &quot;user&quot;, &quot;password&quot;, &quot;host&quot;, and &quot;port&quot;.</p>
<p>Throws: &quot;Alzabo::Exception::Driver&quot;</p> <h3>delete</h3>
<p>Removes the schema object from disk. It does not delete the database from the RDBMS. To do this you must call the &quot;drop&quot; method first.</p>
<p>Throws: &quot;Alzabo::Exception::System&quot;</p> <h3>clone</h3>
<p>This method creates a new object identical to the one that the method was called on, except that this new schema has a different name, it does not yet exist on disk, its instantiation attribute is set to false.</p>
<p>It takes the following parameters:</p>
<dl> 
<dt>•</dt> 
<dd>name =&gt; $name</dd>
</dl>
<p>This method returns a new Alzabo::Create::Schema object.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;, &quot;Alzabo::Exception::RDBMSRules&quot;</p> <h3>save_to_file</h3>
<p>Saves the schema to a file on disk.</p>
<p>Throws: &quot;Alzabo::Exception::System&quot;</p> <h3>runtime_clone</h3>
<p>Returns a new &quot;Alzabo::Runtime::Schema&quot; object based on the current schema.</p> <h3>is_saved</h3>
<p>Returns true if the schema has been saved to disk.</p> <h3>begin_work</h3>
<p>Starts a transaction. Calls to this function may be nested and it will be handled properly.</p> <h3>rollback</h3>
<p>Rollback a transaction.</p> <h3>commit</h3>
<p>Finishes a transaction with a commit. If you make multiple calls to &quot;begin_work()&quot;, make sure to call this method the same number of times.</p> <h3>run_in_transaction ( sub { code... } )</h3>
<p>This method takes a subroutine reference and wraps it in a transaction.</p>
<p>It will preserve the context of the caller and returns whatever the wrapped code would have returned.</p> <h3>driver</h3>
<p>Returns the &quot;Alzabo::Driver&quot; object for the schema.</p> <h3>rules</h3>
<p>Returns the &quot;Alzabo::RDBMSRules&quot; object for the schema.</p> <h3>sqlmaker</h3>
<p>Returns the &quot;Alzabo::SQLMaker&quot; object for the schema.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
