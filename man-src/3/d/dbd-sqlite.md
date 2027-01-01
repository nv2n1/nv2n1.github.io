---
title: "DBD::SQLite(3)"
name: "dbd-sqlite"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-sqlite/"
description: "DBD::SQLite – Self-contained RDBMS in a DBI Driver"
---

<p>DBD::SQLite – Self-contained RDBMS in a DBI Driver</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBI;
  my $dbh = DBI-&gt;connect("dbi:SQLite:dbname=$dbfile","","");</code></pre><h2>DESCRIPTION</h2>
<p>SQLite is a public domain file-based relational database engine that you can find at &lt;https://www.sqlite.org/&gt;.</p>
<p><b>DBD::SQLite</b> is a Perl DBI driver for SQLite, that includes the entire thing in the distribution. So in order to get a fast transaction capable RDBMS working for your perl project you simply have to install this module, and <b>nothing</b> else.</p>
<p>SQLite supports the following features:</p>
<dl> 
<dt>Implements a large subset of SQL92</dt> 
<dd>See &lt;https://www.sqlite.org/lang.html&gt; for details.</dd> 
<dt>A complete DB in a single disk file</dt> 
<dd>Everything for your database is stored in a single disk file, making it easier to move things around than with DBD::CSV.</dd> 
<dt>Atomic commit and rollback</dt> 
<dd>Yes, <b>DBD::SQLite</b> is small and light, but it supports full transactions!</dd> 
<dt>Extensible</dt> 
<dd>User-defined aggregate or regular functions can be registered with the SQL parser.</dd>
</dl>
<p>There's lots more to it, so please refer to the docs on the SQLite web page, listed above, for SQL details. Also refer to DBI for details on how to use DBI itself. The API works like every DBI module does. However, currently many statement attributes are not implemented or are limited by the typeless nature of the SQLite database.</p> <h2>SQLITE VERSION</h2>
<p>DBD::SQLite is usually compiled with a bundled SQLite library (SQLite version 3.51.1 as of this release) for consistency. However, a different version of SQLite may sometimes be used for some reasons like security, or some new experimental features.</p>
<p>You can look at $DBD::SQLite::sqlite_version (&quot;3.x.y&quot; format) or $DBD::SQLite::sqlite_version_number (&quot;3xxxyyy&quot; format) to find which version of SQLite is actually used. You can also check DBD::SQLite::Constants::SQLITE_VERSION_NUMBER().</p>
<p>You can also find how the library is compiled by calling DBD::SQLite::compile_options() (see below).</p> <h2>NOTABLE DIFFERENCES FROM OTHER DRIVERS</h2> <h3>Database Name Is A File Name</h3>
<p>SQLite creates a file per a database. You should pass the &quot;path&quot; of the database file (with or without a parent directory) in the DBI connection string (as a database &quot;name&quot;):</p>

