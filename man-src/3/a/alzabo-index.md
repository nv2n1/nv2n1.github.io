---
title: "Alzabo::Index(3)"
name: "alzabo-index"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-index/"
description: "Alzabo::Index – Index objects"
---

<p>Alzabo::Index – Index objects</p> <h2>SYNOPSIS</h2>
<pre><code>  foreach my $i ($table-&gt;indexes)
  {
     foreach my $c ($i-&gt;columns)
     {
        print $c-&gt;name;
        print '(' . $i-&gt;prefix($c) . ')' if $i-&gt;prefix($c);
    }
 }</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an index on a table. Indexes consist of columns and optional prefixes for each column. The prefix specifies how many characters of the columns should be indexes (the first X chars). Some RDBMS's do not have a concept of index prefixes. Not all column types are likely to allow prefixes though this depends on the RDBMS. The order of the columns is significant.</p> <h2>METHODS</h2> <h3>columns</h3>
<p>Returns an ordered list of the &quot;Alzabo::Column&quot; objects that are being indexed.</p> <h3>prefix (&quot;Alzabo::Column&quot; object)</h3>
<p>A column prefix is, to the best of my knowledge, a MySQL specific concept, and as such cannot be set when using an RDBMSRules module for a different RDBMS. However, it is important enough for MySQL to have the functionality be present. It allows you to specify that the index should only look at a certain portion of a field (the first N characters). This prefix is required to index any sort of BLOB column in MySQL.</p>
<p>This method returns the prefix for the column in the index. If there is no prefix for this column in the index, then it returns undef.</p> <h3>unique</h3>
<p>Returns a boolean value indicating whether the index is a unique index.</p> <h3>fulltext</h3>
<p>Returns a boolean value indicating whether the index is a fulltext index.</p> <h3>function</h3>
<p>For function indexes, this returns the function being indexed.</p> <h3>id</h3>
<p>The id is generated from the table, column and prefix information for the index. This is useful as a canonical name for a hash key, for example.</p>
<p>Returns a string that is the id which uniquely identifies the index in this schema.</p> <h3>table</h3>
<p>Returns the &quot;Alzabo::Table&quot; object to which the index belongs.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
