---
title: "Alzabo::Runtime::RowCursor(3)"
name: "alzabo-runtime-rowcursor"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-runtime-rowcursor/"
description: "Alzabo::Runtime::RowCursor – Cursor that returns \"Alzabo::Runtime::Row\" objects"
---

<p>Alzabo::Runtime::RowCursor – Cursor that returns &quot;Alzabo::Runtime::Row&quot; objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::Runtime::RowCursor;
  my $cursor = $schema-&gt;table('foo')-&gt;all_rows;
  while ( my $row = $cursor-&gt;next )
  {
      print $row-&gt;select('foo'), "\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>Objects in this class are used to return &quot;Alzabo::Runtime::Row&quot; objects for queries. The cursor does not preload objects but creates them on demand, which is much more efficient. For more details on the rational please see the RATIONALE FOR CURSORS section in Alzabo::Design.</p> <h2>INHERITS FROM</h2>
<p>&quot;Alzabo::Runtime::Cursor&quot;</p> <h2>METHODS</h2> <h3>next</h3>
<p>Returns the next &quot;Alzabo::Runtime::Row&quot; object or undef if no more are available.</p> <h3>all_rows</h3>
<p>Returns all the rows available from the current point onwards. This means that if there are five rows that will be returned when the object is created and you call &quot;next&quot; twice, calling all_rows after it will only return three.</p> <h3>reset</h3>
<p>Resets the cursor so that the next &quot;next&quot; call will return the first row of the set.</p> <h3>count</h3>
<p>Returns the number of rows returned by the cursor so far.</p> <h3>next_as_hash</h3>
<p>Return the next row in a hash, where the hash key is the table name and the hash value is the row object.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
