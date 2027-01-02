---
title: "Alzabo::ColumnDefinition(3)"
name: "alzabo-columndefinition"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-columndefinition/"
description: "Alzabo::ColumnDefinition – Holds the type attribute for a column"
---

<p>Alzabo::ColumnDefinition – Holds the type attribute for a column</p> <h2>SYNOPSIS</h2>
<pre><code>  my $def = $column-&gt;definition;
  print $def-&gt;type;</code></pre><h2>DESCRIPTION</h2>
<p>This object holds information on a column that might need to be shared with another column. The reason for this is that if a column is a key in two or more tables, then some of the information related to that column should change automatically for all tables (and all columns) whenever it is changed anywhere. Right now this is only type ('VARCHAR', 'NUMBER', etc) information. This object also has an 'owner', which is the column which created it.</p> <h2>METHODS</h2> <h3>type</h3>
<p>Returns the object's type as a string.</p> <h3>length</h3>
<p>Returns the length attribute of the column, or undef if there is none.</p> <h3>precision</h3>
<p>Returns the precision attribute of the column, or undef if there is none.</p> <h3>owner</h3>
<p>Returns the &quot;Alzabo::Column&quot; object that owns this definitions (the column that created it).</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
