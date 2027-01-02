---
title: "Alzabo::Runtime::JoinCursor(3)"
name: "alzabo-runtime-joincursor"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-runtime-joincursor/"
description: "Alzabo::Runtime::JoinCursor – Cursor that returns arrays of \"Alzabo::Runtime::Row\" objects"
---

<p>Alzabo::Runtime::JoinCursor – Cursor that returns arrays of &quot;Alzabo::Runtime::Row&quot; objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::Runtime::JoinCursor;
  my $cursor = $schema-&gt;join( tables =&gt; [ $foo, $bar ],
                              where =&gt; [ $foo-&gt;column('foo_id'), '=', 1 ] );
  while ( my @rows = $cursor-&gt;next )
  {
      print $rows[0]-&gt;select('foo'), "\n";
      print $rows[1]-&gt;select('bar'), "\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>Objects in this class are used to return arrays of Alzabo::Runtime::Row objects when requested. The cursor does not preload objects but rather creates them on demand, which is much more efficient. For more details on the rational please see the RATIONALE FOR CURSORS section in Alzabo::Design.</p> <h2>INHERITS FROM</h2>
<p>&quot;Alzabo::Runtime::Cursor&quot;</p> <h2>METHODS</h2> <h3>next</h3>
<p>Returns the next array of &quot;Alzabo::Runtime::Row&quot; objects or an empty list if no more are available.</p>
<p>If an individual row could not be fetched, then the array may contain some &quot;undef&quot; values. For outer joins, this is normal behavior, but for regular joins, this probably indicates a data error.</p> <h3>all_rows</h3>
<p>This method fetches all the rows available from the current point onwards. This means that if there are five set of rows that will be returned when the object is created and you call &quot;next()&quot; twice, calling &quot;all_rows()&quot; after it will only return three sets.</p>
<p>The return value is an array of array references. Each of these references represents a single set of rows as they would be returned from the &quot;next&quot; method.</p> <h3>reset</h3>
<p>Resets the cursor so that the next &quot;next()&quot; call will return the first row of the set.</p> <h3>count</h3>
<p>Returns the number of rowsets returned by the cursor so far.</p> <h3>next_as_hash</h3>
<p>Returns the next rows in a hash, where the hash keys are the table names and the hash values are the row object. If a table has been included in the join via an outer join, then it is only included in the hash if there is a row for that table.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
