---
title: "Alzabo::Create::ColumnDefinition(3)"
name: "alzabo-create-columndefinition"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-create-columndefinition/"
description: "Alzabo::Create::ColumnDefinition – Column definition object for schema creation"
---

<p>Alzabo::Create::ColumnDefinition – Column definition object for schema creation</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::Create::ColumnDefinition;</code></pre><h2>DESCRIPTION</h2>
<p>This object holds information on a column that might need to be shared with another column. The reason this class exists is that if a column is a key in two or more tables, then some of the information related to that column should change automatically in multiple places whenever it changes at all. Right now this is only type ('VARCHAR', 'NUMBER', etc) and length/precision information. This object also has an 'owner', which is the column which created it.</p> <h2>INHERITS FROM</h2>
<p>&quot;Alzabo::ColumnDefinition&quot;</p>
<p>Note: all relevant documentation from the superclass has been merged into this document.</p> <h2>METHODS</h2> <h3>new</h3>
<p>This method takes the following parameters:</p>
<ul> <li>owner =&gt; &quot;Alzabo::Create::ColumnDefinition&quot; object</li> <li>type =&gt; $type</li>
</ul>
<p>It returns a new &quot;Alzabo::Create::ColumnDefinition&quot; object.</p> <h3>alter</h3>
<p>See the &quot;Alzabo::Column-&gt;alter()&quot; method for details.</p> <h3>type</h3>
<p>Returns the object's type as a string.</p> <h3>set_type ($string)</h3>
<p>Sets the object's type.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;, &quot;Alzabo::Exception::RDBMSRules&quot;</p> <h3>length</h3>
<p>Returns the length attribute of the column, or undef if there is none.</p> <h3>precision</h3>
<p>Returns the precision attribute of the column, or undef if there is none.</p> <h3>set_length</h3>
<p>This method takes the following parameters:</p>
<ul> <li>length =&gt; $length</li> <li>precision =&gt; $precision (optional)</li>
</ul>
<p>Sets the column's length and precision. The precision parameter is optional (though some column types may require it if the length is set).</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;, &quot;Alzabo::Exception::RDBMSRules&quot;</p> <h3>owner</h3>
<p>Returns the &quot;Alzabo::Create::Column&quot; object that owns this definitions (the column that created it).</p>
