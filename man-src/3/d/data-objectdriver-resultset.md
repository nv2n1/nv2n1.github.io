---
title: "Data::ObjectDriver::ResultSet(3)"
name: "data-objectdriver-resultset"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-objectdriver-resultset/"
description: "Data::ObjectDriver::ResultSet – Manage a DB query"
---

<p>Data::ObjectDriver::ResultSet – Manage a DB query</p> <h2>SYNOPSIS</h2>
<pre><code>    # Get a resultset object for Object::Widget, which inherits from
    # Data::ObjectDriver::BaseObject
    my $result = Object::Widget-&gt;result($terms, $args);
    $result-&gt;add_term({color =&gt; 'blue'});
    $result-&gt;add_limit(10);
    $result-&gt;add_offset(100);
    while (my $widget = $result-&gt;next) {
        # Do stuff with $widget
    }</code></pre><h2>DESCRIPTION</h2>
<p>This object is returned by the 'result' method found in the Data::ObjectDriver::BaseObject class. This object manages a query and the resulting data. It allows additional search terms and arguments to be added and will not submit the query until a method that returns data is called. By passing this object around code in multiple places can alter the query easily until the data is needed.</p>
<p>Once a method returning data is called (next, count, etc) the query is submitted to the database and the returned data is managed by the ResultSet object like an iterator.</p> <h2>METHODS</h2> <h3>$result_set = $class-&gt;result($terms, $args)</h3>
<p>This method is actually defined in Data::ObjectDriver::BaseObject but it is the way a new ResultSet object is created.</p>
<p>Arguments:</p>
<dl> 
<dt><i>$terms</i><i></i> - A hashref. Same format as the first argument to Data::ObjectDriver::DBI::search</dt> 
 
<dt><i>$args</i><i></i> - A hashref. Same format as the second argument to Data::ObjectDriver::DBI::search</dt> 

</dl>
<p>Return value:</p>
<p>This method returns a Data::ObjectDriver::ResultSet object</p> <h3>$new_result = Data::ObjectDriver::ResultSet-&gt;iterator(\@data)</h3>
<p>Create a new result set object that takes existing data and operates only as an iterator, without any of the query management.</p>
<p>Arguments:</p>
<dl> 
<dt>$data - An array ref of data elements</dt> 

</dl>
<p>Return value:</p>
<p>A Data::ObjectDriver::ResultSet object</p> <h3>add_constraint</h3>
<p>Apply a constraint to the result. The format of the two arguments is the same as for Data::ObjectDriver::DBI::search</p>
<p>Arguments:</p>
<dl> 
<dt>$terms - A hashref of object fields and values constraining them. Same as first parameter to <i>result</i> method.</dt> 
 
<dt>$args - A hashref of values that affect the returned data, such as limit and sort by. Same as first parameter to <i>result</i> method.</dt> 

</dl>
<p>; Return value : Returns <i>1</i> if successful and <i>0</i> otherwise</p>
<p>; Notes : Do we fail if called after we've retrieved the result set? Ignore it? Requery?</p>
<p>; Example</p>

<pre>  $res-&gt;add_constraint({object_id =&gt; $id}, {limit =&gt; 100})
</pre> <h3>add_term</h3>
<p>Apply a single search term to the result. Equivalent to:</p>

<pre>  $res-&gt;add_constraint($terms)
</pre>
<p>Arguments:</p>
<dl> 
<dt>$terms - A hashref of object fields and values constraining them</dt> 

</dl>
<p>; Return value : Returns <i>1</i> if successful and <i>0</i> otherwise</p>
<p>; Notes : Same question as for <i>add_constraint</i></p>
<p>; Example</p>

<pre>  $res-&gt;add_term({object_id =&gt; $id})
</pre> <h3>clear_term</h3>
<p>Clear a single search term from the result.</p>
<p>Arguments:</p>
<dl> 
<dt>@terms - An array of term names to clear</dt> 

</dl>
<p>; Return value : Returns <i>1</i> if successful and <i>0</i> otherwise</p>
<p>; Notes : <i>none</i></p>
<p>; Example</p>

