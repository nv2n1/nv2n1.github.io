---
title: "Test::DatabaseRow(3)"
name: "test-databaserow"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-databaserow/"
description: "Test::DatabaseRow – simple database tests"
---

<p>Test::DatabaseRow – simple database tests</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::More tests =&gt; 3;
  use Test::DatabaseRow;
  # set the default database handle
  local $Test::DatabaseRow::dbh = $dbh;
  # sql based test
  all_row_ok(
    sql   =&gt; "SELECT * FROM contacts WHERE cid = '123'",
    tests =&gt; [ name =&gt; "trelane" ],
    description =&gt; "contact 123's name is trelane"
  );
  # test with shortcuts
  all_row_ok(
    table =&gt; "contacts",
    where =&gt; [ cid =&gt; 123 ],
    tests =&gt; [ name =&gt; "trelane" ],
    description =&gt; "contact 123's name is trelane"
  );
  # complex test
  all_row_ok(
    table =&gt; "contacts",
    where =&gt; { '='    =&gt; { name   =&gt; "trelane"            },
               'like' =&gt; { url    =&gt; '%shortplanks.com'   },},
    tests =&gt; { '=='   =&gt; { cid    =&gt; 123,
                           num    =&gt; 134                  },
               'eq'   =&gt; { person =&gt; "Mark Fowler"        },
               '=~'   =&gt; { road   =&gt; qr/Liverpool R.?.?d/ },},
    description =&gt; "trelane entered into contacts okay" );
  );</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple module for doing simple tests on a database, primarily designed to test if a row exists with the correct details in a table or not.</p>
<p>This module exports several functions.</p> <h3>row_ok</h3>
<p>The &quot;row_ok&quot; function takes named attributes that control which rows in which table it selects, and what tests are carried out on those rows.</p>
<p>By default it performs the tests against only the first row returned from the database, but parameters passed to it can alter that behavior.</p>
<dl> 
<dt>dbh</dt> 
<dd>The database handle that the test should use. In lieu of this attribute being passed the test will use whatever handle is set in the $Test::DatabaseRow::dbh global variable.</dd> 
<dt>sql</dt> 
<dd>Manually specify the SQL to select the rows you want this module to execute. <p>This can either be just a plain string, or it can be an array ref with the first element containing the SQL string and any further elements containing bind variables that will be used to fill in placeholders.</p>  <pre>  # using the plain string version
  row_ok(sql   =&gt; &quot;SELECT * FROM contacts WHERE cid = '123'&quot;,
         tests =&gt; [ name =&gt; &quot;Trelane&quot; ]);
  # using placeholders and bind variables
  row_ok(sql   =&gt; [ &quot;SELECT * FROM contacts WHERE cid = ?&quot;, 123 ],
         tests =&gt; [ name =&gt; &quot;Trelane&quot; ]);
    </pre> </dd> 
<dt>table</dt> 
<dd>Build the SELECT statement programmatically. This parameter contains the name of the table the SELECT statement should be executed against. You cannot pass both a &quot;table&quot; parameter and a &quot;sql&quot; parameter. If you specify &quot;table&quot; you <b>must</b> pass a &quot;where&quot; parameter also (see below.)</dd> 
<dt>where</dt> 
<dd>Build the SELECT statement programmatically. This parameter should contain options that will combine into a WHERE clause in order to select the row that you want to test. <p>This options normally are a hash of hashes. It's a hashref keyed by SQL comparison operators that has in turn values that are further hashrefs of column name and values pairs. This sounds really complicated, but is quite simple once you've been shown an example. If we could get get the data to test with a SQL like so:</p>  <pre>  SELECT *
    FROM tablename
   WHERE foo  =    'bar'
     AND baz  =     23
     AND fred LIKE 'wilma%'
     AND age  &gt;=    18
    </pre> <p>Then we could have the function build that SQL like so:</p>  <pre>  row_ok(table =&gt; &quot;tablename&quot;,
         where =&gt; { '='    =&gt; { foo  =&gt; &quot;bar&quot;,
                                baz  =&gt; 23,       },
                    'LIKE' =&gt; { fred =&gt; 'wimla%', },
                    '&gt;='   =&gt; { age  =&gt; '18',     },});
    </pre> <p>Note how each different type of comparison has it's own little hashref containing the column name and the value for that column that the associated operator SQL should search for.</p> <p>This syntax is quite flexible, but can be overkill for simple tests. In order to make this simpler, if you are only using '=' tests you may just pass an arrayref of the column names / values. For example, just to test</p>  <pre>  SELECT *
    FROM tablename
   WHERE foo = 'bar'
     AND baz = 23;
    </pre> <p>You can simply pass</p>  <pre>  row_ok(table =&gt; &quot;tablename&quot;,
         where =&gt; [ foo  =&gt; &quot;bar&quot;,
                    baz  =&gt; 23,    ]);
    </pre> <p>Which, in a lot of cases, makes things a lot quicker and simpler to write.</p> <p>NULL values can confuse things in SQL. All you need to remember is that when building SQL statements use &quot;undef&quot; whenever you want to use a NULL value. Don't use the string &quot;NULL&quot; as that'll be interpreted as the literal string made up of a N, a U and two Ls.</p> <p>As a special case, using &quot;undef&quot; either in a &quot;=&quot; or in the short arrayref form will cause a &quot;IS&quot; test to be used instead of a &quot;=&quot; test. This means the statements:</p>  <pre>  row_ok(table =&gt; &quot;tablename&quot;,
         where =&gt; [ foo  =&gt; undef ],)
    </pre> <p>Will produce:</p>  <pre>  SELECT *
    FROM tablename
   WHERE foo IS NULL
    </pre> </dd> 
