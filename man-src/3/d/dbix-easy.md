---
title: "DBIx::Easy(3)"
name: "dbix-easy"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-easy/"
description: "DBIx::Easy – Easy to Use DBI interface"
---

<p>DBIx::Easy – Easy to Use DBI interface</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBIx::Easy;
  my $dbi_interface = new DBIx::Easy qw(Pg template1);
  $dbi_interface -&gt; insert ('transaction',
                   id =&gt; serial ('transaction', 'transactionid'),
                   time =&gt; \$dbi_interface -&gt; now);
  $dbi_interface -&gt; update ('components', "table='ram'", price =&gt; 100);
  $rows_deleted = $dbi_interface -&gt; delete ('components', 'stock = 0');
  $dbi_interface -&gt; makemap ('components', 'id', 'price', 'price &gt; 10');
  $components = $dbi_interface -&gt; rows ('components');
  $components_needed = $dbi_interface -&gt; rows ('components', 'stock = 0');</code></pre><h2>DESCRIPTION</h2>
<p>DBIx::Easy is an easy to use DBI interface. Currently the Pg, mSQL, mysql, Sybase, ODBC and XBase drivers are supported.</p> <h2>CREATING A NEW DBI INTERFACE OBJECT</h2>
<pre>  $dbi_interface = new DBIx::Easy qw(Pg template1);
  $dbi_interface = new DBIx::Easy qw(Pg template1 racke);
  $dbi_interface = new DBIx::Easy qw(Pg template1 racke aF3xD4_i);
  $dbi_interface = new DBIx::Easy qw(Pg template1 racke@linuxia.de aF3xD4_i);
  $dbi_interface = new DBIx::Easy qw(Pg template1 racke@linuxia.de:3306 aF3xD4_i);
</pre>
<p>The required parameters are the database driver and the database name. Additional parameters are the database user and the password to access the database. To specify the database host use the USER@HOST notation for the user parameter. If you want to specify the port to connect to use USER@HOST:PORT.</p> <h2>DESTROYING A DBI INTERFACE OBJECT</h2>
<p>It is important that you commit all changes at the end of the interaction with the DBMS. You can either explicitly commit</p>

<pre>  $dbi_interface -&gt; commit ();
</pre>
<p>or do it implicitly:</p>

<pre>  undef $dbi_interface;
</pre> <h2>ERROR HANDLING</h2>
<pre>  sub fatal {
    my ($statement, $err, $msg) = @_;
    die (&quot;$0: Statement \&quot;$statement\&quot; failed (ERRNO: $err, ERRMSG: $msg)\n&quot;);
  }
  $dbi_interface -&gt; install_handler (\&amp;fatal);
</pre>
<p>If any of the DBI methods fails, either <i>die</i> will be invoked or an error handler installed with <i>install_handler</i> will be called.</p> <h2>CACHING ISSUES</h2>
<p>By default, this module caches table structures. This can be disabled by setting <i>$DBIx::Easy::cache_structs</i><i></i> to 0.</p> <h2>XBASE DRIVER</h2>
<p>The DBIx::Easy method rows fails to work with the DBD::XBase driver.</p> <h2>METHODS</h2> <h3>DATABASE ACCESS</h3>
<dl> 
<dt>process <i>statement</i></dt> 
<dd> <pre>  $sth = $dbi_interface -&gt; process (&quot;SELECT * FROM foo&quot;);
  print &quot;Table foo contains &quot;, $sth -&gt; rows, &quot; rows.\n&quot;;
    </pre> <p>Processes <i>statement</i> by just combining the <i>prepare</i> and <i>execute</i> steps of the DBI. Returns statement handle in case of success.</p> </dd> 
<dt>insert <i>table</i> <i>column</i> <i>value</i> [<i>column</i> <i>value</i>] ...</dt> 
<dd> <pre>  $sth = $dbi_interface -&gt; insert ('bar', drink =&gt; 'Caipirinha');
    </pre> <p>Inserts the given <i>column</i>/<i>value</i> pairs into <i>table</i>. Determines from the SQL data type which values has to been quoted. Just pass a reference to the value to protect values with SQL functions from quoting.</p> </dd> 
<dt>update <i>table</i> <i>conditions</i> <i>column</i> <i>value</i> [<i>column</i> <i>value</i>] ...</dt> 
<dd> <pre>  $dbi_interface -&gt; update ('components', &quot;table='ram'&quot;, price =&gt; 100);
  $dbi_interface -&gt; update ('components', &quot;table='ram'&quot;, price =&gt; \&quot;price + 20&quot;);
    </pre> <p>Updates any row of <i>table</i> which fulfill the <i>conditions</i> by inserting the given <i>column</i>/<i>value</i> pairs. Scalar references can be used to embed strings without further quoting into the resulting SQL statement. Returns the number of rows modified.</p> </dd> 
<dt>put <i>table</i> <i>conditions</i> <i>column</i> <i>value</i> [<i>column</i> <i>value</i>] ...</dt> 
 
<dt>delete <i>table</i> <i>conditions</i></dt> 
<dd> <pre>  $dbi_interface -&gt; delete ('components', &quot;stock=0&quot;);
    </pre> <p>Deletes any row of <i>table</i> which fulfill the <i>conditions</i>. Without conditions all rows are deleted. Returns the number of rows deleted.</p> </dd> 
<dt>do_without_transaction <i>statement</i></dt> 
<dd> <pre>  $sth = $dbi_interface -&gt; do_without_transaction (&quot;CREATE DATABASE foo&quot;);
  Issues a DBI do statement while forcing autocommit. This is used for
  statements that can't be run in transaction mode (like CREATE DATABASE
  in PostgreSQL).
    </pre> </dd> 