<pre>  $res-&gt;clear_term(qw(limit offset))
</pre> <h3>add_limit</h3>
<p>Apply a limit to the result. Equivalent to:</p>

<pre>  $res-&gt;add_constraint({}, {limit =&gt; $limit})
</pre>
<p>Arguments:</p>
<dl> 
<dt>$limit - A scalar numeric value giving the limit of the number of objects returned</dt> 

</dl>
<p>; Return value : Returns <i>1</i> if successful and <i>0</i> otherwise</p>
<p>; Notes :</p>
<p>; Example</p>

<pre>  $res-&gt;add_limit(100)
</pre> <h3>clear_limit</h3>
<p>Clear any limit value in the result.</p>
<p>Arguments:</p>
<dl> 
<dt><i>none</i></dt> 

</dl>
<p>; Return value : Returns <i>1</i> if successful and <i>0</i> otherwise</p>
<p>; Notes : <i>None</i></p>
<p>; Example</p>

<pre>  $res-&gt;clear_limit
</pre> <h3>add_offset</h3>
<p>Add an offset for the results returned. Result set must also have a limit set at some point.</p>
<p>Arguments:</p>
<dl> 
<dt>$offset - A scalar numeric value giving the offset for the first object returned</dt> 

</dl>
<p>; Return value : Returns <i>1</i> if successful and <i>0</i> otherwise</p>
<p>; Notes : <i>none</i></p>
<p>; Example</p>

<pre>  $res-&gt;add_offset(5_000)
</pre> <h3>clear_offset</h3>
<p>Clear any offset value in the result.</p>
<p>Arguments:</p>
<dl> 
<dt><i>none</i></dt> 

</dl>
<p>; Return value : Returns <i>1</i> if successful and <i>0</i> otherwise</p>
<p>; Notes :</p>
<p>; Example</p>

<pre>  $res-&gt;clear_offset
</pre> <h3>add_order</h3>
<p>Add a sort order for the results returned.</p>
<p>Arguments:</p>
<dl> 
<dt>[0] = $order = <i> - A scalar string value giving the sort order for the results, one of ascend or descend</i></dt> 

</dl>
<p>; Return value : Returns <i>1</i> if successful and <i>0</i> otherwise</p>
<p>; Notes : &gt;none''</p>
<p>; Example</p>

<pre>  $res-&gt;add_order('ascend')
</pre> <h3>clear_order</h3>
<p>Clear any offset value in the result.</p>
<p>Arguments:</p>
<dl> 
<dt><i>none</i></dt> 

</dl>
<p>; Return value : Returns <i>1</i> if successful and <i>0</i> otherwise</p>
<p>; Notes : <i>none</i></p>
<p>; Example</p>

<pre>  $res-&gt;clear_order
</pre> <h3>index</h3>
<p>Return the current index into the result set.</p>
<p>Arguments:</p>
<dl> 
<dt><i>none</i></dt> 

</dl>
<p>; Return value : An integer giving the zero based index of the current element in the result set.</p>
<p>; Notes : <i>none</i></p>
<p>; Example</p>

<pre>  $idx = $res-&gt;index;
</pre> <h3>next</h3>
<p>Retrieve the next item in the resultset</p>
<p>Arguments:</p>
<dl> 
<dt><i>none</i></dt> 

</dl>
<p>; Return value : The next object or undef if past the end of the result set</p>
<p>; Notes : Calling this method will force a DB query. All subsequent calls to <i>curr</i> will return this object</p>
<p>; Example</p>

<pre>  $obj = $res-&gt;next;
</pre> <h3>peek_next</h3>
<p>Retrieve the next item in the resultset WITHOUT advancing the cursor.</p>
<p>Arguments:</p>
<dl> 
<dt><i>none</i></dt> 

</dl>
<p>; Return value : The next object or undef if past the end of the result set</p>
<p>; Notes : Calling this method will force a DB query. All subsequent calls to <i>curr</i> will return this object</p>
<p>; Example</p>

<pre>  while ($bottle = $res-&gt;next){
      if ($bottle-&gt;type eq 'Bud Light'
          &amp;&amp; $res-&gt;peek_next-&gt;type eq 'Chimay'){
          $bottle-&gt;pass; #don't spoil my palate
      }else{
          $bottle-&gt;drink;
      }
  }