<dt>tests</dt> 
<dd>The comparisons that you want to run between the expected data and the data in the first line returned from the database. If you do not specify any tests then the test will simply check if <i>any</i> rows are returned from the database and will pass no matter what they actually contain. <p>Normally this is a hash of hashes in a similar vein to &quot;where&quot;. This time the outer hash is keyed by Perl comparison operators, and the inner hashes contain column names and the expected values for these columns. For example:</p>  <pre>  row_ok(sql   =&gt; $sql,
         tests =&gt; { &quot;eq&quot; =&gt; { wibble =&gt; &quot;wobble&quot;,
                              fish   =&gt; &quot;fosh&quot;,    },
                    &quot;==&quot; =&gt; { bob    =&gt; 4077       },
                    &quot;=~&quot; =&gt; { fred   =&gt; qr/barney/ },},);
    </pre> <p>This checks that the column wibble is the string &quot;wobble&quot;, column fish is the string &quot;fosh&quot;, column bob is equal numerically to 4077, and that fred contains the text &quot;barney&quot;. You may use any infix comparison operator (e.g. &quot;&lt;&quot;, &quot;&gt;&quot;, &quot;&amp;&amp;&quot;, etc, etc) as a test key.</p> <p>The first comparison to fail (to return false) will cause the whole test to fail, and debug information will be printed out on that comparison.</p> <p>In a similar fashion to &quot;where&quot; you can also pass a arrayref for simple comparisons. The function will try and Do The Right Thing with regard to the expected value for that comparison. Any expected value that looks like a number will be compared numerically, a regular expression will be compared with the &quot;=~&quot; operator, and anything else will undergo string comparison. The above example therefore could be rewritten:</p>  <pre>  row_ok(sql   =&gt; $sql,
         tests =&gt; [ wibble =&gt; &quot;wobble&quot;,
                    fish   =&gt; &quot;fosh&quot;,
                    bob    =&gt; 4077,
                    fred   =&gt; qr/barney/ ]);
    </pre> </dd> 
<dt>check_all_rows</dt> 
<dd>Setting this to a true value causes &quot;row_ok&quot; to run the tests against all rows returned from the database not just the first.</dd> 
<dt>verbose</dt> 
<dd>Setting this option to a true value will cause verbose diagnostics to be printed out during any failing tests. You may also enable this feature by setting either $Test::DatabaseRow::verbose variable or the &quot;TEST_DBROW_VERBOSE&quot; environmental variable to a true value.</dd> 
<dt>verbose_data</dt> 
<dd>Setting this option to a true value will cause the results of running the SQL queries to be printed out during any failing tests. You may also enable this feature by setting either $Test::DatabaseRow::verbose_data variable or the &quot;TEST_DBROW_VERBOSE_DATA&quot; environmental variable to a true value.</dd> 
<dt>store_rows</dt> 
<dd>Sometimes, it's not enough to just use the simple tests that <b>Test::DatabaseRow</b> offers you. In this situation you can use the &quot;store_rows&quot; function to get at the results that row_ok has extracted from the database. You should pass a reference to an array for the results to be stored in; After the call to &quot;row_ok&quot; this array will be populated with one hashref per row returned from the database, keyed by column names.  <pre>  row_ok(sql =&gt; &quot;SELECT * FROM contact WHERE name = 'Trelane'&quot;,
         store_rows =&gt; \@rows);
  ok(Email::Valid-&gt;address($rows[0]{'email'}));
    </pre> </dd> 
