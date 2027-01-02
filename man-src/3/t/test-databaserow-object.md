---
title: "Test::DatabaseRow::Object(3)"
name: "test-databaserow-object"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-databaserow-object/"
description: "Test::DatabaseRow::Object – examine database rows"
---

<p>Test::DatabaseRow::Object – examine database rows</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::More tests =&gt; 1;
  use Test::DatabaseRow::Object;
 
  # setup the test
  my $tdr = Test::DatabaseRow::Object-&gt;new(
    sql_and_bind =&gt; "SELECT * FROM contacts WHERE cid = '123'",
    tests        =&gt; [ name =&gt; "trelane" ],
  );
  # do the test and get a result back
  my $result_object = $tdr-&gt;tests_ok();
  # have those results render to Test::Builder
  $result_object-&gt;pass_to_test_builder("my database test");</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the underlying functionality of &quot;Test::DatabaseRow&quot;.</p> <h3>Accessors</h3>
<p>These are the read only accessors of the object. They may be (optionally) set at object creation time by passing their name and value to the constructor.</p>
<p>Each accessor may be queried by prefixing its name with the &quot;has_&quot; to determine if it has been set or not.</p>
<dl> 
<dt>db_results</dt> 
<dd>An arrayref of hashrefs, each representing a row returned from the database. Each key in the hashref should be the column name and the value the corresponding field's value. This datastructure is identical to that. <p>If this accessor is not passed then it will be populated on first use by executing the contents of &quot;sql_and_bind&quot; against the passed &quot;dbh&quot;.</p> </dd> 
<dt>db_results_dumped</dt> 
<dd>A string representation of the database results. <p>If this accessor is not passed then it will be populated on first use by using Test::Builder's explain function on &quot;db_results&quot;</p> </dd> 
<dt>sql_and_bind</dt> 
<dd>The SQL and bind variables to execute if no results were passed into the db_results hash. This should be an arrayref containing the SQL as the first element and the bind values as further values. <p>This accessor will automatically coerce a simple scalar passed in into a single</p> <p>If this accessor is not passed then it will be populated on first use by building SQL from the &quot;where&quot; and &quot;table&quot; accessors.</p> </dd> 
<dt>dbh</dt> 
<dd>The database handle used to execute the SQL statement in &quot;sql_and_bind&quot; if no &quot;db_results&quot; were passed.</dd> 
<dt>table</dt> 
<dd>The table name used to build the SQL query if no value is passed to &quot;sql_and_bind&quot;. String.</dd> 
<dt>where</dt> 
<dd>The data structure used to build the where clause of the SQL query if no value is passed to &lt;sql_and_bind&gt;. <p>This accessor value should be a hashref of hashrefs, with the outer keys being the SQL comparison operator, the inner keys being the field names and the inner values being the values to match against. For example:</p>  <pre>  { 
    '='    =&gt; { first =&gt; &quot;Fred&quot;, last =&gt; &quot;Flintstone&quot;, },
    'like' =&gt; { address =&gt; &quot;%Bedrock%&quot; },
  }
    </pre> <p>Values of &quot;undef&quot; will automatically converted into checks for NULLs.</p> <p>This accessor automatically coerces array refs that are passed into a pure equals hashref. For example:</p>  <pre>  [ foo =&gt; &quot;bar&quot;, bazz =&gt; &quot;buzz&quot; ]
    </pre> <p>Will be coerced into:</p>  <pre>  { &quot;=&quot; =&gt; { foo =&gt; &quot;bar&quot;, bazz =&gt; &quot;buzz&quot; } }
    </pre> <p>See &quot;where&quot; in Test::DatabaseRow for a more detailed explanation.</p> </dd> 
