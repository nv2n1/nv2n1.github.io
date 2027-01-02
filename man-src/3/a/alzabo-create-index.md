---
title: "Alzabo::Create::Index(3)"
name: "alzabo-create-index"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-create-index/"
description: "Alzabo::Create::Index – Index objects for schema creation"
---

<p>Alzabo::Create::Index – Index objects for schema creation</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::Create::Index;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an index on a table. Indexes consist of columns and optional prefixes for each column. The prefix specifies how many characters of the columns should be indexes (the first X chars). Some RDBMS's do not have a concept of index prefixes. Not all column types are likely to allow prefixes though this depends on the RDBMS. The order of the columns is significant.</p> <h2>INHERITS FROM</h2>
<p>&quot;Alzabo::Index&quot;</p>
<p>Note: all relevant documentation from the superclass has been merged into this document.</p> <h2>METHODS</h2> <h3>new</h3>
<p>The constructor takes the following parameters:</p>
<ul> <li>table =&gt; &quot;Alzabo::Create::Table&quot; object <p>The table that this index is indexing.</p> </li> <li>columns =&gt; [ &quot;Alzabo::Create::Column&quot; object, .. ]</li> <li>columns =&gt; [ { column =&gt; &quot;Alzabo::Create::Column&quot; object, <br/> prefix =&gt; $prefix }, <br/> repeat as needed ... <br/> ] <p>This parameter indicates which columns that are being indexed. It can either be an array reference of column objects, or an array reference of hash references, each with a key called column and one called prefix.</p> <p>The prefix key is optional.</p> </li> <li>unique =&gt; $boolean <p>Indicates whether or not this is a unique index.</p> </li> <li>fulltext =&gt; $boolean <p>Indicates whether or not this is a fulltext index.</p> </li> <li>function =&gt; $string <p>This can be used to create a function index where supported. The value of this parameter should be the full function, with column names, such as &quot;LCASE( username )&quot;.</p> <p>The &quot;columns&quot; parameter should include all the columns used in the function.</p> </li>
</ul>
<p>Returns a new &quot;Alzabo::Create::Index&quot; object.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;, &quot;Alzabo::Exception::RDBMSRules&quot;</p> <h3>table</h3>
<p>Returns the &quot;Alzabo::Create::Table&quot; object to which the index belongs.</p> <h3>columns</h3>
<p>Returns an ordered list of the &quot;Alzabo::Create::Column&quot; objects that are being indexed.</p> <h3>add_column</h3>
<p>Adds a column to the index.</p>
<p>This method takes the following parameters:</p>
<ul> <li>column =&gt; &quot;Alzabo::Create::Column&quot; object</li> <li>prefix =&gt; $prefix (optional)</li>
</ul>
<p>Throws: &quot;Alzabo::Exception::Params&quot;, &quot;Alzabo::Exception::RDBMSRules&quot;</p> <h3>delete_column (&quot;Alzabo::Create::Column&quot; object)</h3>
<p>Deletes the given column from the index.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;, &quot;Alzabo::Exception::RDBMSRules&quot;</p> <h3>prefix (&quot;Alzabo::Create::Column&quot; object)</h3>
<p>A column prefix is, to the best of my knowledge, a MySQL specific concept, and as such cannot be set when using an RDBMSRules module for a different RDBMS. However, it is important enough for MySQL to have the functionality be present. It allows you to specify that the index should only look at a certain portion of a field (the first N characters). This prefix is required to index any sort of BLOB column in MySQL.</p>
<p>This method returns the prefix for the column in the index. If there is no prefix for this column in the index, then it returns undef.</p> <h3>set_prefix</h3>
<p>This method takes the following parameters:</p>
<ul> <li>column =&gt; &quot;Alzabo::Create::Column&quot; object</li> <li>prefix =&gt; $prefix</li>
</ul>
<p>Throws: &quot;Alzabo::Exception::Params&quot;, &quot;Alzabo::Exception::RDBMSRules&quot;</p> <h3>unique</h3>
<p>Returns a boolean value indicating whether the index is a unique index.</p> <h3>set_unique ($boolean)</h3>
<p>Sets whether or not the index is a unique index.</p> <h3>fulltext</h3>
<p>Returns a boolean value indicating whether the index is a fulltext index.</p> <h3>set_fulltext ($boolean)</h3>
<p>Set whether or not the index is a fulltext index.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;, &quot;Alzabo::Exception::RDBMSRules&quot;</p> <h3>register_column_name_change</h3>
<p>This method takes the following parameters:</p>
<ul> <li>column =&gt; &quot;Alzabo::Create::Column&quot; object <p>The column (with the new name already set).</p> </li> <li>old_name =&gt; $old_name</li>
</ul>
<p>This method is called by the table object which owns the index when a column name changes. You should never need to call this yourself.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>id</h3>
<p>The id is generated from the table, column and prefix information for the index. This is useful as a canonical name for a hash key, for example.</p>
<p>Returns a string that is the id which uniquely identifies the index in this schema.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