</pre> <h3>prev</h3>
<p>Retrieve the previous item in the result set</p>
<p>Arguments:</p>
<dl> 
<dt><i>none</i></dt> 

</dl>
<p>; Return value : The previous object or undef if before the beginning of the result set</p>
<p>; Notes : All subsequent calls to <i>curr</i> will return this object</p>
<p>; Example</p>

<pre>  $obj = $res-&gt;prev;
</pre> <h3>curr</h3>
<p>Retrieve the current item in the result set. This item is set by calls to <i>next</i> and <i>prev</i></p>
<p>Arguments:</p>
<dl> 
<dt><i>none</i></dt> 

</dl>
<p>; Return value : The current object or undef if past the boundaries of the result set</p>
<p>; Notes : <i>none</i></p>
<p>; Example</p>

<pre>  $obj = $res-&gt;curr
</pre> <h3>slice</h3>
<p>Return a slice of the result set. This is logically equivalent to setting a limit and offset and then retrieving all the objects via <i>-</i>next&gt;. If you call <i>slice</i> and then call <i>next</i>, you will get <i>undef</i> and additionally <i>is_finished</i> will be true.</p>
<p>Arguments:</p>
<dl> 
<dt>$from - Scalar integer giving the start of the slice range</dt> 
 
<dt>$to - Scalar integer giving the end of the slice range</dt> 

</dl>
<p>; Return value : An array of objects</p>
<p>; Notes : Objects are index from 0 just like perl arrays.</p>
<p>; Example</p>

<pre>  my @objs = $res-&gt;slice(0, 20)
</pre> <h3>count</h3>
<p>Get the count of the items in the result set.</p>
<p>Arguments:</p>
<dl> 
<dt><i>none</i></dt> 

</dl>
<p>; Return value : A scalar count of the number of items in the result set</p>
<p>; Notes : This will cause a <b>count()</b> query on the database if the result set hasn't been retrieved yet. If the result set has been retrieved it will just return the number of objects stored in the result set object.</p>
<p>; Example</p>

<pre>  $num = $res-&gt;count
</pre> <h3>is_finished</h3>
<p>Returns whether we've arrived at the end of the result set</p>
<p>Arguments:</p>
<dl> 
<dt><i>none</i></dt> 

</dl>
<p>; Return value : Returns <i>1</i> if we are finished iterating though the result set and <i>0</i> otherwise</p>
<p>; Notes : <i>none</i></p>
<p>; Example</p>

<pre>  while (not $res-&gt;is_finished) {
      my $obj = $res-&gt;next;
      # Stuff ...
  }
</pre> <h3>dod_debug</h3>
<p>Set this and you'll see $Data::ObjectDriver::DEBUG output when I go to get the results.</p> <h3>rewind</h3>
<p>Move back to the start of the iterator for this instance of results of a query.</p> <h3>first</h3>
<p>Returns the first object in the result set.</p>
<p>Arguments:</p>
<dl> 
<dt><i>none</i></dt> 

</dl>
<p>; Return value : The first object in the result set</p>
<p>; Notes : Resets the current cursor so that calls to <i>curr</i> return this value.</p>
<p>; Example</p>

<pre>  $obj = $res-&gt;first
</pre> <h3>last</h3>
<p>Returns the last object in the result set.</p>
<p>Arguments:</p>
<dl> 
<dt><i>none</i></dt> 

</dl>
<p>; Return value : The last object in the result set</p>
<p>; Notes : Resets the current cursor so that calls to <i>curr</i> return this value.</p>
<p>; Example</p>

<pre>  $obj = $res-&gt;last
</pre> <h3>is_last</h3>
<p>Returns 1 if the cursor is on the last row of the result set, 0 if it is not.</p>
<p>Arguments:</p>
<dl> 
<dt><i>none</i></dt> 

</dl>
<p>; Return value : Returns <i>1</i> if the cursor is on the last row of the result set, <i>0</i> if it is not.</p>
<p>; Example</p>

<pre>  if ( $res-&gt;is_last ) {
     ## do some stuff
  }
</pre>
