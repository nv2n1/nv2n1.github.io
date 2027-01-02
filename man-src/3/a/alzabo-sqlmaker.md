---
title: "Alzabo::SQLMaker(3)"
name: "alzabo-sqlmaker"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-sqlmaker/"
description: "Alzabo::SQLMaker – Alzabo base class for RDBMS drivers"
---

<p>Alzabo::SQLMaker – Alzabo base class for RDBMS drivers</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::SQLMaker::MySQL;
  my $sql = Alzabo::SQLMaker::MySQL-&gt;new( driver =&gt; $driver_object );
  # or better yet
  my $sql = $runtime_schema-&gt;sqlmaker;</code></pre><h2>DESCRIPTION</h2>
<p>This is the base class for all Alzabo::SQLMaker modules. To instantiate a driver call this class's &quot;new&quot; method. See &quot;SUBCLASSING Alzabo::SQLMaker&quot; for information on how to make a driver for the RDBMS of your choice.</p> <h2>METHODS</h2> <h3>available</h3>
<p>Returns A list of names representing the available &quot;Alzabo::SQLMaker&quot; subclasses. Any one of these names would be appropriate as a parameter for the &quot;Alzabo::SQLMaker-&gt;load()&quot; method.</p> <h3>load</h3>
<p>Load the specified subclass.</p>
<p>This takes one parameter, the name of the RDBMS being used.</p>
<p>Throws: &quot;Alzabo::Exception::Eval&quot;</p> <h3>new</h3>
<p>This takes two parameters:</p>
<ul> <li>driver <p>The driver object being used by the schema.</p> </li> <li>quote_identifiers <p>A boolean value indicating whether or not identifiers should be quoted. This defaults to false.</p> </li>
</ul> <h2>GENERATING SQL</h2>
<p>This class can be used to generate SQL by calling methods that are the same as those used in SQL (&quot;select()&quot;, &quot;update()&quot;, etc.) in sequence, with the appropriate parameters.</p>
<p>There are four entry point methods, &quot;select()&quot;, &quot;insert()&quot;, &quot;update()&quot;, and &quot;delete()&quot;. Attempting to call any other method without first calling one of these is an error.</p> <h3>Entry Points</h3>
<p>These methods are called as class methods and return a new object.</p> <h3>select (&quot;Alzabo::Table&quot; and/or &quot;Alzabo::Column&quot; objects)</h3>
<p>This begins a select. The columns to be selected are the column(s) passed in, and/or the columns of the table(s) passed in as arguments.</p>
<p>Followed by:</p>

<p>&quot;from()&quot;</p><p>&quot;** function&quot;</p> <h3>insert</h3>
<p>Followed by:</p>

<p>&quot;into()&quot;</p> <h3>update (&quot;Alzabo::Table&quot;)</h3>
<p>Followed by:</p>

<p>&quot;set()&quot;</p> <h3>delete</h3>
<p>Followed by:</p>

<p>&quot;from()&quot;</p> <h3>Other Methods</h3>
<p>All of these methods return the object itself, making it possible to chain together method calls such as:</p>

<pre> Alzabo::SQLMaker-&gt;select($column)-&gt;from($table)-&gt;where($other_column, '&gt;', 2);
</pre> <h3>from (&quot;Alzabo::Table&quot; object, ...)</h3>
<p>The table(s) from which we are selecting data.</p>
<p>Follows:</p>

<p>&quot;select()&quot;</p><p>&quot;** function&quot;</p>
<p>&quot;delete()&quot;</p> <p>Followed by:</p>

<p>&quot;where()&quot;&quot;&gt;</p><p>&quot;order_by()&quot;</p> <p>Throws: &quot;Alzabo::Exception::SQL&quot;</p> <h3>where &lt;see below&gt;</h3>
<p>The first parameter to where must be an &quot;Alzabo::Column&quot; object or SQL function. The second is a comparison operator of some sort, given as a string. The third argument can be an &quot;Alzabo::Column&quot; object, a value (a number or string), or an &quot;Alzabo::SQLMaker&quot; object. The latter is treated as a subselect.</p>
<p>Values given as parameters will be properly quoted and escaped.</p>
<p>Some comparison operators allow additional parameters.</p>
<p>The &quot;BETWEEN&quot; comparison operator requires a fourth argument. This must be either an &quot;Alzabo::Column&quot; object or a value.</p>
<p>The &quot;IN&quot; and &lt;NOT IN&gt; operators allow any number of additional parameters, which may be &quot;Alzabo::Column&quot; objects, values, or &quot;Alzabo::SQLMaker&quot; objects.</p>
<p>Follows:</p>

<p>&quot;from()&quot;</p>
<p>Followed by:</p>

<p>&quot;and()&quot;</p><p>&quot;or()&quot;</p>
<p>&quot;order_by()&quot;</p> <p>Throws: &quot;Alzabo::Exception::SQL&quot;</p> <h3>and (same as &quot;where&quot;)</h3> <h3>or (same as &quot;where&quot;)</h3>
<p>These methods take the same parameters as the &quot;where()&quot;&quot;&gt; method.</p>
<p>Follows:</p>