<dt>store_row</dt> 
<dd>The same as &quot;store_rows&quot;, but only the stores the first row returned in the variable. Instead of passing in an array reference you should pass in either a reference to a hash...  <pre>  row_ok(sql =&gt; &quot;SELECT * FROM contact WHERE name = 'Trelane'&quot;,
         store_rows =&gt; \%row);
  ok(Email::Valid-&gt;address($row{'email'}));
    </pre> <p>...or a reference to a scalar which should be populated with a hashref...</p>  <pre>  row_ok(sql =&gt; &quot;SELECT * FROM contact WHERE name = 'Trelane'&quot;,
         store_rows =&gt; \$row);
  ok(Email::Valid-&gt;address($row-&gt;{'email'}));
    </pre> </dd> 
<dt>description</dt> 
<dd>The description that this test will use with &quot;Test::Builder&quot;, i.e the thing that will be printed out after ok/not ok. For example:  <pre>  row_ok(
    sql =&gt; &quot;SELECT * FROM queue&quot;,
    description =&gt; &quot;something in the queue&quot;
  );
    </pre> <p>Hopefully produces something like:</p>  <pre>  ok 1 - something in the queue
    </pre> <p>For historical reasons you may also pass &quot;label&quot; for this parameter.</p> </dd>
</dl> <h3>Checking the number of results</h3>
<p>By default &quot;row_ok&quot; just checks the first row returned from the database matches the criteria passed. By setting the parameters below you can also cause the module to check that the correct number of rows are returned from by the select statement (though only the first row will be tested against the test conditions.)</p>
<dl> 
<dt>results</dt> 
<dd>Setting this parameter causes the test to ensure that the database returns exactly this number of rows when the select statement is executed. Setting this to zero allows you to ensure that no matching rows were found by the database, hence this parameter can be used for negative assertions about the database.  <pre>  # assert that Trelane is _not_ in the database
  row_ok(sql     =&gt; &quot;SELECT * FROM contacts WHERE name = 'Trelane'&quot;,
         results =&gt; 0 );
  # convenience function that does the same thing
  not_row_ok(sql =&gt; &quot;SELECT * FROM contacts WHERE name = 'Trelane'&quot;)
    </pre> </dd> 
<dt>min_results / max_results</dt> 
<dd>This parameter allows you to test that the database returns at least or no more than the passed number of rows when the select statement is executed.</dd>
</dl> <h3>Convenience Functions</h3>
<p>This module also exports a few convenience functions that make using certain features of &quot;row_ok&quot; more straight forward.</p>
<dl> 
<dt>all_row_ok</dt> 
<dd>The &quot;all_row_ok&quot; function is shorthand notation for &quot;Check every row returned from the database not just the first&quot; <p>For example:</p>  <pre>  all_row_ok(tests =&gt; { &quot;&gt;=&quot; =&gt; { age =&gt; &quot;18&quot; } }, sql =&gt; &lt;&lt;'SQL');
    SELECT *
      FROM drinkers
     WHERE country = 'uk'
  SQL
    </pre> <p>Checks to see that all drinkers from the UK are over 18. It's identical to having written:</p>  <pre>  row_ok(tests =&gt; { &quot;&gt;=&quot; =&gt; { age =&gt; &quot;18&quot; } },
         check_all_rows =&gt; 1, sql =&gt; &lt;&lt;'SQL');
    SELECT *
      FROM drinkers
     WHERE country = 'uk'
  SQL
    </pre> </dd> 
<dt>not_row_ok</dt> 
<dd>The &quot;not_row_ok&quot; function is shorthand notation for &quot;the database returned no rows when I executed this SQL&quot;. <p>For example:</p>  <pre>  not_row_ok(sql =&gt; &lt;&lt;'SQL');
    SELECT *
      FROM languages
     WHERE name = 'Java'
  SQL
    </pre> <p>Checks to see the database doesn't have any rows in the language table that have a name &quot;Java&quot;. It's exactly the same as if we'd written:</p>  <pre>  row_ok(sql =&gt; &lt;&lt;'SQL', results =&gt; 0);
    SELECT *
      FROM languages
     WHERE name = 'Java'
  SQL
    </pre> </dd>
</dl> <h3>Other SQL modules</h3>
<p>The SQL creation routines that are part of this module are designed primarily with the concept of getting simple single rows out of the database with as little fuss as possible. This having been said, it's quite possible that you need to use a more complicated SQL generation scheme than the one provided.</p>
<p>This module is designed to work (hopefully) reasonably well with the other modules on CPAN that can automatically create SQL for you. For example, <b>SQL::Abstract</b> is a module that can manufacture much more complex select statements that can easily be 'tied in' to &quot;row_ok&quot;:</p>