<dt>rows <i>table</i> [<i>conditions</i>]</dt> 
<dd> <pre>  $components = $dbi_interface -&gt; rows ('components');
  $components_needed = $dbi_interface -&gt; rows ('components', 'stock = 0');
    </pre> <p>Returns the number of rows within <i>table</i> satisfying <i>conditions</i> if any.</p> </dd> 
<dt>makemap <i>table</i> <i>keycol</i> <i>valcol</i> [<i>condition</i>]</dt> 
<dd> <pre>    $dbi_interface -&gt; makemap ('components', 'idf', 'price');
    $dbi_interface -&gt; makemap ('components', 'idf', 'price', 'price &gt; 10');
    $dbi_interface -&gt; makemap ('components', 'idf', '*');
    $dbi_interface -&gt; makemap ('components', 'idf', '*', 'price &gt; 10');
    </pre> <p>Produces a mapping between the values within column <i>keycol</i> and column <i>valcol</i> from <i>table</i>. If an <i>condition</i> is given, only rows matching this <i>condition</i> are used for the mapping.</p> <p>In order to get the hash reference to the record as value of the mapping, use the asterisk as the <i>valcol</i> parameter.</p> </dd> 
<dt>random_row <i>table</i> <i>conditions</i> [<i>map</i>]</dt> 
<dd>Returns random row of the specified <i>table</i>. If <i>map</i> is set, the result is a hash reference of the selected row, otherwise an array reference. If the table doesn't contains rows, undefined is returned.</dd> 
<dt>serial <i>table</i> <i>sequence</i></dt> 
<dd>Returns a serial number for <i>table</i> by querying the next value from <i>sequence</i>. Depending on the DBMS one of the parameters is ignored. This is <i>sequence</i> for mSQL resp. <i>table</i> for PostgreSQL. mysql doesn't support sequences, but the AUTO_INCREMENT keyword for fields. In this case this method returns 0 and mysql generates a serial number for this field.</dd> 
<dt>fill <i>sth</i> <i>hashref</i> [<i>flag</i> <i>column</i> ...]</dt> 
<dd>Fetches the next table row from the result stored into <i>sth</i> and records the value of each field in <i>hashref</i>. If <i>flag</i> is set, only the fields specified by the <i>column</i> arguments are considered, otherwise the fields specified by the <i>column</i> arguments are omitted.</dd> 
<dt>view <i>table</i> [<i>name</i> <i>value</i> ...]</dt> 
<dd> <pre>  foreach my $table (sort $dbi_interface -&gt; tables)
    {
    print $cgi -&gt; h2 ('Contents of ', $cgi -&gt; code ($table));
    print $dbi_interface -&gt; view ($table);
    }
    </pre> <p>Produces plain text representation of the database table <i>table</i>. This method accepts the following options as <i>name</i>/<i>value</i> pairs:</p> <p><b>columns</b>: Which columns to display.</p> <p><b>order</b>: Which column to sort the row after.</p> <p><b>limit</b>: Maximum number of rows to display.</p> <p><b>separator</b>: Separator inserted between the columns.</p> <p><b>where</b>: Display only rows matching this condition.</p>  <pre>  print $dbi_interface -&gt; view ($table,
                                order =&gt; $cgi -&gt; param ('order') || '',
                                where =&gt; &quot;price &gt; 0&quot;);
    </pre> </dd>
</dl> <h3>DATABASE INFORMATION</h3>
<dl> 
<dt>is_table <i>NAME</i></dt> 
<dd>Returns truth value if there exists a table <i>NAME</i> in this database.</dd> 
<dt>tables</dt> 
<dd>Returns list of all tables in this database.</dd> 
<dt>sequences</dt> 
<dd>Returns list of all sequences in this database (Postgres only).</dd> 
<dt>columns <i>TABLE</i></dt> 
<dd>Returns list of the column names of <i>TABLE</i>.</dd> 
<dt>types <i>TABLE</i></dt> 
<dd>Returns list of the column types of <i>TABLE</i>.</dd> 
<dt>sizes <i>TABLE</i></dt> 
<dd>Returns list of the column sizes of <i>TABLE</i>.</dd> 
<dt>typemap <i>TABLE</i></dt> 
<dd>Returns mapping between column names and column types for table <i>TABLE</i>.</dd> 
<dt>sizemap <i>TABLE</i></dt> 
<dd>Returns mapping between column names and column sizes for table <i>TABLE</i>.</dd>
</dl> <h3>TIME VALUES</h3>
<dl> 
<dt>now</dt> 
<dd> <pre>  $dbi_interface -&gt; insert ('transaction',
                   id =&gt; serial ('transaction', 'transactionid'),
                   time =&gt; \$dbi_interface -&gt; now);
    </pre> <p>Returns representation for the current time. Uses special values of the DBMS if possible.</p> </dd>
</dl> <h3>MONETARY VALUES</h3>
<dl> 
<dt>money2num <i>money</i></dt> 
<dd>Converts the monetary value <i>money</i> to a numeric one.</dd>
</dl> <h3>MISCELLANEOUS</h3>
<dl> 
<dt>is_auth_error <i>msg</i></dt> 
<dd>This method decides if the error message <i>msg</i> is caused by an authentification error or not.</dd>
</dl> <h2>AUTHORS</h2>
<p>Stefan Hornburg (Racke), racke@linuxia.de Dennis Sch\[:o]n, ds@1d10t.de</p>
<p>Support for Sybase and ODBC provided by David B. Bitton &lt;david@codenoevil.com&gt;.</p> <h2>VERSION</h2>
<p>0.20</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/3-dbi/">DBI</a></b>(3), <b>DBD::Pg</b>(3), <b>DBD::mysql</b>(3), <b>DBD::msql</b>(3), <b>DBD::Sybase</b>(3), <b>DBD::ODBC</b>(3).</p>
