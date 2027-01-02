---
title: "Jifty::DBI::Collection::Union(3)"
name: "jifty-dbi-collection-union"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-collection-union/"
description: "Jifty::DBI::Collection::Union – Deal with multiple Jifty::DBI::Collection result sets as one"
---

<p>Jifty::DBI::Collection::Union – Deal with multiple Jifty::DBI::Collection result sets as one</p> <h2>SYNOPSIS</h2>
<pre><code>  use Jifty::DBI::Collection::Union;
  my $U = new Jifty::DBI::Collection::Union;
  $U-&gt;add( $tickets1 );
  $U-&gt;add( $tickets2 );
  $U-&gt;GotoFirstItem;
  while (my $z = $U-&gt;Next) {
    printf "%5d %30.30s\n", $z-&gt;Id, $z-&gt;Subject;
  }</code></pre><h2>WARNING</h2>
<p>This module is still experimental.</p> <h2>DESCRIPTION</h2>
<p>Implements a subset of the Jifty::DBI::Collection methods, but enough to do iteration over a bunch of results. Useful for displaying the results of two unrelated searches (for the same kind of objects) in a single list.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Create a new Jifty::DBI::Collection::Union object. No arguments.</p> <h3>add COLLECTION</h3>
<p>Add Jifty::DBI::Collection object <i>COLLECTION</i> to the Union object.</p>
<p>It must be the same type as the first object added.</p> <h3>first</h3>
<p>Return the very first element of the Union (which is the first element of the first Collection). Also reset the current pointer to that element.</p> <h3>next</h3>
<p>Return the next element in the Union.</p> <h3>last</h3>
<p>Returns the last item</p> <h3>count</h3>
<p>Returns the total number of elements in the union collection</p> <h3>goto_first_item</h3>
<p>Starts the recordset counter over from the first item. the next time you call &quot;next&quot;, you'll get the first item returned by the database, as if you'd just started iterating through the result set.</p> <h3>goto_item</h3>
<p>Unlike &quot;goto_item&quot; in Jifty::DBI::Collection, Union only supports going to the first item in the collection.</p> <h3>is_last</h3>
<p>Returns true if the current row is the last record in the set.</p> <h3>items_array_ref</h3>
<p>Return a reference to an array containing all objects found by this search.</p>
<p>Will destroy any positional state.</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2004 Robert Spier</p>
<p>All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Jifty::DBI, Jifty::DBI::Collection</p>
