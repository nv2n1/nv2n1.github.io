---
title: "DBIx::SearchBuilder::Union(3)"
name: "dbix-searchbuilder-union"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-searchbuilder-union/"
description: "DBIx::SearchBuilder::Union – Deal with multiple SearchBuilder result sets as one"
---

<p>DBIx::SearchBuilder::Union – Deal with multiple SearchBuilder result sets as one</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBIx::SearchBuilder::Union;
  my $U = new DBIx::SearchBuilder::Union;
  $U-&gt;add( $tickets1 );
  $U-&gt;add( $tickets2 );
  $U-&gt;GotoFirstItem;
  while (my $z = $U-&gt;Next) {
    printf "%5d %30.30s\n", $z-&gt;Id, $z-&gt;Subject;
  }</code></pre><h2>WARNING</h2>
<p>This module is still experimental.</p> <h2>DESCRIPTION</h2>
<p>Implements a subset of the DBIx::SearchBuilder collection methods, but enough to do iteration over a bunch of results. Useful for displaying the results of two unrelated searches (for the same kind of objects) in a single list.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Create a new DBIx::SearchBuilder::Union object. No arguments.</p> <h3>add $sb</h3>
<p>Add a searchbuilder result (collection) to the Union object.</p>
<p>It must be the same type as the first object added.</p> <h3>First</h3>
<p>Return the very first element of the Union (which is the first element of the first Collection). Also reset the current pointer to that element.</p> <h3>Next</h3>
<p>Return the next element in the Union.</p> <h3>Last</h3>
<p>Returns the last item</p> <h3>Count</h3>
<p>Returns the total number of elements in the Union'ed Collection</p> <h3>GotoFirstItem</h3>
<p>Starts the recordset counter over from the first item. the next time you call Next, you'll get the first item returned by the database, as if you'd just started iterating through the result set.</p> <h3>IsLast</h3>
<p>Returns true if the current row is the last record in the set.</p> <h3>ItemsArrayRef</h3>
<p>Return a reference to an array containing all objects found by this search.</p>
<p>Will destroy any positional state.</p>