<pre>  use SQL::Abstract;
  use Test::DatabaseRow;
  my $sql = SQL::Abstract-&gt;new();
  # more complex routine to find me heuristically by looking
  # for any one of my nicknames and my street address
  row_ok(sql   =&gt; [ $sql-&gt;select(&quot;contacts&quot;,
                                 &quot;*&quot;,
                                 { name =&gt; [ &quot;Trelane&quot;,
                                             &quot;Trel&quot;,
                                             &quot;MarkF&quot; ],
                                   road =&gt; { 'like' =&gt; &quot;Liverpool%&quot; },
                                 })],
         tests =&gt; [ email =&gt; 'mark@twoshortplanks.com' ],
         description =&gt; &quot;check mark's email address&quot;);
</pre> <h3>utf8 hacks</h3>
<p>Often, you may store data utf8 data in your database. However, many modern databases still do not store the metadata to indicate the data stored in them is utf8 and their DBD drivers may not set the utf8 flag on values returned to Perl. This means that data returned to Perl will be treated as if it is encoded in your normal character set rather than being encoded in utf8 and when compared to a byte for byte an identical utf8 string may fail comparison.</p>

<pre>    # this will fail incorrectly on data coming back from
    # mysql since the utf8 flags won't be set on returning data
    use utf8;
    row_ok(sql   =&gt; $sql,
           tests =&gt; [ name =&gt; &quot;Napol\x{e9}on&quot; ]);
</pre>
<p>The solution to this is to use &quot;Encode::_utf_on($value)&quot; on each value returned from the database, something you will have to do yourself in your application code. To get this module to do this for you you can either pass the &quot;force_utf8&quot; flag to &quot;row_ok&quot;.</p>

<pre>    use utf8;
    row_ok(sql        =&gt; $sql,
           tests      =&gt; [ name =&gt; &quot;Napol\x{e9}on&quot; ],
           force_utf8 =&gt; 1);
</pre>
<p>Or set the global $Test::DatabaseRow::force_utf8 variable</p>

<pre>   use utf8;
   local $Test::DatabaseRow::force_utf8 = 1;
   row_ok(sql        =&gt; $sql,
          tests      =&gt; [ name =&gt; &quot;Napol\x{e9}on&quot; ]);
</pre>
<p>Please note that in the above examples with &quot;use utf8&quot; enabled I could have typed Unicode eacutes into the string directly rather than using the &quot;\x{e9}&quot; escape sequence, but alas the pod renderer you're using to view this documentation would have been unlikely to render those examples correctly, so I didn't.</p>
<p>Please also note that if you want the debug information that this module creates to be rendered to STDERR correctly for your utf8 terminal then you may need to stick</p>

<pre>   binmode STDERR, &quot;:utf8&quot;;
</pre>
<p>At the top of your script.</p> <h3>Using a custom object subclass</h3>
<p>This procedural wrapper relies on the base functionality of &quot;Test::DatabaseRow::Object&quot; to do the actual work. If you want to subclass that class (for example to use an alternative method of accessing the database) but continue to use this wrapper class you can do so by setting the $Test::DatabaseRow::object_class variable.</p>
<p>For example:</p>

<pre>   local $Test::DatabaseRow::object_class =
     &quot;Test::DatabaseRow::Object::MyFunnySubclassOrOther&quot;;
   row_ok(
     sql =&gt; &quot;SELECT * FROM qa WHERE a = '42'&quot;,
   );
</pre> <h2>BUGS</h2>
<p>You <i>must</i> pass a &quot;sql&quot; or &quot;where&quot; argument to limit what is returned from the table. The case where you don't want to is so unlikely (and it's much more likely that you've written a bug in your test script) that omitting both of these is treated as an error. If you <i>really</i> need to not pass a &quot;sql&quot; or &quot;where&quot; argument, do &quot;where =&gt; [ 1 =&gt; 1 ]&quot;.</p>
<p>Passing shared variables (variables shared between multiple threads with <b>threads::shared</b>) in with &quot;store_row&quot; and &quot;store_rows&quot; and then changing them while &quot;row_ok&quot; is still executing is just asking for trouble.</p>
<p>The utf8 stuff only really works with perl 5.8 and later. It just goes horribly wrong on earlier perls. There's nothing I can do to correct that. Also, no matter what version of Perl you're running, currently no way provided by this module to force the utf8 flag to be turned on for some fields and not on for others.</p>
<p>The inbuilt SQL builder always assumes you mean &quot;IS NULL&quot; not &quot;= NULL&quot; when you pass in &quot;undef&quot; in a &quot;=&quot; section</p>
<p>Bugs (and requests for new features) can be reported though the CPAN RT system: &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-DatabaseRow&gt;</p>
<p>Alternatively, you can simply fork this project on github and send me pull requests. Please see &lt;http://github.com/2shortplanks/Test-DatabaseRow&gt;</p> <h2>AUTHOR</h2>
<p>Written by Mark Fowler <b>mark@twoshortplanks.com</b></p>
<p>Copyright Profero 2003, 2004. Copyright Mark Fowler 2011.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Test::DatabaseRow::Object, Test::More, DBI</p>