<pre>  my $dbh = DBI-&gt;connect(&quot;dbi:SQLite:dbname=$dbfile&quot;,&quot;&quot;,&quot;&quot;);
</pre>
<p>The file is opened in read/write mode, and will be created if it does not exist yet.</p>
<p>Although the database is stored in a single file, the directory containing the database file must be writable by SQLite because the library will create several temporary files there.</p>
<p>If the filename $dbfile is &quot;:memory:&quot;, then a private, temporary in-memory database is created for the connection. This in-memory database will vanish when the database connection is closed. It is handy for your library tests.</p>
<p>Note that future versions of SQLite might make use of additional special filenames that begin with the &quot;:&quot; character. It is recommended that when a database filename actually does begin with a &quot;:&quot; character you should prefix the filename with a pathname such as &quot;./&quot; to avoid ambiguity.</p>
<p>If the filename $dbfile is an empty string, then a private, temporary on-disk database will be created. This private database will be automatically deleted as soon as the database connection is closed.</p>
<p>As of 1.41_01, you can pass URI filename (see &lt;https://www.sqlite.org/uri.html&gt;) as well for finer control:</p>

<pre>  my $dbh = DBI-&gt;connect(&quot;dbi:SQLite:uri=file:$path_to_dbfile?mode=rwc&quot;);
</pre>
<p>Note that this is not for remote SQLite database connection. You can only connect to a local database.</p> <h3>Read-Only Database</h3>
<p>You can set sqlite_open_flags (only) when you connect to a database:</p>

<pre>  use DBD::SQLite::Constants qw/:file_open/;
  my $dbh = DBI-&gt;connect(&quot;dbi:SQLite:$dbfile&quot;, undef, undef, {
    sqlite_open_flags =&gt; SQLITE_OPEN_READONLY,
  });
</pre>
<p>See &lt;https://www.sqlite.org/c3ref/open.html&gt; for details.</p>
<p>As of 1.49_05, you can also make a database read-only by setting &quot;ReadOnly&quot; attribute to true (only) when you connect to a database. Actually you can set it after you connect, but in that case, it can't make the database read-only, and you'll see a warning (which you can hide by turning &quot;PrintWarn&quot; off).</p> <h3>DBD::SQLite And File::Temp</h3>
<p>When you use File::Temp to create a temporary file/directory for SQLite databases, you need to remember:</p>
<dl> 
<dt>tempfile may be locked exclusively</dt> 
<dd>You may want to use tempfile() to create a temporary database filename for DBD::SQLite, but as noted in File::Temp's POD, this file may have an exclusive lock under some operating systems (notably Mac OSX), and result in a &quot;database is locked&quot; error. To avoid this, set EXLOCK option to false when you call <b>tempfile()</b>.  <pre>  ($fh, $filename) = tempfile($template, EXLOCK =&gt; 0);
    </pre> </dd> 
<dt>CLEANUP may not work unless a database is disconnected</dt> 
<dd>When you set CLEANUP option to true when you create a temporary directory with tempdir() or newdir(), you may have to disconnect databases explicitly before the temporary directory is gone (notably under MS Windows).</dd>
</dl>
<p>(The above is quoted from the pod of File::Temp.)</p>
<p>If you don't need to keep or share a temporary database, use &quot;:memory:&quot; database instead. It's much handier and cleaner for ordinary testing.</p> <h3>DBD::SQLite and <b>fork()</b></h3>
<p>Follow the advice in the SQLite FAQ (&lt;https://sqlite.org/faq.html&gt;).</p>

<p>Under Unix, you should not carry an open SQLite database across a <b>fork()</b> system call into the child process. Problems will result if you do.</p>
<p>You shouldn't (re)use a database handle you created (probably to set up a database schema etc) before you <b>fork()</b>. Otherwise, you might see a database corruption in the worst case.</p>
<p>If you need to <b>fork()</b>, (re)open a database after you <b>fork()</b>. You might also want to tweak &quot;sqlite_busy_timeout&quot; and &quot;sqlite_use_immediate_transaction&quot; (see below), depending on your needs.</p>
<p>If you need a higher level of concurrency than SQLite supports, consider using other client/server database engines.</p> <h3>Accessing A Database With Other Tools</h3>
<p>To access the database from the command line, try using &quot;dbish&quot; which comes with the DBI::Shell module. Just type:</p>

<pre>  dbish dbi:SQLite:foo.db
</pre>
<p>On the command line to access the file <i>foo.db</i>.</p>
<p>Alternatively you can install SQLite from the link above without conflicting with <b>DBD::SQLite</b> and use the supplied &quot;sqlite3&quot; command line tool.</p> <h3>Blobs</h3>
<p>As of version 1.11, blobs should &quot;just work&quot; in SQLite as text columns. However this will cause the data to be treated as a string, so SQL statements such as length(x) will return the length of the column as a NUL terminated string, rather than the size of the blob in bytes. In order to store natively as a BLOB use the following code:</p>

<pre>  use DBI qw(:sql_types);
  my $dbh = DBI-&gt;connect(&quot;dbi:SQLite:dbfile&quot;,&quot;&quot;,&quot;&quot;);
  
  my $blob = `cat foo.jpg`;
  my $sth = $dbh-&gt;prepare(&quot;INSERT INTO mytable VALUES (1, ?)&quot;);
  $sth-&gt;bind_param(1, $blob, SQL_BLOB);
  $sth-&gt;execute();
</pre>
<p>And then retrieval just works:</p>

<pre>  $sth = $dbh-&gt;prepare(&quot;SELECT * FROM mytable WHERE id = 1&quot;);
  $sth-&gt;execute();
  my $row = $sth-&gt;fetch;
  my $blobo = $row-&gt;[1];
  
  # now $blobo == $blob
</pre> <h3>Functions And Bind Parameters</h3>
<p>As of this writing, a SQL that compares a return value of a function with a numeric bind value like this doesn't work as you might expect.</p>

<pre>  my $sth = $dbh-&gt;prepare(q{
    SELECT bar FROM foo GROUP BY bar HAVING count(*) &gt; ?;
  });
  $sth-&gt;execute(5);
</pre>
<p>This is because DBD::SQLite assumes that all the bind values are text (and should be quoted) by default. Thus the above statement becomes like this while executing:</p>

<pre>  SELECT bar FROM foo GROUP BY bar HAVING count(*) &gt; &quot;5&quot;;
</pre>
<p>There are four workarounds for this.</p>
<dl> 
<dt>Use <b>bind_param()</b> explicitly</dt> 
<dd>As shown above in the &quot;BLOB&quot; section, you can always use bind_param() to tell the type of a bind value.  <pre>  use DBI qw(:sql_types);  # Don't forget this
  
  my $sth = $dbh-&gt;prepare(q{
    SELECT bar FROM foo GROUP BY bar HAVING count(*) &gt; ?;
  });
  $sth-&gt;bind_param(1, 5, SQL_INTEGER);
  $sth-&gt;execute();
    </pre> </dd> 
<dt>Add zero to make it a number</dt> 
<dd>This is somewhat weird, but works anyway.  <pre>  my $sth = $dbh-&gt;prepare(q{
    SELECT bar FROM foo GROUP BY bar HAVING count(*) &gt; (? + 0);
  });
  $sth-&gt;execute(5);
    </pre> </dd> 
<dt>Use SQL <b>cast()</b> function</dt> 
<dd>This is more explicit way to do the above.  <pre>  my $sth = $dbh-&gt;prepare(q{
    SELECT bar FROM foo GROUP BY bar HAVING count(*) &gt; cast(? as integer);
  });
  $sth-&gt;execute(5);
    </pre> </dd> 
<dt>Set &quot;sqlite_see_if_its_a_number&quot; database handle attribute</dt> 
<dd>As of version 1.32_02, you can use &quot;sqlite_see_if_its_a_number&quot; to let DBD::SQLite to see if the bind values are numbers or not.  <pre>  $dbh-&gt;{sqlite_see_if_its_a_number} = 1;
  my $sth = $dbh-&gt;prepare(q{
    SELECT bar FROM foo GROUP BY bar HAVING count(*) &gt; ?;
  });
  $sth-&gt;execute(5);
    </pre> <p>You can set it to true when you connect to a database.</p>  <pre>  my $dbh = DBI-&gt;connect('dbi:SQLite:foo', undef, undef, {
    AutoCommit =&gt; 1,
    RaiseError =&gt; 1,
    sqlite_see_if_its_a_number =&gt; 1,
  });
    </pre> <p>This is the most straightforward solution, but as noted above, existing data in your databases created by DBD::SQLite have not always been stored as numbers, so this *might* cause other obscure problems. Use this sparingly when you handle existing databases. If you handle databases created by other tools like native &quot;sqlite3&quot; command line tool, this attribute would help you.</p> <p>As of 1.41_04, &quot;sqlite_see_if_its_a_number&quot; works only for bind values with no explicit type.</p>  <pre>  my $dbh = DBI-&gt;connect('dbi:SQLite:foo', undef, undef, {
    AutoCommit =&gt; 1,
    RaiseError =&gt; 1,
    sqlite_see_if_its_a_number =&gt; 1,
  });
  my $sth = $dbh-&gt;prepare('INSERT INTO foo VALUES(?)');
  # '1.230' will be inserted as a text, instead of 1.23 as a number,
  # even though sqlite_see_if_its_a_number is set.
  $sth-&gt;bind_param(1, '1.230', SQL_VARCHAR);
  $sth-&gt;execute;
    </pre> </dd>
</dl> <h3>Placeholders</h3>
<p>SQLite supports several placeholder expressions, including &quot;?&quot; and &quot;:AAAA&quot;. Consult the DBI and SQLite documentation for details.</p>
<p>&lt;https://www.sqlite.org/lang_expr.html#varparam&gt;</p>
<p>Note that a question mark actually means a next unused (numbered) placeholder. You're advised not to use it with other (numbered or named) placeholders to avoid confusion.</p>

<pre>  my $sth = $dbh-&gt;prepare(
    'update TABLE set a=?1 where b=?2 and a IS NOT ?1'
  );
  $sth-&gt;execute(1, 2);
</pre> <h3>Pragma</h3>
<p>SQLite has a set of &quot;Pragma&quot;s to modify its operation or to query for its internal data. These are specific to SQLite and are not likely to work with other DBD libraries, but you may find some of these are quite useful, including:</p>
<dl> 
<dt>journal_mode</dt> 
<dd>You can use this pragma to change the journal mode for SQLite databases, maybe for better performance, or for compatibility. <p>Its default mode is &quot;DELETE&quot;, which means SQLite uses a rollback journal to implement transactions, and the journal is deleted at the conclusion of each transaction. If you use &quot;TRUNCATE&quot; instead of &quot;DELETE&quot;, the journal will be truncated, which is usually much faster.</p> <p>A &quot;WAL&quot; (write-ahead log) mode is introduced as of SQLite 3.7.0. This mode is persistent, and it stays in effect even after closing and reopening the database. In other words, once the &quot;WAL&quot; mode is set in an application or in a test script, the database becomes inaccessible by older clients. This tends to be an issue when you use a system &quot;sqlite3&quot; executable under a conservative operating system.</p> <p>To fix this, You need to issue &quot;PRAGMA journal_mode = DELETE&quot; (or &quot;TRUNCATE&quot;) beforehand, or install a newer version of &quot;sqlite3&quot;.</p> </dd> 
<dt>legacy_file_format</dt> 
<dd>If you happen to need to create a SQLite database that will also be accessed by a very old SQLite client (prior to 3.3.0 released in Jan. 2006), you need to set this pragma to ON before you create a database.</dd> 
<dt>reverse_unordered_selects</dt> 
<dd>You can set this pragma to ON to reverse the order of results of SELECT statements without an ORDER BY clause so that you can see if applications are making invalid assumptions about the result order. <p>Note that SQLite 3.7.15 (bundled with DBD::SQLite 1.38_02) enhanced its query optimizer and the order of results of a SELECT statement without an ORDER BY clause may be different from the one of the previous versions.</p> </dd> 
<dt>synchronous</dt> 
<dd>You can set set this pragma to OFF to make some of the operations in SQLite faster with a possible risk of database corruption in the worst case. See also &quot;Performance&quot; section below.</dd>
</dl>
<p>See &lt;https://www.sqlite.org/pragma.html&gt; for more details.</p> <h3>Foreign Keys</h3>
<p>SQLite has started supporting foreign key constraints since 3.6.19 (released on Oct 14, 2009; bundled in DBD::SQLite 1.26_05). To be exact, SQLite has long been able to parse a schema with foreign keys, but the constraints has not been enforced. Now you can issue a &quot;foreign_keys&quot; pragma to enable this feature and enforce the constraints, preferably as soon as you connect to a database and you're not in a transaction:</p>

<pre>  $dbh-&gt;do(&quot;PRAGMA foreign_keys = ON&quot;);
</pre>
<p>And you can explicitly disable the feature whenever you like by turning the pragma off:</p>

<pre>  $dbh-&gt;do(&quot;PRAGMA foreign_keys = OFF&quot;);
</pre>
<p>As of this writing, this feature is disabled by default by the SQLite team, and by us, to secure backward compatibility, as this feature may break your applications, and actually broke some for us. If you have used a schema with foreign key constraints but haven't cared them much and supposed they're always ignored for SQLite, be prepared, and please do extensive testing to ensure that your applications will continue to work when the foreign keys support is enabled by default.</p>
<p>See &lt;https://www.sqlite.org/foreignkeys.html&gt; for details.</p> <h3>Transactions</h3>
<p>DBI/DBD::SQLite's transactions may be a bit confusing. They behave differently according to the status of the &quot;AutoCommit&quot; flag:</p>
<dl> 
<dt>When the AutoCommit flag is on</dt> 
<dd>You're supposed to always use the auto-commit mode, except you explicitly begin a transaction, and when the transaction ended, you're supposed to go back to the auto-commit mode. To begin a transaction, call &quot;begin_work&quot; method, or issue a &quot;BEGIN&quot; statement. To end it, call &quot;commit/rollback&quot; methods, or issue the corresponding statements.  <pre>  $dbh-&gt;{AutoCommit} = 1;
  
  $dbh-&gt;begin_work; # or $dbh-&gt;do('BEGIN TRANSACTION');
  
  # $dbh-&gt;{AutoCommit} is turned off temporarily during a transaction;
  
  $dbh-&gt;commit; # or $dbh-&gt;do('COMMIT');
  
  # $dbh-&gt;{AutoCommit} is turned on again;
    </pre> </dd> 
<dt>When the AutoCommit flag is off</dt> 
<dd>You're supposed to always use the transactional mode, until you explicitly turn on the AutoCommit flag. You can explicitly issue a &quot;BEGIN&quot; statement (only when an actual transaction has not begun yet) but you're not allowed to call &quot;begin_work&quot; method (if you don't issue a &quot;BEGIN&quot;, it will be issued internally). You can commit or roll it back freely. Another transaction will automatically begin if you execute another statement.  <pre>  $dbh-&gt;{AutoCommit} = 0;
  
  # $dbh-&gt;do('BEGIN TRANSACTION') is not necessary, but possible
  
  ...
  
  $dbh-&gt;commit; # or $dbh-&gt;do('COMMIT');
  
  # $dbh-&gt;{AutoCommit} stays intact;
  
  $dbh-&gt;{AutoCommit} = 1;  # ends the transactional mode
    </pre> </dd>
</dl>
<p>This &quot;AutoCommit&quot; mode is independent from the autocommit mode of the internal SQLite library, which always begins by a &quot;BEGIN&quot; statement, and ends by a &quot;COMMIT&quot; or a &quot;ROLLBACK&quot;.</p> <h3>Transaction and Database Locking</h3>
<p>The default transaction behavior of SQLite is &quot;deferred&quot;, that means, locks are not acquired until the first read or write operation, and thus it is possible that another thread or process could create a separate transaction and write to the database after the &quot;BEGIN&quot; on the current thread has executed, and eventually cause a &quot;deadlock&quot;. To avoid this, DBD::SQLite internally issues a &quot;BEGIN IMMEDIATE&quot; if you begin a transaction by calling &quot;begin_work&quot; or by turning off &quot;AutoCommit&quot; (since 1.38_01).</p>
<p>If you really need to turn off this feature for some reasons, set &quot;sqlite_use_immediate_transaction&quot; database handle attribute to false, and the default &quot;deferred&quot; transaction will be used.</p>

<pre>  my $dbh = DBI-&gt;connect(&quot;dbi:SQLite::memory:&quot;, &quot;&quot;, &quot;&quot;, {
    sqlite_use_immediate_transaction =&gt; 0,
  });
</pre>
<p>Or, issue a &quot;BEGIN&quot; statement explicitly each time you begin a transaction.</p>
<p>See &lt;http://sqlite.org/lockingv3.html&gt; for locking details.</p> <h3>&quot;$sth-&gt;finish&quot; and Transaction Rollback</h3>
<p>As the DBI doc says, you almost certainly do <b>not</b> need to call &quot;finish&quot; in DBI method if you fetch all rows (probably in a loop). However, there are several exceptions to this rule, and rolling-back of an unfinished &quot;SELECT&quot; statement is one of such exceptional cases.</p>
<p>SQLite prohibits &quot;ROLLBACK&quot; of unfinished &quot;SELECT&quot; statements in a transaction (See &lt;http://sqlite.org/lang_transaction.html&gt; for details). So you need to call &quot;finish&quot; before you issue a rollback.</p>

<pre>  $sth = $dbh-&gt;prepare(&quot;SELECT * FROM t&quot;);
  $dbh-&gt;begin_work;
  eval {
      $sth-&gt;execute;
      $row = $sth-&gt;fetch;
      ...
      die &quot;For some reason&quot;;
      ...
  };
  if($@) {
     $sth-&gt;finish;  # You need this for SQLite
     $dbh-&gt;rollback;
  } else {
     $dbh-&gt;commit;
  }
</pre> <h3>Processing Multiple Statements At A Time</h3>
<p>DBI's statement handle is not supposed to process multiple statements at a time. So if you pass a string that contains multiple statements (a &quot;dump&quot;) to a statement handle (via &quot;prepare&quot; or &quot;do&quot;), DBD::SQLite only processes the first statement, and discards the rest.</p>
<p>If you need to process multiple statements at a time, set a &quot;sqlite_allow_multiple_statements&quot; attribute of a database handle to true when you connect to a database, and &quot;do&quot; method takes care of the rest (since 1.30_01, and without creating DBI's statement handles internally since 1.47_01). If you do need to use &quot;prepare&quot; or &quot;prepare_cached&quot; (which I don't recommend in this case, because typically there's no placeholder nor reusable part in a dump), you can look at &quot;$sth-&gt;{sqlite_unprepared_statements}&quot; to retrieve what's left, though it usually contains nothing but white spaces.</p> <h3>TYPE statement attribute</h3>
<p>Because of historical reasons, DBD::SQLite's &quot;TYPE&quot; statement handle attribute returns an array ref of string values, contrary to the DBI specification. This value is also less useful for SQLite users because SQLite uses dynamic type system (that means, the datatype of a value is associated with the value itself, not with its container).</p>
<p>As of version 1.61_02, if you set &quot;sqlite_prefer_numeric_type&quot; database handle attribute to true, &quot;TYPE&quot; statement handle attribute returns an array of integer, as an experiment.</p> <h3>Performance</h3>
<p>SQLite is fast, very fast. Matt processed his 72MB log file with it, inserting the data (400,000+ rows) by using transactions and only committing every 1000 rows (otherwise the insertion is quite slow), and then performing queries on the data.</p>
<p>Queries like count(*) and avg(bytes) took fractions of a second to return, but what surprised him most of all was:</p>

<pre>  SELECT url, count(*) as count
  FROM access_log
  GROUP BY url
  ORDER BY count desc
  LIMIT 20
</pre>
<p>To discover the top 20 hit URLs on the site (&lt;http://axkit.org&gt;), and it returned within 2 seconds. He was seriously considering switching his log analysis code to use this little speed demon!</p>
<p>Oh yeah, and that was with no indexes on the table, on a 400MHz PIII.</p>
<p>For best performance be sure to tune your hdparm settings if you are using linux. Also you might want to set:</p>

<pre>  PRAGMA synchronous = OFF
</pre>
<p>Which will prevent SQLite from doing fsync's when writing (which slows down non-transactional writes significantly) at the expense of some peace of mind. Also try playing with the cache_size pragma.</p>
<p>The memory usage of SQLite can also be tuned using the cache_size pragma.</p>

<pre>  $dbh-&gt;do(&quot;PRAGMA cache_size = 800000&quot;);
</pre>
<p>The above will allocate 800M for DB cache; the default is 2M. Your sweet spot probably lies somewhere in between.</p> <h2>DRIVER PRIVATE ATTRIBUTES</h2> <h3>Database Handle Attributes</h3>
<dl> 
<dt>sqlite_version</dt> 
<dd>Returns the version of the SQLite library which <b>DBD::SQLite</b> is using, e.g., &quot;3.26.0&quot;. Can only be read.</dd> 
<dt>sqlite_string_mode</dt> 
<dd>SQLite strings are simple arrays of bytes, but Perl strings can store any arbitrary Unicode code point. Thus, DBD::SQLite has to adopt some method of translating between those two models. This parameter defines that translation. <p>Accepted values are the following constants:</p> </dd>
</dl> <ul> <li>DBD_SQLITE_STRING_MODE_BYTES: All strings are assumed to represent bytes. A Perl string that contains any code point above 255 will trigger an exception. This is appropriate for Latin-1 strings, binary data, pre-encoded UTF-8 strings, etc.</li> <li>DBD_SQLITE_STRING_MODE_UNICODE_FALLBACK: All Perl strings are encoded to UTF-8 before being given to SQLite. Perl will <b>try</b> to decode SQLite strings as UTF-8 when giving them to Perl. Should any such string not be valid UTF-8, a warning is thrown, and the string is left undecoded. <p>This is appropriate for strings that are decoded to characters via, e.g., &quot;decode&quot; in Encode.</p> <p>Also note that, due to some bizarreness in SQLite's type system (see &lt;https://www.sqlite.org/datatype3.html&gt;), if you want to retain blob-style behavior for <b>some</b> columns under DBD_SQLITE_STRING_MODE_UNICODE_FALLBACK (say, to store images in the database), you have to state so explicitly using the 3-argument form of &quot;bind_param&quot; in DBI when doing updates:</p>  <pre>  use DBI qw(:sql_types);
  use DBD::SQLite::Constants ':dbd_sqlite_string_mode';
  $dbh-&gt;{sqlite_string_mode} = DBD_SQLITE_STRING_MODE_UNICODE_FALLBACK;
  my $sth = $dbh-&gt;prepare(&quot;INSERT INTO mytable (blobcolumn) VALUES (?)&quot;);
  # Binary_data will be stored as is.
  $sth-&gt;bind_param(1, $binary_data, SQL_BLOB);
    </pre> <p>Defining the column type as &quot;BLOB&quot; in the DDL is <b>not</b> sufficient.</p> </li> <li>DBD_SQLITE_STRING_MODE_UNICODE_STRICT: Like DBD_SQLITE_STRING_MODE_UNICODE_FALLBACK but usually throws an exception rather than a warning if SQLite sends invalid UTF-8. (In Perl callbacks from SQLite we still warn instead.)</li> <li>DBD_SQLITE_STRING_MODE_UNICODE_NAIVE: Like DBD_SQLITE_STRING_MODE_UNICODE_FALLBACK but uses a &quot;naïve&quot; UTF-8 decoding method that forgoes validation. This is marginally faster than a validated decode, but it can also <b>corrupt</b> <b>Perl</b> <b>itself!</b></li> <li>DBD_SQLITE_STRING_MODE_PV (default, but <b>DO</b> <b>NOT</b> <b>USE</b>): Like DBD_SQLITE_STRING_MODE_BYTES, but when translating Perl strings to SQLite the Perl string's internal byte buffer is given to SQLite. <b>This</b> <b>is</b> <b>bad</b>, but it's been the default for many years, and changing that would break existing applications.</li>
</ul> 
<dl> 
<dt>&quot;sqlite_unicode&quot; or &quot;unicode&quot; (deprecated)</dt> 
<dd>If truthy, equivalent to setting &quot;sqlite_string_mode&quot; to DBD_SQLITE_STRING_MODE_UNICODE_NAIVE; if falsy, equivalent to DBD_SQLITE_STRING_MODE_PV. <p>Prefer &quot;sqlite_string_mode&quot; in all new code.</p> </dd> 
<dt>sqlite_allow_multiple_statements</dt> 
<dd>If you set this to true, &quot;do&quot; method will process multiple statements at one go. This may be handy, but with performance penalty. See above for details.</dd> 
<dt>sqlite_use_immediate_transaction</dt> 
<dd>If you set this to true, DBD::SQLite tries to issue a &quot;begin immediate transaction&quot; (instead of &quot;begin transaction&quot;) when necessary. See above for details. <p>As of version 1.38_01, this attribute is set to true by default. If you really need to use &quot;deferred&quot; transactions for some reasons, set this to false explicitly.</p> </dd> 
<dt>sqlite_see_if_its_a_number</dt> 
<dd>If you set this to true, DBD::SQLite tries to see if the bind values are number or not, and does not quote if they are numbers. See above for details.</dd> 
<dt>sqlite_extended_result_codes</dt> 
<dd>If set to true, DBD::SQLite uses extended result codes where appropriate (see &lt;https://www.sqlite.org/rescode.html&gt;).</dd> 
<dt>sqlite_defensive</dt> 
<dd>If set to true, language features that allow ordinary SQL to deliberately corrupt the database file are prohibited.</dd>
</dl> <h3>Statement Handle Attributes</h3>
<dl> 
<dt>sqlite_unprepared_statements</dt> 
<dd>Returns an unprepared part of the statement you pass to &quot;prepare&quot;. Typically this contains nothing but white spaces after a semicolon. See above for details.</dd>
</dl> <h2>METHODS</h2>
<p>See also to the DBI documentation for the details of other common methods.</p> <h3>table_info</h3>
<pre>  $sth = $dbh-&gt;table_info(undef, $schema, $table, $type, \%attr);
</pre>
<p>Returns all tables and schemas (databases) as specified in &quot;table_info&quot; in DBI. The schema and table arguments will do a &quot;LIKE&quot; search. You can specify an ESCAPE character by including an 'Escape' attribute in \%attr. The $type argument accepts a comma separated list of the following types 'TABLE', 'INDEX', 'VIEW', 'TRIGGER', 'LOCAL TEMPORARY' and 'SYSTEM TABLE' (by default all are returned). Note that a statement handle is returned, and not a direct list of tables.</p>
<p>The following fields are returned:</p>
<p><b>TABLE_CAT</b>: Always NULL, as SQLite does not have the concept of catalogs.</p>
<p><b>TABLE_SCHEM</b>: The name of the schema (database) that the table or view is in. The default schema is 'main', temporary tables are in 'temp' and other databases will be in the name given when the database was attached.</p>
<p><b>TABLE_NAME</b>: The name of the table or view.</p>
<p><b>TABLE_TYPE</b>: The type of object returned. Will be one of 'TABLE', 'INDEX', 'VIEW', 'TRIGGER', 'LOCAL TEMPORARY' or 'SYSTEM TABLE'.</p> <h3>primary_key, primary_key_info</h3>
<pre>  @names = $dbh-&gt;primary_key(undef, $schema, $table);
  $sth   = $dbh-&gt;primary_key_info(undef, $schema, $table, \%attr);
</pre>
<p>You can retrieve primary key names or more detailed information. As noted above, SQLite does not have the concept of catalogs, so the first argument of the methods is usually &quot;undef&quot;, and you'll usually set &quot;undef&quot; for the second one (unless you want to know the primary keys of temporary tables).</p> <h3>foreign_key_info</h3>
<pre>  $sth = $dbh-&gt;foreign_key_info(undef, $pk_schema, $pk_table,
                                undef, $fk_schema, $fk_table);
</pre>
<p>Returns information about foreign key constraints, as specified in &quot;foreign_key_info&quot; in DBI, but with some limitations :</p>
<dl> 
<dt>•</dt> 
<dd>information in rows returned by the $sth is incomplete with respect to the &quot;foreign_key_info&quot; in DBI specification. All requested fields are present, but the content is &quot;undef&quot; for some of them.</dd>
</dl>
<p>The following nonempty fields are returned :</p>
<p><b>PKTABLE_NAME</b>: The primary (unique) key table identifier.</p>
<p><b>PKCOLUMN_NAME</b>: The primary (unique) key column identifier.</p>
<p><b>FKTABLE_NAME</b>: The foreign key table identifier.</p>
<p><b>FKCOLUMN_NAME</b>: The foreign key column identifier.</p>
<p><b>KEY_SEQ</b>: The column sequence number (starting with 1), when several columns belong to a same constraint.</p>
<p><b>UPDATE_RULE</b>: The referential action for the UPDATE rule. The following codes are defined:</p>

<pre>  CASCADE              0
  RESTRICT             1
  SET NULL             2
  NO ACTION            3
  SET DEFAULT          4
</pre>
<p>Default is 3 ('NO ACTION').</p>
<p><b>DELETE_RULE</b>: The referential action for the DELETE rule. The codes are the same as for UPDATE_RULE.</p>
<p><b>DEFERRABILITY</b>: The following codes are defined:</p>

<pre>  INITIALLY DEFERRED   5
  INITIALLY IMMEDIATE  6
  NOT DEFERRABLE       7
</pre>
<p><b>UNIQUE_OR_PRIMARY</b>: Whether the column is primary or unique.</p>
<p><b>Note</b>: foreign key support in SQLite must be explicitly turned on through a &quot;PRAGMA&quot; command; see &quot;Foreign keys&quot; earlier in this manual.</p> <h3>statistics_info</h3>
<pre>  $sth = $dbh-&gt;statistics_info(undef, $schema, $table,
                                $unique_only, $quick);
</pre>
<p>Returns information about a table and it's indexes, as specified in &quot;statistics_info&quot; in DBI, but with some limitations :</p>
<dl> 
<dt>•</dt> 
<dd>information in rows returned by the $sth is incomplete with respect to the &quot;statistics_info&quot; in DBI specification. All requested fields are present, but the content is &quot;undef&quot; for some of them.</dd>
</dl>
<p>The following nonempty fields are returned :</p>
<p><b>TABLE_SCHEM</b>: The name of the schema (database) that the table is in. The default schema is 'main', temporary tables are in 'temp' and other databases will be in the name given when the database was attached.</p>
<p><b>TABLE_NAME</b>: The name of the table</p>
<p><b>NON_UNIQUE</b>: Contains 0 for unique indexes, 1 for non-unique indexes</p>
<p><b>INDEX_NAME</b>: The name of the index</p>
<p><b>TYPE</b>: SQLite uses 'btree' for all it's indexes</p>
<p><b>ORDINAL_POSITION</b>: Column sequence number (starting with 1).</p>
<p><b>COLUMN_NAME</b>: The name of the column</p> <h3>ping</h3>
<pre>  my $bool = $dbh-&gt;ping;
</pre>
<p>returns true if the database file exists (or the database is in-memory), and the database connection is active.</p> <h2>DRIVER PRIVATE METHODS</h2>
<p>The following methods can be called via the <b>func()</b> method with a little tweak, but the use of <b>func()</b> method is now discouraged by the DBI author for various reasons (see DBI's document &lt;https://metacpan.org/pod/DBI::DBD#Using-<b>install_method()</b>-to-expose-driver-private-methods&gt; for details). So, if you're using DBI &gt;= 1.608, use these &quot;sqlite_&quot; methods. If you need to use an older DBI, you can call these like this:</p>

<pre>  $dbh-&gt;func( ..., &quot;(method name without sqlite_ prefix)&quot; );
</pre>
<p>Exception: &quot;sqlite_trace&quot; should always be called as is, even with func() method (to avoid conflict with DBI's <b>trace()</b> method).</p>

<pre>  $dbh-&gt;func( ..., &quot;sqlite_trace&quot;);
</pre> <h3>$dbh-&gt;<b>sqlite_last_insert_rowid()</b></h3>
<p>This method returns the last inserted rowid. If you specify an INTEGER PRIMARY KEY as the first column in your table, that is the column that is returned. Otherwise, it is the hidden ROWID column. See the SQLite docs for details.</p>
<p>Generally you should not be using this method. Use the DBI last_insert_id method instead. The usage of this is:</p>

<pre>  $h-&gt;last_insert_id($catalog, $schema, $table_name, $field_name [, \%attr ])
</pre>
<p>Running &quot;$h-&gt;last_insert_id(&quot;&quot;,&quot;&quot;,&quot;&quot;,&quot;&quot;)&quot; is the equivalent of running &quot;$dbh-&gt;sqlite_last_insert_rowid()&quot; directly.</p> <h3>$dbh-&gt;<b>sqlite_db_filename()</b></h3>
<p>Retrieve the current (main) database filename. If the database is in-memory or temporary, this returns an empty string, or &quot;undef&quot;.</p> <h3>$dbh-&gt;<b>sqlite_busy_timeout()</b></h3>
<p>Retrieve the current busy timeout.</p> <h3>$dbh-&gt;sqlite_busy_timeout( $ms )</h3>
<p>Set the current busy timeout. The timeout is in milliseconds.</p> <h3>$dbh-&gt;sqlite_create_function( $name, $argc, $code_ref, $flags )</h3>
<p>This method will register a new function which will be usable in an SQL query. The method's parameters are:</p>
<dl> 
<dt>$name</dt> 
<dd>The name of the function. This is the name of the function as it will be used from SQL.</dd> 
<dt>$argc</dt> 
<dd>The number of arguments taken by the function. If this number is -1, the function can take any number of arguments.</dd> 
<dt>$code_ref</dt> 
<dd>This should be a reference to the function's implementation.</dd> 
<dt>$flags</dt> 
<dd>You can optionally pass an extra flag bit to create_function, which then would be ORed with SQLITE_UTF8 (default). As of 1.47_02 (SQLite 3.8.9), only meaning bit is SQLITE_DETERMINISTIC (introduced at SQLite 3.8.3), which can make the function perform better. See C API documentation at &lt;http://sqlite.org/c3ref/create_function.html&gt; for details.</dd>
</dl>
<p>For example, here is how to define a <b>now()</b> function which returns the current number of seconds since the epoch:</p>

<pre>  $dbh-&gt;sqlite_create_function( 'now', 0, sub { return time } );
</pre>
<p>After this, it could be used from SQL as:</p>

<pre>  INSERT INTO mytable ( now() );
</pre>
<p>The function should return a scalar value, and the value is treated as a text (or a number if appropriate) by default. If you do need to specify a type of the return value (like BLOB), you can return a reference to an array that contains the value and the type, as of 1.65_01.</p>

<pre>  $dbh-&gt;sqlite_create_function( 'md5', 1, sub { return [md5($_[0]), SQL_BLOB] } );
</pre>
<p><i>REGEXP function</i></p>
<p>SQLite includes syntactic support for an infix operator 'REGEXP', but without any implementation. The &quot;DBD::SQLite&quot; driver automatically registers an implementation that performs standard perl regular expression matching, using current locale. So for example you can search for words starting with an 'A' with a query like</p>

<pre>  SELECT * from table WHERE column REGEXP '\bA\w+'
</pre>
<p>If you want case-insensitive searching, use perl regex flags, like this :</p>

<pre>  SELECT * from table WHERE column REGEXP '(?i:\bA\w+)'
</pre>
<p>The default REGEXP implementation can be overridden through the &quot;create_function&quot; API described above.</p>
<p>Note that regexp matching will <b>not</b> use SQLite indices, but will iterate over all rows, so it could be quite costly in terms of performance.</p> <h3>$dbh-&gt;sqlite_create_collation( $name, $code_ref )</h3>
<p>This method manually registers a new function which will be usable in an SQL query as a COLLATE option for sorting. Such functions can also be registered automatically on demand: see section &quot;COLLATION FUNCTIONS&quot; below.</p>
<p>The method's parameters are:</p>
<dl> 
<dt>$name</dt> 
<dd>The name of the function exposed to SQL.</dd> 
<dt>$code_ref</dt> 
<dd>Reference to the function's implementation. The driver will check that this is a proper sorting function.</dd>
</dl> <h3>$dbh-&gt;sqlite_collation_needed( $code_ref )</h3>
<p>This method manually registers a callback function that will be invoked whenever an undefined collation sequence is required from an SQL statement. The callback is invoked as</p>

<pre>  $code_ref-&gt;($dbh, $collation_name)
</pre>
<p>and should register the desired collation using &quot;sqlite_create_collation&quot;.</p>
<p>An initial callback is already registered by &quot;DBD::SQLite&quot;, so for most common cases it will be simpler to just add your collation sequences in the %DBD::SQLite::COLLATION hash (see section &quot;COLLATION FUNCTIONS&quot; below).</p> <h3>$dbh-&gt;sqlite_create_aggregate( $name, $argc, $pkg, $flags )</h3>
<p>This method will register a new aggregate function which can then be used from SQL. The method's parameters are:</p>
<dl> 
<dt>$name</dt> 
<dd>The name of the aggregate function, this is the name under which the function will be available from SQL.</dd> 
<dt>$argc</dt> 
<dd>This is an integer which tells the SQL parser how many arguments the function takes. If that number is -1, the function can take any number of arguments.</dd> 
<dt>$pkg</dt> 
<dd>This is the package which implements the aggregator interface.</dd> 
<dt>$flags</dt> 
<dd>You can optionally pass an extra flag bit to create_aggregate, which then would be ORed with SQLITE_UTF8 (default). As of 1.47_02 (SQLite 3.8.9), only meaning bit is SQLITE_DETERMINISTIC (introduced at SQLite 3.8.3), which can make the function perform better. See C API documentation at &lt;http://sqlite.org/c3ref/create_function.html&gt; for details.</dd>
</dl>
<p>The aggregator interface consists of defining three methods:</p>
<dl> 
<dt><b>new()</b></dt> 
<dd>This method will be called once to create an object which should be used to aggregate the rows in a particular group. The <b>step()</b> and <b>finalize()</b> methods will be called upon the reference return by the method.</dd> 
<dt>step(@_)</dt> 
<dd>This method will be called once for each row in the aggregate.</dd> 
<dt><b>finalize()</b></dt> 
<dd>This method will be called once all rows in the aggregate were processed and it should return the aggregate function's result. When there is no rows in the aggregate, <b>finalize()</b> will be called right after <b>new()</b>.</dd>
</dl>
<p>Here is a simple aggregate function which returns the variance (example adapted from pysqlite):</p>

<pre>  package variance;
  
  sub new { bless [], shift; }
  
  sub step {
      my ( $self, $value ) = @_;
  
      push @$self, $value;
  }
  
  sub finalize {
      my $self = $_[0];
  
      my $n = @$self;
  
      # Variance is NULL unless there is more than one row
      return undef unless $n || $n == 1;
  
      my $mu = 0;
      foreach my $v ( @$self ) {
          $mu += $v;
      }
      $mu /= $n;
  
      my $sigma = 0;
      foreach my $v ( @$self ) {
          $sigma += ($v - $mu)**2;
      }
      $sigma = $sigma / ($n - 1);
  
      return $sigma;
  }
  
  $dbh-&gt;sqlite_create_aggregate( &quot;variance&quot;, 1, 'variance' );
</pre>
<p>The aggregate function can then be used as:</p>

<pre>  SELECT group_name, variance(score)
  FROM results
  GROUP BY group_name;
</pre>
<p>For more examples, see the DBD::SQLite::Cookbook.</p> <h3>$dbh-&gt;sqlite_progress_handler( $n_opcodes, $code_ref )</h3>
<p>This method registers a handler to be invoked periodically during long running calls to SQLite.</p>
<p>An example use for this interface is to keep a GUI updated during a large query. The parameters are:</p>
<dl> 
<dt>$n_opcodes</dt> 
<dd>The progress handler is invoked once for every $n_opcodes virtual machine opcodes in SQLite.</dd> 
<dt>$code_ref</dt> 
<dd>Reference to the handler subroutine. If the progress handler returns non-zero, the SQLite operation is interrupted. This feature can be used to implement a &quot;Cancel&quot; button on a GUI dialog box. <p>Set this argument to &quot;undef&quot; if you want to unregister a previous progress handler.</p> </dd>
</dl> <h3>$dbh-&gt;sqlite_commit_hook( $code_ref )</h3>
<p>This method registers a callback function to be invoked whenever a transaction is committed. Any callback set by a previous call to &quot;sqlite_commit_hook&quot; is overridden. A reference to the previous callback (if any) is returned. Registering an &quot;undef&quot; disables the callback.</p>
<p>When the commit hook callback returns zero, the commit operation is allowed to continue normally. If the callback returns non-zero, then the commit is converted into a rollback (in that case, any attempt to <i>explicitly</i> call &quot;$dbh-&gt;rollback()&quot; afterwards would yield an error).</p> <h3>$dbh-&gt;sqlite_rollback_hook( $code_ref )</h3>
<p>This method registers a callback function to be invoked whenever a transaction is rolled back. Any callback set by a previous call to &quot;sqlite_rollback_hook&quot; is overridden. A reference to the previous callback (if any) is returned. Registering an &quot;undef&quot; disables the callback.</p> <h3>$dbh-&gt;sqlite_update_hook( $code_ref )</h3>
<p>This method registers a callback function to be invoked whenever a row is updated, inserted or deleted. Any callback set by a previous call to &quot;sqlite_update_hook&quot; is overridden. A reference to the previous callback (if any) is returned. Registering an &quot;undef&quot; disables the callback.</p>
<p>The callback will be called as</p>

<pre>  $code_ref-&gt;($action_code, $database, $table, $rowid)
</pre>
<p>where</p>
<dl> 
<dt>$action_code</dt> 
<dd>is an integer equal to either &quot;DBD::SQLite::INSERT&quot;, &quot;DBD::SQLite::DELETE&quot; or &quot;DBD::SQLite::UPDATE&quot; (see &quot;Action Codes&quot;);</dd> 
<dt>$database</dt> 
<dd>is the name of the database containing the affected row;</dd> 
<dt>$table</dt> 
<dd>is the name of the table containing the affected row;</dd> 
<dt>$rowid</dt> 
<dd>is the unique 64-bit signed integer key of the affected row within that table.</dd>
</dl> <h3>$dbh-&gt;sqlite_set_authorizer( $code_ref )</h3>
<p>This method registers an authorizer callback to be invoked whenever SQL statements are being compiled by the &quot;prepare&quot; in DBI method. The authorizer callback should return &quot;DBD::SQLite::OK&quot; to allow the action, &quot;DBD::SQLite::IGNORE&quot; to disallow the specific action but allow the SQL statement to continue to be compiled, or &quot;DBD::SQLite::DENY&quot; to cause the entire SQL statement to be rejected with an error. If the authorizer callback returns any other value, then &quot;prepare&quot; call that triggered the authorizer will fail with an error message.</p>
<p>An authorizer is used when preparing SQL statements from an untrusted source, to ensure that the SQL statements do not try to access data they are not allowed to see, or that they do not try to execute malicious statements that damage the database. For example, an application may allow a user to enter arbitrary SQL queries for evaluation by a database. But the application does not want the user to be able to make arbitrary changes to the database. An authorizer could then be put in place while the user-entered SQL is being prepared that disallows everything except SELECT statements.</p>
<p>The callback will be called as</p>

<pre>  $code_ref-&gt;($action_code, $string1, $string2, $database, $trigger_or_view)
</pre>
<p>where</p>
<dl> 
<dt>$action_code</dt> 
<dd>is an integer that specifies what action is being authorized (see &quot;Action Codes&quot;).</dd> 
<dt>$string1, $string2</dt> 
<dd>are strings that depend on the action code (see &quot;Action Codes&quot;).</dd> 
<dt>$database</dt> 
<dd>is the name of the database (&quot;main&quot;, &quot;temp&quot;, etc.) if applicable.</dd> 
<dt>$trigger_or_view</dt> 
<dd>is the name of the inner-most trigger or view that is responsible for the access attempt, or &quot;undef&quot; if this access attempt is directly from top-level SQL code.</dd>
</dl> <h3>$dbh-&gt;sqlite_backup_from_file( $filename )</h3>
<p>This method accesses the SQLite Online Backup API, and will take a backup of the named database file, copying it to, and overwriting, your current database connection. This can be particularly handy if your current connection is to the special :memory: database, and you wish to populate it from an existing DB.</p> <h3>$dbh-&gt;sqlite_backup_to_file( $filename )</h3>
<p>This method accesses the SQLite Online Backup API, and will take a backup of the currently connected database, and write it out to the named file.</p> <h3>$dbh-&gt;sqlite_backup_from_dbh( $another_dbh )</h3>
<p>This method accesses the SQLite Online Backup API, and will take a backup of the database for the passed handle, copying it to, and overwriting, your current database connection. This can be particularly handy if your current connection is to the special :memory: database, and you wish to populate it from an existing DB. You can use this to backup from an in-memory database to another in-memory database.</p> <h3>$dbh-&gt;sqlite_backup_to_dbh( $another_dbh )</h3>
<p>This method accesses the SQLite Online Backup API, and will take a backup of the currently connected database, and write it out to the passed database handle.</p> <h3>$dbh-&gt;sqlite_enable_load_extension( $bool )</h3>
<p>Calling this method with a true value enables loading (external) SQLite3 extensions. After the call, you can load extensions like this:</p>

<pre>  $dbh-&gt;sqlite_enable_load_extension(1);
  $sth = $dbh-&gt;prepare(&quot;select load_extension('libmemvfs.so')&quot;)
  or die &quot;Cannot prepare: &quot; . $dbh-&gt;errstr();
</pre> <h3>$dbh-&gt;sqlite_load_extension( $file, $proc )</h3>
<p>Loading an extension by a select statement (with the &quot;load_extension&quot; SQLite3 function like above) has some limitations. If the extension you want to use creates other functions that are not native to SQLite, use this method instead. $file (a path to the extension) is mandatory, and $proc (an entry point name) is optional. You need to call &quot;sqlite_enable_load_extension&quot; before calling &quot;sqlite_load_extension&quot;:</p>

<pre>  $dbh-&gt;sqlite_enable_load_extension(1);
  $dbh-&gt;sqlite_load_extension('libsqlitefunctions.so')
  or die &quot;Cannot load extension: &quot; . $dbh-&gt;errstr();
</pre>
<p>If the extension uses SQLite mutex functions like &quot;sqlite3_mutex_enter&quot;, then the extension should be compiled with the same &quot;SQLITE_THREADSAFE&quot; compile-time setting as this module, see DBD::SQLite::compile_options().</p> <h3>$dbh-&gt;sqlite_trace( $code_ref )</h3>
<p>This method registers a trace callback to be invoked whenever SQL statements are being run.</p>
<p>The callback will be called as</p>

<pre>  $code_ref-&gt;($statement)
</pre>
<p>where</p>
<dl> 
<dt>$statement</dt> 
<dd>is a UTF-8 rendering of the SQL statement text as the statement first begins executing.</dd>
</dl>
<p>Additional callbacks might occur as each triggered subprogram is entered. The callbacks for triggers contain a UTF-8 SQL comment that identifies the trigger.</p>
<p>See also &quot;TRACING&quot; in DBI for better tracing options.</p> <h3>$dbh-&gt;sqlite_profile( $code_ref )</h3>
<p>This method registers a profile callback to be invoked whenever a SQL statement finishes.</p>
<p>The callback will be called as</p>

<pre>  $code_ref-&gt;($statement, $elapsed_time)
</pre>
<p>where</p>
<dl> 
<dt>$statement</dt> 
<dd>is the original statement text (without bind parameters).</dd> 
<dt>$elapsed_time</dt> 
<dd>is an estimate of wall-clock time of how long that statement took to run (in milliseconds).</dd>
</dl>
<p>This method is considered experimental and is subject to change in future versions of SQLite.</p>
<p>See also DBI::Profile for better profiling options.</p> <h3>$dbh-&gt;sqlite_table_column_metadata( $dbname, $tablename, $columnname )</h3>
<p>is for internal use only.</p> <h3>$dbh-&gt;<b>sqlite_db_status()</b></h3>
<p>Returns a hash reference that holds a set of status information of database connection such as cache usage. See &lt;https://www.sqlite.org/c3ref/c_dbstatus_options.html&gt; for details. You may also pass 0 as an argument to reset the status.</p> <h3>$sth-&gt;<b>sqlite_st_status()</b></h3>
<p>Returns a hash reference that holds a set of status information of SQLite statement handle such as full table scan count. See &lt;https://www.sqlite.org/c3ref/c_stmtstatus_counter.html&gt; for details. Statement status only holds the current value.</p>

<pre>  my $status = $sth-&gt;sqlite_st_status();
  my $cur = $status-&gt;{fullscan_step};
</pre>
<p>You may also pass 0 as an argument to reset the status.</p> <h3>$dbh-&gt;sqlite_db_config( $id, $new_integer_value )</h3>
<p>You can change how the connected database should behave like this:</p>

<pre>  use DBD::SQLite::Constants qw/:database_connection_configuration_options/;
  
  my $dbh = DBI-&gt;connect('dbi:SQLite::memory:');
  # This disables language features that allow ordinary SQL
  # to deliberately corrupt the database file
  $dbh-&gt;sqlite_db_config( SQLITE_DBCONFIG_DEFENSIVE, 1 );
  
  # This disables two-arg version of fts3_tokenizer.
  $dbh-&gt;sqlite_db_config( SQLITE_DBCONFIG_ENABLE_FTS3_TOKENIZER, 0 );
</pre>
<p>&quot;sqlite_db_config&quot; returns the new value after the call. If you just want to know the current value without changing anything, pass a negative integer value.</p>

<pre>  my $current_value = $dbh-&gt;sqlite_db_config( SQLITE_DBCONFIG_DEFENSIVE, -1 );
</pre>
<p>As of this writing, &quot;sqlite_db_config&quot; only supports options that set an integer value. &quot;SQLITE_DBCONFIG_LOOKASIDE&quot; and &quot;SQLITE_DBCONFIG_MAINDBNAME&quot; are not supported. See also &quot;https://www.sqlite.org/capi3ref.html#sqlite3_db_config&quot; for details.</p> <h3>$dbh-&gt;<b>sqlite_create_module()</b></h3>
<p>Registers a name for a <i>virtual table module</i>. Module names must be registered before creating a new virtual table using the module and before using a preexisting virtual table for the module. Virtual tables are explained in DBD::SQLite::VirtualTable.</p> <h3>$dbh-&gt;sqlite_limit( $category_id, $new_value )</h3>
<p>Sets a new run-time limit for the category, and returns the current limit. If the new value is a negative number (or omitted), the limit is unchanged and just returns the current limit. Category ids (SQLITE_LIMIT_LENGTH, SQLITE_LIMIT_VARIABLE_NUMBER, etc) can be imported from DBD::SQLite::Constants.</p> <h3>$dbh-&gt;<b>sqlite_get_autocommit()</b></h3>
<p>Returns true if the internal SQLite connection is in an autocommit mode. This does not always return the same value as &quot;$dbh-&gt;{AutoCommit}&quot;. This returns false if you explicitly issue a &quot;&lt;BEGIN&quot;&gt; statement.</p> <h3>$dbh-&gt;<b>sqlite_txn_state()</b></h3>
<p>Returns the internal transaction status of SQLite (not of DBI). Return values (SQLITE_TXN_NONE, SQLITE_TXN_READ, SQLITE_TXN_WRITE) can be imported from DBD::SQLite::Constants. You may pass an optional schema name (usually &quot;main&quot;). If SQLite does not support this function, or if you pass a wrong schema name, -1 is returned.</p> <h3>$dbh-&gt;<b>sqlite_error_offset()</b></h3>
<p>Returns the byte offset of the start of a problematic input SQL token or -1 if the most recent error does not reference a specific token in the input SQL (or DBD::SQLite is built with an older version of SQLite).</p> <h2>DRIVER FUNCTIONS</h2> <h3><b>DBD::SQLite::compile_options()</b></h3>
<p>Returns an array of compile options (available since SQLite 3.6.23, bundled in DBD::SQLite 1.30_01), or an empty array if the bundled library is old or compiled with SQLITE_OMIT_COMPILEOPTION_DIAGS.</p> <h3><b>DBD::SQLite::sqlite_status()</b></h3>
<p>Returns a hash reference that holds a set of status information of SQLite runtime such as memory usage or page cache usage (see &lt;https://www.sqlite.org/c3ref/c_status_malloc_count.html&gt; for details). Each of the entry contains the current value and the highwater value.</p>

<pre>  my $status = DBD::SQLite::sqlite_status();
  my $cur  = $status-&gt;{memory_used}{current};
  my $high = $status-&gt;{memory_used}{highwater};
</pre>
<p>You may also pass 0 as an argument to reset the status.</p> <h3>DBD::SQLite::strlike($pattern, $string, $escape_char), DBD::SQLite::strglob($pattern, $string)</h3>
<p>As of 1.49_05 (SQLite 3.10.0), you can use these two functions to see if a string matches a pattern. These may be useful when you create a virtual table or a custom function. See &lt;http://sqlite.org/c3ref/strlike.html&gt; and &lt;http://sqlite.org/c3ref/strglob.html&gt; for details.</p> <h2>DRIVER CONSTANTS</h2>
<p>A subset of SQLite C constants are made available to Perl, because they may be needed when writing hooks or authorizer callbacks. For accessing such constants, the &quot;DBD::SQLite&quot; module must be explicitly &quot;use&quot;d at compile time. For example, an authorizer that forbids any DELETE operation would be written as follows :</p>

<pre>  use DBD::SQLite;
  $dbh-&gt;sqlite_set_authorizer(sub {
    my $action_code = shift;
    return $action_code == DBD::SQLite::DELETE ? DBD::SQLite::DENY
                                               : DBD::SQLite::OK;
  });
</pre>
<p>The list of constants implemented in &quot;DBD::SQLite&quot; is given below; more information can be found ad at &lt;https://www.sqlite.org/c3ref/constlist.html&gt;.</p> <h3>Authorizer Return Codes</h3>
<pre>  OK
  DENY
  IGNORE
</pre> <h3>Action Codes</h3>
<p>The &quot;set_authorizer&quot; method registers a callback function that is invoked to authorize certain SQL statement actions. The first parameter to the callback is an integer code that specifies what action is being authorized. The second and third parameters to the callback are strings, the meaning of which varies according to the action code. Below is the list of action codes, together with their associated strings.</p>

<pre>  # constant              string1         string2
  # ========              =======         =======
  CREATE_INDEX            Index Name      Table Name
  CREATE_TABLE            Table Name      undef
  CREATE_TEMP_INDEX       Index Name      Table Name
  CREATE_TEMP_TABLE       Table Name      undef
  CREATE_TEMP_TRIGGER     Trigger Name    Table Name
  CREATE_TEMP_VIEW        View Name       undef
  CREATE_TRIGGER          Trigger Name    Table Name
  CREATE_VIEW             View Name       undef
  DELETE                  Table Name      undef
  DROP_INDEX              Index Name      Table Name
  DROP_TABLE              Table Name      undef
  DROP_TEMP_INDEX         Index Name      Table Name
  DROP_TEMP_TABLE         Table Name      undef
  DROP_TEMP_TRIGGER       Trigger Name    Table Name
  DROP_TEMP_VIEW          View Name       undef
  DROP_TRIGGER            Trigger Name    Table Name
  DROP_VIEW               View Name       undef
  INSERT                  Table Name      undef
  PRAGMA                  Pragma Name     1st arg or undef
  READ                    Table Name      Column Name
  SELECT                  undef           undef
  TRANSACTION             Operation       undef
  UPDATE                  Table Name      Column Name
  ATTACH                  Filename        undef
  DETACH                  Database Name   undef
  ALTER_TABLE             Database Name   Table Name
  REINDEX                 Index Name      undef
  ANALYZE                 Table Name      undef
  CREATE_VTABLE           Table Name      Module Name
  DROP_VTABLE             Table Name      Module Name
  FUNCTION                undef           Function Name
  SAVEPOINT               Operation       Savepoint Name
</pre> <h2>COLLATION FUNCTIONS</h2> <h3>Definition</h3>
<p>SQLite v3 provides the ability for users to supply arbitrary comparison functions, known as user-defined &quot;collation sequences&quot; or &quot;collating functions&quot;, to be used for comparing two text values. &lt;https://www.sqlite.org/datatype3.html#collation&gt; explains how collations are used in various SQL expressions.</p> <h3>Builtin collation sequences</h3>
<p>The following collation sequences are builtin within SQLite :</p>
<dl> 
<dt><b>BINARY</b></dt> 
<dd>Compares string data using <b>memcmp()</b>, regardless of text encoding.</dd> 
<dt><b>NOCASE</b></dt> 
<dd>The same as binary, except the 26 upper case characters of ASCII are folded to their lower case equivalents before the comparison is performed. Note that only ASCII characters are case folded. SQLite does not attempt to do full UTF case folding due to the size of the tables required.</dd> 
<dt><b>RTRIM</b></dt> 
<dd>The same as binary, except that trailing space characters are ignored.</dd>
</dl>
<p>In addition, &quot;DBD::SQLite&quot; automatically installs the following collation sequences :</p>
<dl> 
<dt><b>perl</b></dt> 
<dd>corresponds to the Perl &quot;cmp&quot; operator</dd> 
<dt><b>perllocale</b></dt> 
<dd>Perl &quot;cmp&quot; operator, in a context where &quot;use locale&quot; is activated.</dd>
</dl> <h3>Usage</h3>
<p>You can write for example</p>

<pre>  CREATE TABLE foo(
      txt1 COLLATE perl,
      txt2 COLLATE perllocale,
      txt3 COLLATE nocase
  )
</pre>
<p>or</p>

<pre>  SELECT * FROM foo ORDER BY name COLLATE perllocale
</pre> <h3>Unicode handling</h3>
<p>Depending on the &quot;$dbh-&gt;{sqlite_string_mode}&quot; value, strings coming from the database and passed to the collation function may be decoded as UTF-8. This only works, though, if the &quot;sqlite_string_mode&quot; attribute is set <b>before</b> the first call to a perl collation sequence. The recommended way to activate unicode is to set &quot;sqlite_string_mode&quot; at connection time:</p>

<pre>  my $dbh = DBI-&gt;connect(
      &quot;dbi:SQLite:dbname=foo&quot;, &quot;&quot;, &quot;&quot;,
      {
          RaiseError         =&gt; 1,
          sqlite_string_mode =&gt; DBD_SQLITE_STRING_MODE_UNICODE_STRICT,
      }
  );
</pre> <h3>Adding user-defined collations</h3>
<p>The native SQLite API for adding user-defined collations is exposed through methods &quot;sqlite_create_collation&quot; and &quot;sqlite_collation_needed&quot;.</p>
<p>To avoid calling these functions every time a $dbh handle is created, &quot;DBD::SQLite&quot; offers a simpler interface through the %DBD::SQLite::COLLATION hash : just insert your own collation functions in that hash, and whenever an unknown collation name is encountered in SQL, the appropriate collation function will be loaded on demand from the hash. For example, here is a way to sort text values regardless of their accented characters :</p>

<pre>  use DBD::SQLite;
  $DBD::SQLite::COLLATION{no_accents} = sub {
    my ( $a, $b ) = map lc, @_;
    tr[àâáäåãçðèêéëìîíïñòôóöõøùûúüý]
      [aaaaaacdeeeeiiiinoooooouuuuy] for $a, $b;
    $a cmp $b;
  };
  my $dbh  = DBI-&gt;connect(&quot;dbi:SQLite:dbname=dbfile&quot;);
  my $sql  = &quot;SELECT ... FROM ... ORDER BY ... COLLATE no_accents&quot;);
  my $rows = $dbh-&gt;selectall_arrayref($sql);
</pre>
<p>The builtin &quot;perl&quot; or &quot;perllocale&quot; collations are predefined in that same hash.</p>
<p>The COLLATION hash is a global registry within the current process; hence there is a risk of undesired side-effects. Therefore, to prevent action at distance, the hash is implemented as a &quot;write-only&quot; hash, that will happily accept new entries, but will raise an exception if any attempt is made to override or delete a existing entry (including the builtin &quot;perl&quot; and &quot;perllocale&quot;).</p>
<p>If you really, really need to change or delete an entry, you can always grab the tied object underneath %DBD::SQLite::COLLATION --- but don't do that unless you really know what you are doing. Also observe that changes in the global hash will not modify existing collations in existing database handles: it will only affect new <i>requests</i> for collations. In other words, if you want to change the behaviour of a collation within an existing $dbh, you need to call the &quot;create_collation&quot; method directly.</p> <h2>FULLTEXT SEARCH</h2>
<p>SQLite is bundled with an extension module for full-text indexing. Tables with this feature enabled can be efficiently queried to find rows that contain one or more instances of some specified words, in any column, even if the table contains many large documents.</p>
<p>Explanations for using this feature are provided in a separate document: see DBD::SQLite::Fulltext_search.</p> <h2>R* TREE SUPPORT</h2>
<p>The RTREE extension module within SQLite adds support for creating a R-Tree, a special index for range and multidimensional queries. This allows users to create tables that can be loaded with (as an example) geospatial data such as latitude/longitude coordinates for buildings within a city :</p>

<pre>  CREATE VIRTUAL TABLE city_buildings USING rtree(
     id,               -- Integer primary key
     minLong, maxLong, -- Minimum and maximum longitude
     minLat, maxLat    -- Minimum and maximum latitude
  );
</pre>
<p>then query which buildings overlap or are contained within a specified region:</p>

<pre>  # IDs that are contained within query coordinates
  my $contained_sql = &lt;&lt;&quot;&quot;;
  SELECT id FROM city_buildings
     WHERE  minLong &gt;= ? AND maxLong &lt;= ?
     AND    minLat  &gt;= ? AND maxLat  &lt;= ?
  
  # ... and those that overlap query coordinates
  my $overlap_sql = &lt;&lt;&quot;&quot;;
  SELECT id FROM city_buildings
     WHERE    maxLong &gt;= ? AND minLong &lt;= ?
     AND      maxLat  &gt;= ? AND minLat  &lt;= ?
  
  my $contained = $dbh-&gt;selectcol_arrayref($contained_sql,undef,
                        $minLong, $maxLong, $minLat, $maxLat);
  
  my $overlapping = $dbh-&gt;selectcol_arrayref($overlap_sql,undef,
                        $minLong, $maxLong, $minLat, $maxLat);
</pre>
<p>For more detail, please see the SQLite R-Tree page (&lt;https://www.sqlite.org/rtree.html&gt;). Note that custom R-Tree queries using callbacks, as mentioned in the prior link, have not been implemented yet.</p> <h2>VIRTUAL TABLES IMPLEMENTED IN PERL</h2>
<p>SQLite has a concept of &quot;virtual tables&quot; which look like regular tables but are implemented internally through specific functions. The fulltext or R* tree features described in the previous chapters are examples of such virtual tables, implemented in C code.</p>
<p>&quot;DBD::SQLite&quot; also supports virtual tables implemented in <i>Perl code</i>: see DBD::SQLite::VirtualTable for using or implementing such virtual tables. These can have many interesting uses for joining regular DBMS data with some other kind of data within your Perl programs. Bundled with the present distribution are :</p>
<ul> <li>DBD::SQLite::VirtualTable::FileContent : implements a virtual column that exposes file contents. This is especially useful in conjunction with a fulltext index; see DBD::SQLite::Fulltext_search.</li> <li>DBD::SQLite::VirtualTable::PerlData : binds to a Perl array within the Perl program. This can be used for simple import/export operations, for debugging purposes, for joining data from different sources, etc.</li>
</ul>
<p>Other Perl virtual tables may also be published separately on CPAN.</p> <h2>FOR DBD::SQLITE EXTENSION AUTHORS</h2>
<p>Since 1.30_01, you can retrieve the bundled SQLite C source and/or header like this:</p>

<pre>  use File::ShareDir 'dist_dir';
  use File::Spec::Functions 'catfile';
  
  # the whole sqlite3.h header
  my $sqlite3_h = catfile(dist_dir('DBD-SQLite'), 'sqlite3.h');
  
  # or only a particular header, amalgamated in sqlite3.c
  my $what_i_want = 'parse.h';
  my $sqlite3_c = catfile(dist_dir('DBD-SQLite'), 'sqlite3.c');
  open my $fh, '&lt;', $sqlite3_c or die $!;
  my $code = do { local $/; &lt;$fh&gt; };
  my ($parse_h) = $code =~ m{(
    /\*+[ ]Begin[ ]file[ ]$what_i_want[ ]\*+
    .+?
    /\*+[ ]End[ ]of[ ]$what_i_want[ ]\*+/
  )}sx;
  open my $out, '&gt;', $what_i_want or die $!;
  print $out $parse_h;
  close $out;
</pre>
<p>You usually want to use this in your extension's &quot;Makefile.PL&quot;, and you may want to add DBD::SQLite to your extension's &quot;CONFIGURE_REQUIRES&quot; to ensure your extension users use the same C source/header they use to build DBD::SQLite itself (instead of the ones installed in their system).</p> <h2>TO DO</h2>
<p>The following items remain to be done.</p> <h3>Leak Detection</h3>
<p>Implement one or more leak detection tests that only run during AUTOMATED_TESTING and RELEASE_TESTING and validate that none of the C code we work with leaks.</p> <h3>Stream API for Blobs</h3>
<p>Reading/writing into blobs using &quot;sqlite2_blob_open&quot; / &quot;sqlite2_blob_close&quot;.</p> <h3>Support for custom callbacks for R-Tree queries</h3>
<p>Custom queries of a R-Tree index using a callback are possible with the SQLite C API (&lt;https://www.sqlite.org/rtree.html&gt;), so one could potentially use a callback that narrowed the result set down based on a specific need, such as querying for overlapping circles.</p> <h2>SUPPORT</h2>
<p>Bugs should be reported to GitHub issues:</p>
<p>&lt;https://github.com/DBD-SQLite/DBD-SQLite/issues&gt;</p>
<p>or via RT if you prefer:</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=DBD-SQLite&gt;</p>
<p>Note that bugs of bundled SQLite library (i.e. bugs in &quot;sqlite3.[ch]&quot;) should be reported to the SQLite developers at sqlite.org via their bug tracker or via their mailing list.</p>
<p>The master repository is on GitHub:</p>
<p>&lt;https://github.com/DBD-SQLite/DBD-SQLite&gt;.</p>
<p>We also have a mailing list:</p>
<p>&lt;http://lists.scsys.co.uk/cgi-bin/mailman/listinfo/dbd-sqlite&gt;</p> <h2>AUTHORS</h2>
<p>Matt Sergeant &lt;matt@sergeant.org&gt;</p>
<p>Francis J. Lacoste &lt;flacoste@logreport.org&gt;</p>
<p>Wolfgang Sourdeau &lt;wolfgang@logreport.org&gt;</p>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Max Maischein &lt;corion@cpan.org&gt;</p>
<p>Laurent Dami &lt;dami@cpan.org&gt;</p>
<p>Kenichi Ishigaki &lt;ishigaki@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>The bundled SQLite code in this distribution is Public Domain.</p>
<p>DBD::SQLite is copyright 2002 - 2007 Matt Sergeant.</p>
<p>Some parts copyright 2008 Francis J. Lacoste.</p>
<p>Some parts copyright 2008 Wolfgang Sourdeau.</p>
<p>Some parts copyright 2008 - 2013 Adam Kennedy.</p>
<p>Some parts copyright 2009 - 2013 Kenichi Ishigaki.</p>
<p>Some parts derived from DBD::SQLite::Amalgamation copyright 2008 Audrey Tang.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