<p>&quot;where()&quot;&quot;&gt;</p><p>&quot;and()&quot;</p>
<p>&quot;or()&quot;</p> <p>Followed by:</p>

<p>&quot;and()&quot;</p><p>&quot;or()&quot;</p>
<p>&quot;order_by()&quot;</p> <p>Throws: &quot;Alzabo::Exception::SQL&quot;</p> <h3>order_by (&quot;Alzabo::Column&quot; objects)</h3>
<p>Adds an &quot;ORDER BY&quot; clause to your SQL.</p>
<p>Follows:</p>

<p>&quot;from()&quot;</p><p>&quot;where()&quot;&quot;&gt;</p>
<p>&quot;and()&quot;</p>
<p>&quot;or()&quot;</p> <p>Followed by:</p>

<p>&quot;limit()&quot;</p>
<p>Throws: &quot;Alzabo::Exception::SQL&quot;</p> <h3>limit ($max, optional $offset)</h3>
<p>Specifies a limit on the number of rows to be returned. The offset parameter is optional.</p>
<p>Follows:</p>

<p>&quot;from()&quot;</p><p>&quot;where()&quot;&quot;&gt;</p>
<p>&quot;and()&quot;</p>
<p>&quot;or()&quot;</p>
<p>&quot;order_by()&quot;</p> 
<p>&quot;Alzabo::Exception::SQL&quot;</p> <h3>into (&quot;Alzabo::Table&quot; object, optional &quot;Alzabo::Column&quot; objects)</h3>
<p>Used to specify what table an insert is into. If column objects are given then it is expected that values will only be given for that object. Otherwise, it assumed that all columns will be specified in the &quot;values()&quot; method.</p>
<p>Follows:</p>

<p>&quot;insert()&quot;</p>
<p>Followed by:</p>

<p>&quot;values()&quot;</p>
<p>Throws: &quot;Alzabo::Exception::SQL&quot;</p> <h3>values (&quot;Alzabo::Column&quot; object =&gt; $value, ...)</h3>
<p>This method expects to recive an structured like a hash where the keys are &quot;Alzabo::Column&quot; objects and the values are the value to be inserted into that column.</p>
<p>Follows:</p>

<p>&quot;into()&quot;</p>
<p>Throws: &quot;Alzabo::Exception::SQL&quot;</p> <h3>set (&quot;Alzabo::Column&quot; object =&gt; $value, ...)</h3>
<p>This method'a parameter are exactly like those given to the &quot;values&quot; method.</p>
<p>Follows:</p>

<p>&quot;update()&quot;</p>
<p>Followed by:</p>

<p>&quot;where()&quot;&quot;&gt;</p>
<p>Throws: &quot;Alzabo::Exception::SQL&quot;</p> <h2>RETRIEVING SQL FROM THE OBJECT</h2> <h3>sql</h3>
<p>This method can be called at any time, though obviously it will not return valid SQL unless called at a natural end point. In the future, an exception may be thrown if called when the SQL is not in a valid state.</p>
<p>Returns the SQL generated so far as a string.</p> <h3>bind</h3>
<p>Returns an array reference containing the parameters to be bound to the SQL statement.</p> <h2>SUBCLASSING Alzabo::SQLMaker</h2>
<p>To create a subclass of &quot;Alzabo::SQLMaker&quot; for your particular RDBMS requires only that the virtual methods listed below be implemented.</p>
<p>In addition, you may choose to override any of the other methods described in this documentation. For example, the MySQL subclass override the &quot;_subselect()&quot; method because MySQL cannot support sub-selects.</p>
<p>Subclasses are also expected to offer for export various sets of functions matching SQL functions. See the &quot;Alzabo::SQLMaker::MySQL&quot; subclass implementation for details.</p> <h2>VIRTUAL METHODS</h2>
<p>The following methods must be implemented by the subclass:</p> <h3>limit</h3>
<p>See above for the definition of this method.</p> <h3>get_limit</h3>
<p>This method may return &quot;undef&quot; even if the &quot;limit()&quot; method was called. Some RDBMS's have special SQL syntax for &quot;LIMIT&quot; clauses. For those that don't support this, the &quot;Alzabo::Driver&quot; module takes a &quot;limit&quot; parameter.</p>
<p>The return value of this method can be passed in as that parameter.</p>
<p>If the RDBMS does not support &quot;LIMIT&quot; clauses, the return value is an array reference containing two values, the maximum number of rows allowed and the row offset (the first row that should be used).</p>
<p>If the RDBMS does support &quot;LIMIT&quot; clauses, then the return value is &quot;undef&quot;.</p> <h3>sqlmaker_id</h3>
<p>Returns the subclass's name. This should be something that can be passed to &quot;Alzabo::SQLMaker-&gt;load()&quot; as a parameter.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;dave@urth.org&gt;</p>
