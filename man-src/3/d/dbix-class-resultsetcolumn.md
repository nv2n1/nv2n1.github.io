---
title: "DBIx::Class::ResultSetColumn(3)"
name: "dbix-class-resultsetcolumn"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-resultsetcolumn/"
description: "DBIx::Class::ResultSetColumn – A convenience class used to perform operations on a specific column of a resultset."
---

<pre>  DBIx::Class::ResultSetColumn - helpful methods for messing
  with a single column of the resultset
</pre> <h2>SYNOPSIS</h2>
<pre><code>  $rs = $schema-&gt;resultset('CD')-&gt;search({ artist =&gt; 'Tool' });
  $rs_column = $rs-&gt;get_column('year');
  $max_year = $rs_column-&gt;max; #returns latest year</code></pre><h2>DESCRIPTION</h2>
<p>A convenience class used to perform operations on a specific column of a resultset.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $obj = DBIx::Class::ResultSetColumn-&gt;new($rs, $column);
</pre>
<p>Creates a new resultset column object from the resultset and column passed as params. Used internally by &quot;get_column&quot; in DBIx::Class::ResultSet.</p> <h3>as_query</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: \[ $sql, @bind_values ]</dt> 

</dl>
<p>Returns the SQL query and bind vars associated with the invocant.</p>
<p>This is generally used as the RHS for a subquery.</p> <h3>next</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: $value</dt> 

</dl>
<p>Returns the next value of the column in the resultset (or &quot;undef&quot; if there is none).</p>
<p>Much like &quot;next&quot; in DBIx::Class::ResultSet but just returning the one value.</p> <h3>all</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: @values</dt> 

</dl>
<p>Returns all values of the column in the resultset (or &quot;undef&quot; if there are none).</p>
<p>Much like &quot;all&quot; in DBIx::Class::ResultSet but returns values rather than result objects.</p> <h3>reset</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: $self</dt> 

</dl>
<p>Resets the underlying resultset's cursor, so you can iterate through the elements of the column again.</p>
<p>Much like &quot;reset&quot; in DBIx::Class::ResultSet.</p> <h3>first</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: $value</dt> 

</dl>
<p>Resets the underlying resultset and returns the next value of the column in the resultset (or &quot;undef&quot; if there is none).</p>
<p>Much like &quot;first&quot; in DBIx::Class::ResultSet but just returning the one value.</p> <h3>single</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: $value</dt> 

</dl>
<p>Much like &quot;single&quot; in DBIx::Class::ResultSet fetches one and only one column value using the cursor directly. If additional rows are present a warning is issued before discarding the cursor.</p> <h3>min</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: $lowest_value</dt> 

</dl>

<pre>  my $first_year = $year_col-&gt;min();
</pre>
<p>Wrapper for -&gt;func. Returns the lowest value of the column in the resultset (or &quot;undef&quot; if there are none).</p> <h3>min_rs</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: $resultset</dt> 

</dl>

<pre>  my $rs = $year_col-&gt;min_rs();
</pre>
<p>Wrapper for -&gt;func_rs for function <b>MIN()</b>.</p> <h3>max</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: $highest_value</dt> 

</dl>

<pre>  my $last_year = $year_col-&gt;max();
</pre>
<p>Wrapper for -&gt;func. Returns the highest value of the column in the resultset (or &quot;undef&quot; if there are none).</p> <h3>max_rs</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: $resultset</dt> 

</dl>

<pre>  my $rs = $year_col-&gt;max_rs();
</pre>
<p>Wrapper for -&gt;func_rs for function <b>MAX()</b>.</p> <h3>sum</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: $sum_of_values</dt> 

</dl>

<pre>  my $total = $prices_col-&gt;sum();
</pre>
<p>Wrapper for -&gt;func. Returns the sum of all the values in the column of the resultset. Use on varchar-like columns at your own risk.</p> <h3>sum_rs</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: $resultset</dt> 

</dl>

<pre>  my $rs = $year_col-&gt;sum_rs();
</pre>
<p>Wrapper for -&gt;func_rs for function <b>SUM()</b>.</p> <h3>func</h3>
<dl> 
<dt>Arguments: $function</dt> 
 
<dt>Return Value: $function_return_value</dt> 

</dl>

<pre>  $rs = $schema-&gt;resultset(&quot;CD&quot;)-&gt;search({});
  $length = $rs-&gt;get_column('title')-&gt;func('LENGTH');
</pre>
<p>Runs a query using the function on the column and returns the value. Produces the following SQL:</p>

<pre>  SELECT LENGTH( title ) FROM cd me
</pre> <h3>func_rs</h3>
<dl> 
<dt>Arguments: $function</dt> 
 
<dt>Return Value: $resultset</dt> 

</dl>
<p>Creates the resultset that func() uses to run its query.</p> <h3>throw_exception</h3>
<p>See &quot;throw_exception&quot; in DBIx::Class::Schema for details.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