<dt>verbose</dt> 
<dd>Truth value, default false. Controls if the diagnostic messages printed during &quot;row_ok&quot; on failure contain details of the SQL executed or not.</dd> 
<dt>verbose_data</dt> 
<dd>Truth value, default false. Controls if the diagnostic messages printed during &quot;row_ok&quot; on failure contain a Data::Dumper style dump of the resulting rows from the database.</dd> 
<dt>force_utf8</dt> 
<dd>Truth value, default false. Controls if the utf8 flag should be turned on on values returned from the database. See &quot;utf8 hacks&quot; in Test::DatabaseRow for why this might be important. <p>This flag only effects data that this module places into &quot;db_resutls&quot;. If you manually populate this accessor this flag will have no effect.</p> </dd> 
<dt>tests</dt> 
<dd>If set, enables specified tests on the first element of &quot;db_results&quot; when &quot;row_ok&quot; is called. <p>This accessor value should be a hashref of hashrefs, with the outer keys being the Perl comparison operator, the inner keys being the field names and the inner values being the values to test against. For example:</p>  <pre>  { 
    'eq' =&gt; { first =&gt; &quot;Fred&quot;, last =&gt; &quot;Flintstone&quot;, },
    '=~' =&gt; { address =&gt; &quot;%Bedrock%&quot; },
  }
    </pre> <p>This accessor automatically coerces array refs that are passed into a hashref structure, converting things that look like strings into &quot;eq&quot; tests, things that look like numbers into &quot;==&quot; tests and things that are references to regular expressions into &quot;=~&quot; tests. Foe example:</p>  <pre>  [ num =&gt; 123, letters =&gt; &quot;abc&quot;, kinda =&gt; qr/substring/ ]
    </pre> <p>Will be coerced into</p>  <pre>  {
    '==' =&gt; { num =&gt; 123, },
    'eq' =&gt; { letters =&gt; &quot;abc&quot;, },
    '=~' =&gt; { kinda =&gt; qr/substring/ },
  }
    </pre> <p>See &quot;tests&quot; in Test::DatabaseRow for a more detailed explanation.</p> </dd> 
<dt>check_all_rows</dt> 
<dd>Boolean to determine if we should test all rows (during &quot;db_results_ok&quot; and &quot;test_ok&quot;) or just check the first row. Default true.</dd> 
<dt>results</dt> 
<dd>If set, enable tests to check the number of rows we returned by &quot;db_results&quot; is exactly this value when &quot;row_ok&quot; is called. Integer.</dd> 
<dt>max_results</dt> 
<dd>If set, enable tests to check the number of rows we returned by &quot;db_results&quot; is at most this value when &quot;row_ok&quot; is called. Integer.</dd> 
<dt>min_results</dt> 
<dd>If set, enable tests to check the number of rows we returned by &quot;db_results&quot; is at least this value when &quot;row_ok&quot; is called. Integer.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>new(...)</dt> 
<dd>Simple constructor. Passing arguments to the constructor sets the values of the accessors.</dd> 
<dt>number_of_results_ok</dt> 
<dd>Returns a Test::DatabaseRow::Result that represents if the number of results in &quot;db_results&quot; match the requirements for the number of results.</dd> 
<dt>row_at_index_ok( $row_index )</dt> 
<dd>Returns a Test::DatabaseRow::Result that represents if the element corresponding to the passed row index in &quot;db_results&quot; match the tests defined in &quot;tests&quot;.</dd> 
<dt>db_results_ok</dt> 
<dd>Returns a Test::DatabaseRow::Result that represents if all elements in &quot;db_results&quot; match the tests defined in &quot;tests&quot;.</dd> 
<dt>test_ok</dt> 
<dd>Returns a Test::DatabaseRow::Result that represents if the number of results in &quot;db_results&quot; match the requirements for the number of results and all elements in &quot;db_results&quot; match the tests defined in &quot;tests&quot;.</dd>
</dl> <h2>BUGS</h2>
<p>Bugs (and requests for new features) can be reported though the CPAN RT system: &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-DatabaseRow&gt;</p>
<p>Alternatively, you can simply fork this project on github and send me pull requests. Please see &lt;http://github.com/2shortplanks/Test-DatabaseRow&gt;</p> <h2>AUTHOR</h2>
<p>Written by Mark Fowler <b>mark@twoshortplanks.com</b></p>
<p>Copyright Profero 2003, 2004. Copyright Mark Fowler 2011.</p>
<p>Some code taken from <b>Test::Builder</b>, written by Michael Schwern. Some code taken from <b>Regexp::Common</b>, written by Damian Conway. Neither objected to its inclusion in this module.</p>
<p>Some code taken from <b>Lingua::EN::Numbers::Ordinate</b>, written by Sean M. Burke.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Test::DatabaseRow::Object, Test::DatabaseRow::Result, Test::More, DBI</p>
