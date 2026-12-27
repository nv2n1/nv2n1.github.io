---
title: "DBI(3)"
name: "dbi"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbi/"
description: "DBI – Database independent interface for Perl"
---

<p>DBI – Database independent interface for Perl</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBI;
  @driver_names = DBI-&gt;available_drivers;
  %drivers      = DBI-&gt;installed_drivers;
  @data_sources = DBI-&gt;data_sources($driver_name, \%attr);
  $dbh = DBI-&gt;connect($data_source, $username, $auth, \%attr);
  $rv  = $dbh-&gt;do($statement);
  $rv  = $dbh-&gt;do($statement, \%attr);
  $rv  = $dbh-&gt;do($statement, \%attr, @bind_values);
  $ary_ref  = $dbh-&gt;selectall_arrayref($statement);
  $hash_ref = $dbh-&gt;selectall_hashref($statement, $key_field);
  $ary_ref  = $dbh-&gt;selectcol_arrayref($statement);
  $ary_ref  = $dbh-&gt;selectcol_arrayref($statement, \%attr);
  @row_ary  = $dbh-&gt;selectrow_array($statement);
  $ary_ref  = $dbh-&gt;selectrow_arrayref($statement);
  $hash_ref = $dbh-&gt;selectrow_hashref($statement);
  $sth = $dbh-&gt;prepare($statement);
  $sth = $dbh-&gt;prepare_cached($statement);
  $rc = $sth-&gt;bind_param($p_num, $bind_value);
  $rc = $sth-&gt;bind_param($p_num, $bind_value, $bind_type);
  $rc = $sth-&gt;bind_param($p_num, $bind_value, \%attr);
  $rv = $sth-&gt;execute;
  $rv = $sth-&gt;execute(@bind_values);
  $rv = $sth-&gt;execute_array(\%attr, ...);
  $rc = $sth-&gt;bind_col($col_num, \$col_variable);
  $rc = $sth-&gt;bind_columns(@list_of_refs_to_vars_to_bind);
  @row_ary  = $sth-&gt;fetchrow_array;
  $ary_ref  = $sth-&gt;fetchrow_arrayref;
  $hash_ref = $sth-&gt;fetchrow_hashref;
  $ary_ref  = $sth-&gt;fetchall_arrayref;
  $ary_ref  = $sth-&gt;fetchall_arrayref( $slice, $max_rows );
  $hash_ref = $sth-&gt;fetchall_hashref( $key_field );
  $rv  = $sth-&gt;rows;
  $rc  = $dbh-&gt;begin_work;
  $rc  = $dbh-&gt;commit;
  $rc  = $dbh-&gt;rollback;
  $quoted_string = $dbh-&gt;quote($string);
  $rc  = $h-&gt;err;
  $str = $h-&gt;errstr;
  $rv  = $h-&gt;state;
  $rc  = $dbh-&gt;disconnect;</code></pre><p>The synopsis above only lists the major methods and parameters.</p><h3>GETTING HELP</h3><p>General</p><p>Before asking any questions, reread this document, consult the archives and read the DBI FAQ. The archives are listed at the end of this document and on the DBI home page &lt;http://dbi.perl.org/support/&gt;</p><p>You might also like to read the Advanced DBI Tutorial at &lt;http://www.slideshare.net/Tim.Bunce/dbi-advanced-tutorial-2007&gt;</p><p>To help you make the best use of the dbi-users mailing list, and any other lists or forums you may use, I recommend that you read "Getting Answers" by Mike Ash: &lt;http://mikeash.com/getting_answers.html&gt;.</p><p>Mailing Lists</p><p>If you have questions about DBI, or DBD driver modules, you can get help from the dbi-users@perl.org mailing list. This is the best way to get help. You don't have to subscribe to the list in order to post, though I'd recommend it. You can get help on subscribing and using the list by emailing dbi-users-help@perl.org.</p><p>Please note that Tim Bunce does not maintain the mailing lists or the web pages (generous volunteers do that). So please don't send mail directly to him; he just doesn't have the time to answer questions personally. The dbi-users mailing list has lots of experienced people who should be able to help you if you need it. If you do email Tim he is very likely to just forward it to the mailing list.</p><p>IRC</p><pre><code>DBI IRC Channel: #dbi on irc.perl.org (&lt;irc://irc.perl.org/#dbi&gt;)</code></pre><p>Online</p><p>StackOverflow has a DBI tag &lt;https://stackoverflow.com/questions/tagged/dbi&gt; with over 800 questions.</p><p>The DBI home page at &lt;https://dbi.perl.org/&gt; might be worth a visit. It includes links to other resources, but is rather out-dated.</p><p>Reporting a Bug</p><p>If you think you've found a bug then please read "How to Report Bugs Effectively" by Simon Tatham: &lt;https://www.chiark.greenend.org.uk/~sgtatham/bugs.html&gt;.</p><p>If you think you've found a memory leak then read "Memory Leaks".</p><p>Your problem is most likely related to the specific DBD driver module you're using. If that's the case then click on the 'Bugs' link on the &lt;https://metacpan.org&gt; page for your driver. Only submit a bug report against the DBI itself if you're sure that your issue isn't related to the driver you're using.</p><h3>NOTES</h3><p>This is the DBI specification that corresponds to DBI version 1.652 (see DBI::Changes for details).</p><p>The DBI is evolving at a steady pace, so it's good to check that you have the latest copy.</p><p>The significant user-visible changes in each release are documented in the DBI::Changes module so you can read them by executing "perldoc DBI::Changes".</p><p>Some DBI changes require changes in the drivers, but the drivers can take some time to catch up. Newer versions of the DBI have added features that may not yet be supported by the drivers you use. Talk to the authors of your drivers if you need a new feature that is not yet supported.</p><p>Features added after DBI 1.21 (February 2002) are marked in the text with the version number of the DBI release they first appeared in.</p><p>Extensions to the DBI API often use the "DBIx::*" namespace. See "Naming Conventions and Name Space". DBI extension modules can be found at &lt;https://metacpan.org/search?q=DBIx&gt;. And all modules related to the DBI can be found at &lt;https://metacpan.org/search?q=DBI&gt;.</p><h2>DESCRIPTION</h2>
<p>The DBI is a database access module for the Perl programming language. It defines a set of methods, variables, and conventions that provide a consistent database interface, independent of the actual database being used.</p>
<p>It is important to remember that the DBI is just an interface. The DBI is a layer of &quot;glue&quot; between an application and one or more database <i>driver</i> modules. It is the driver modules which do most of the real work. The DBI provides a standard interface and framework for the drivers to operate within.</p>
<p>This document often uses terms like <i>references</i>, <i>objects</i>, <i>methods</i>. If you're not familiar with those terms then it would be a good idea to read at least the following perl manuals first: perlreftut, perldsc, perllol, and perlboot.</p> <h3>Architecture of a DBI Application</h3>
<pre>             |&lt;- Scope of DBI -&gt;|
                  .-.   .--------------.   .-------------.
  .-------.       | |---| XYZ Driver   |---| XYZ Engine  |
  | Perl  |       | |   `--------------'   `-------------'
  | script|  |A|  |D|   .--------------.   .-------------.
  | using |--|P|--|B|---|Oracle Driver |---|Oracle Engine|
  | DBI   |  |I|  |I|   `--------------'   `-------------'
  | API   |       | |...
  |methods|       | |... Other drivers
  `-------'       | |...
                  `-'
</pre>
<p>The API, or Application Programming Interface, defines the call interface and variables for Perl scripts to use. The API is implemented by the Perl DBI extension.</p>
<p>The DBI &quot;dispatches&quot; the method calls to the appropriate driver for actual execution. The DBI is also responsible for the dynamic loading of drivers, error checking and handling, providing default implementations for methods, and many other non-database specific duties.</p>
<p>Each driver contains implementations of the DBI methods using the private interface functions of the corresponding database engine. Only authors of sophisticated/multi-database applications or generic library functions need be concerned with drivers.</p> <h3>Notation and Conventions</h3>
<p>The following conventions are used in this document:</p>

<pre>  $dbh    Database handle object
  $sth    Statement handle object
  $drh    Driver handle object (rarely seen or used in applications)
  $h      Any of the handle types above ($dbh, $sth, or $drh)
  $rc     General Return Code  (boolean: true=ok, false=error)
  $rv     General Return Value (typically an integer)
  @ary    List of values returned from the database, typically a row of data
  $rows   Number of rows processed (if available, else -1)
  $fh     A filehandle
  undef   NULL values are represented by undefined values in Perl
  \%attr  Reference to a hash of attribute values passed to methods
</pre>
<p>Note that Perl will automatically destroy database and statement handle objects if all references to them are deleted.</p> <h3>Outline Usage</h3>
<p>To use DBI, first you need to load the DBI module:</p>

<pre>  use DBI;
  use strict;
</pre>
<p>(The &quot;use strict;&quot; isn't required but is strongly recommended.)</p>
<p>Then you need to &quot;connect&quot; to your data source and get a <i>handle</i> for that connection:</p>

<pre>  $dbh = DBI-&gt;connect($dsn, $user, $password,
                      { RaiseError =&gt; 1, AutoCommit =&gt; 0 });
</pre>
<p>Since connecting can be expensive, you generally just connect at the start of your program and disconnect at the end.</p>
<p>Explicitly defining the required &quot;AutoCommit&quot; behaviour is strongly recommended and may become mandatory in a later version. This determines whether changes are automatically committed to the database when executed, or need to be explicitly committed later.</p>
<p>The DBI allows an application to &quot;prepare&quot; statements for later execution. A prepared statement is identified by a statement handle held in a Perl variable. We'll call the Perl variable $sth in our examples.</p>
<p>The typical method call sequence for a &quot;SELECT&quot; statement is:</p>

<pre>  prepare,
    execute, fetch, fetch, ...
    execute, fetch, fetch, ...
    execute, fetch, fetch, ...
</pre>
<p>for example:</p>

<pre>  $sth = $dbh-&gt;prepare(&quot;SELECT foo, bar FROM table WHERE baz=?&quot;);
  $sth-&gt;execute( $baz );
  while ( @row = $sth-&gt;fetchrow_array ) {
    print &quot;@row\n&quot;;
  }
</pre>
<p>For queries that are not executed many times at once, it is often cleaner to use the higher level select wrappers:</p>

<pre>  $row_hashref = $dbh-&gt;selectrow_hashref(&quot;SELECT foo, bar FROM table WHERE baz=?&quot;, undef, $baz);
  $arrayref_of_row_hashrefs = $dbh-&gt;selectall_arrayref(
    &quot;SELECT foo, bar FROM table WHERE baz BETWEEN ? AND ?&quot;,
    { Slice =&gt; {} }, $baz_min, $baz_max);
</pre>
<p>The typical method call sequence for a <i>non</i>-&quot;SELECT&quot; statement is:</p>

<pre>  prepare,
    execute,
    execute,
    execute.
</pre>
<p>for example:</p>

<pre>  $sth = $dbh-&gt;prepare(&quot;INSERT INTO table(foo,bar,baz) VALUES (?,?,?)&quot;);
  while(&lt;CSV&gt;) {
    chomp;
    my ($foo,$bar,$baz) = split /,/;
        $sth-&gt;execute( $foo, $bar, $baz );
  }
</pre>
<p>The do() method is a wrapper of prepare and execute that can be simpler for non repeated <i>non</i>-&quot;SELECT&quot; statements (or with drivers that don't support placeholders):</p>

<pre>  $rows_affected = $dbh-&gt;do(&quot;UPDATE your_table SET foo = foo + 1&quot;);
  $rows_affected = $dbh-&gt;do(&quot;DELETE FROM table WHERE foo = ?&quot;, undef, $foo);
</pre>
<p>To commit your changes to the database (when &quot;AutoCommit&quot; is off):</p>

<pre>  $dbh-&gt;commit;  # or call $dbh-&gt;rollback; to undo changes
</pre>
<p>Finally, when you have finished working with the data source, you should &quot;disconnect&quot; from it:</p>

<pre>  $dbh-&gt;disconnect;
</pre> <h3>General Interface Rules &amp; Caveats</h3>
<p>The DBI does not have a concept of a &quot;current session&quot;. Every session has a handle object (i.e., a $dbh) returned from the &quot;connect&quot; method. That handle object is used to invoke database related methods.</p>
<p>Most data is returned to the Perl script as strings. (Null values are returned as &quot;undef&quot;.) This allows arbitrary precision numeric data to be handled without loss of accuracy. Beware that Perl may not preserve the same accuracy when the string is used as a number.</p>
<p>Dates and times are returned as character strings in the current default format of the corresponding database engine. Time zone effects are database/driver dependent.</p>
<p>Perl supports binary data in Perl strings, and the DBI will pass binary data to and from the driver without change. It is up to the driver implementors to decide how they wish to handle such binary data.</p>
<p>Perl supports two kinds of strings: Unicode (utf8 internally) and non-Unicode (defaults to iso-8859-1 if forced to assume an encoding). Drivers should accept both kinds of strings and, if required, convert them to the character set of the database being used. Similarly, when fetching from the database character data that isn't iso-8859-1 the driver should convert it into utf8.</p>
<p>Multiple SQL statements may not be combined in a single statement handle ($sth), although some databases and drivers do support this (notably Sybase and SQL Server).</p>
<p>Non-sequential record reads are not supported in this version of the DBI. In other words, records can only be fetched in the order that the database returned them, and once fetched they are forgotten.</p>
<p>Positioned updates and deletes are not directly supported by the DBI. See the description of the &quot;CursorName&quot; attribute for an alternative.</p>
<p>Individual driver implementors are free to provide any private functions and/or handle attributes that they feel are useful. Private driver functions can be invoked using the DBI func() method. Private driver attributes are accessed just like standard attributes.</p>
<p>Many methods have an optional &quot;\%attr&quot; parameter which can be used to pass information to the driver implementing the method. Except where specifically documented, the &quot;\%attr&quot; parameter can only be used to pass driver specific hints. In general, you can ignore &quot;\%attr&quot; parameters or pass it as &quot;undef&quot;.</p> <h3>Naming Conventions and Name Space</h3>
<p>The DBI package and all packages below it (&quot;DBI::*&quot;) are reserved for use by the DBI. Extensions and related modules use the &quot;DBIx::&quot; namespace (see &lt;http://www.perl.com/CPAN/modules/by-module/DBIx/&gt;). Package names beginning with &quot;DBD::&quot; are reserved for use by DBI database drivers. All environment variables used by the DBI or by individual DBDs begin with &quot;&quot;DBI_&quot;&quot; or &quot;&quot;DBD_&quot;&quot;.</p>
<p>The letter case used for attribute names is significant and plays an important part in the portability of DBI scripts. The case of the attribute name is used to signify who defined the meaning of that name and its values.</p>

<pre>  Case of name  Has a meaning defined by
  ------------  ------------------------
  UPPER_CASE    Standards, e.g.,  X/Open, ISO SQL92 etc (portable)
  MixedCase     DBI API (portable), underscores are not used.
  lower_case    Driver or database engine specific (non-portable)
</pre>
<p>It is of the utmost importance that Driver developers only use lowercase attribute names when defining private attributes. Private attribute names must be prefixed with the driver name or suitable abbreviation (e.g., &quot;&quot;ora_&quot;&quot; for Oracle, &quot;&quot;ing_&quot;&quot; for Ingres, etc).</p> <h3>SQL - A Query Language</h3>
<p>Most DBI drivers require applications to use a dialect of SQL (Structured Query Language) to interact with the database engine. The &quot;Standards Reference Information&quot; section provides links to useful information about SQL.</p>
<p>The DBI itself does not mandate or require any particular language to be used; it is language independent. In ODBC terms, the DBI is in &quot;pass-thru&quot; mode, although individual drivers might not be. The only requirement is that queries and other statements must be expressed as a single string of characters passed as the first argument to the &quot;prepare&quot; or &quot;do&quot; methods.</p>
<p>For an interesting diversion on the <i>real</i> history of RDBMS and SQL, from the people who made it happen, see:</p>

<pre>  http://www.mcjones.org/System_R/SQL_Reunion_95/sqlr95.html
</pre>
<p>Follow the &quot;Full Contents&quot; then &quot;Intergalactic dataspeak&quot; links for the SQL history.</p> <h3>Placeholders and Bind Values</h3>
<p>Some drivers support placeholders and bind values. <i>Placeholders</i>, also called parameter markers, are used to indicate values in a database statement that will be supplied later, before the prepared statement is executed. For example, an application might use the following to insert a row of data into the SALES table:</p>

<pre>  INSERT INTO sales (product_code, qty, price) VALUES (?, ?, ?)
</pre>
<p>or the following, to select the description for a product:</p>

<pre>  SELECT description FROM products WHERE product_code = ?
</pre>
<p>The &quot;?&quot; characters are the placeholders. The association of actual values with placeholders is known as <i>binding</i>, and the values are referred to as <i>bind values</i>. Note that the &quot;?&quot; is not enclosed in quotation marks, even when the placeholder represents a string.</p>
<p>Some drivers also allow placeholders like &quot;:&quot;<i>name</i> and &quot;:&quot;<i>N</i> (e.g., &quot;:1&quot;, &quot;:2&quot;, and so on) in addition to &quot;?&quot;, but their use is not portable.</p>
<p>If the &quot;:&quot;<i>N</i> form of placeholder is supported by the driver you're using, then you should be able to use either &quot;bind_param&quot; or &quot;execute&quot; to bind values. Check your driver documentation.</p>
<p>Some drivers allow you to prevent the recognition of a placeholder by placing a single backslash character (&quot;\&quot;) immediately before it. The driver will remove the backslash character and ignore the placeholder, passing it unchanged to the backend. If the driver supports this then &quot;get_info&quot;(9000) will return true.</p>
<p>With most drivers, placeholders can't be used for any element of a statement that would prevent the database server from validating the statement and creating a query execution plan for it. For example:</p>

<pre>  &quot;SELECT name, age FROM ?&quot;         # wrong (will probably fail)
  &quot;SELECT name, ?   FROM people&quot;    # wrong (but may not 'fail')
</pre>
<p>Also, placeholders can only represent single scalar values. For example, the following statement won't work as expected for more than one value:</p>

<pre>  &quot;SELECT name, age FROM people WHERE name IN (?)&quot;    # wrong
  &quot;SELECT name, age FROM people WHERE name IN (?,?)&quot;  # two names
</pre>
<p>When using placeholders with the SQL &quot;LIKE&quot; qualifier, you must remember that the placeholder substitutes for the whole string. So you should use &quot;&quot;... LIKE ? ...&quot;&quot; and include any wildcard characters in the value that you bind to the placeholder.</p>
<p><b>NULL Values</b></p>
<p>Undefined values, or &quot;undef&quot;, are used to indicate NULL values. You can insert and update columns with a NULL value as you would a non-NULL value. These examples insert and update the column &quot;age&quot; with a NULL value:</p>

<pre>  $sth = $dbh-&gt;prepare(qq{
    INSERT INTO people (fullname, age) VALUES (?, ?)
  });
  $sth-&gt;execute(&quot;Joe Bloggs&quot;, undef);
  $sth = $dbh-&gt;prepare(qq{
    UPDATE people SET age = ? WHERE fullname = ?
  });
  $sth-&gt;execute(undef, &quot;Joe Bloggs&quot;);
</pre>
<p>However, care must be taken when trying to use NULL values in a &quot;WHERE&quot; clause. Consider:</p>

<pre>  SELECT fullname FROM people WHERE age = ?
</pre>
<p>Binding an &quot;undef&quot; (NULL) to the placeholder will <i>not</i> select rows which have a NULL &quot;age&quot;! At least for database engines that conform to the SQL standard. Refer to the SQL manual for your database engine or any SQL book for the reasons for this. To explicitly select NULLs you have to say &quot;&quot;WHERE age IS NULL&quot;&quot;.</p>
<p>A common issue is to have a code fragment handle a value that could be either &quot;defined&quot; or &quot;undef&quot; (non-NULL or NULL) at runtime. A simple technique is to prepare the appropriate statement as needed, and substitute the placeholder for non-NULL cases:</p>

<pre>  $sql_clause = defined $age? &quot;age = ?&quot; : &quot;age IS NULL&quot;;
  $sth = $dbh-&gt;prepare(qq{
    SELECT fullname FROM people WHERE $sql_clause
  });
  $sth-&gt;execute(defined $age ? $age : ());
</pre>
<p>The following technique illustrates qualifying a &quot;WHERE&quot; clause with several columns, whose associated values (&quot;defined&quot; or &quot;undef&quot;) are in a hash %h:</p>

<pre>  for my $col (&quot;age&quot;, &quot;phone&quot;, &quot;email&quot;) {
    if (defined $h{$col}) {
      push @sql_qual, &quot;$col = ?&quot;;
      push @sql_bind, $h{$col};
    }
    else {
      push @sql_qual, &quot;$col IS NULL&quot;;
    }
  }
  $sql_clause = join(&quot; AND &quot;, @sql_qual);
  $sth = $dbh-&gt;prepare(qq{
      SELECT fullname FROM people WHERE $sql_clause
  });
  $sth-&gt;execute(@sql_bind);
</pre>
<p>The techniques above call prepare for the SQL statement with each call to execute. Because calls to <b>prepare()</b> can be expensive, performance can suffer when an application iterates many times over statements like the above.</p>
<p>A better solution is a single &quot;WHERE&quot; clause that supports both NULL and non-NULL comparisons. Its SQL statement would need to be prepared only once for all cases, thus improving performance. Several examples of &quot;WHERE&quot; clauses that support this are presented below. But each example lacks portability, robustness, or simplicity. Whether an example is supported on your database engine depends on what SQL extensions it provides, and where it supports the &quot;?&quot; placeholder in a statement.</p>

<pre>  0)  age = ?
  1)  NVL(age, xx) = NVL(?, xx)
  2)  ISNULL(age, xx) = ISNULL(?, xx)
  3)  DECODE(age, ?, 1, 0) = 1
  4)  age = ? OR (age IS NULL AND ? IS NULL)
  5)  age = ? OR (age IS NULL AND SP_ISNULL(?) = 1)
  6)  age = ? OR (age IS NULL AND ? = 1)
</pre>
<p>Statements formed with the above &quot;WHERE&quot; clauses require execute statements as follows. The arguments are required, whether their values are &quot;defined&quot; or &quot;undef&quot;.</p>

<pre>  0,1,2,3)  $sth-&gt;execute($age);
  4,5)      $sth-&gt;execute($age, $age);
  6)        $sth-&gt;execute($age, defined($age) ? 0 : 1);
</pre>
<p>Example 0 should not work (as mentioned earlier), but may work on a few database engines anyway (e.g. Sybase). Example 0 is part of examples 4, 5, and 6, so if example 0 works, these other examples may work, even if the engine does not properly support the right hand side of the &quot;OR&quot; expression.</p>
<p>Examples 1 and 2 are not robust: they require that you provide a valid column value xx (e.g. '~') which is not present in any row. That means you must have some notion of what data won't be stored in the column, and expect clients to adhere to that.</p>
<p>Example 5 requires that you provide a stored procedure (SP_ISNULL in this example) that acts as a function: it checks whether a value is null, and returns 1 if it is, or 0 if not.</p>
<p>Example 6, the least simple, is probably the most portable, i.e., it should work with most, if not all, database engines.</p>
<p>Here is a table that indicates which examples above are known to work on various database engines:</p>

<pre>                   -----Examples------
                   0  1  2  3  4  5  6
                   -  -  -  -  -  -  -
  Oracle 9         N  Y  N  Y  Y  ?  Y
  Informix IDS 9   N  N  N  Y  N  Y  Y
  MS SQL           N  N  Y  N  Y  ?  Y
  Sybase           Y  N  N  N  N  N  Y
  AnyData,DBM,CSV  Y  N  N  N  Y  Y* Y
  SQLite 3.3       N  N  N  N  Y  N  N
  MSAccess         N  N  N  N  Y  N  Y
</pre>
<p>* Works only because Example 0 works.</p>
<p>DBI provides a sample perl script that will test the examples above on your database engine and tell you which ones work. It is located in the <i>ex/</i> subdirectory of the DBI source distribution, or here: &lt;https://github.com/perl5-dbi/dbi/blob/master/ex/perl_dbi_nulls_test.pl&gt; Please use the script to help us fill-in and maintain this table.</p>
<p><b>Performance</b></p>
<p>Without using placeholders, the insert statement shown previously would have to contain the literal values to be inserted and would have to be re-prepared and re-executed for each row. With placeholders, the insert statement only needs to be prepared once. The bind values for each row can be given to the &quot;execute&quot; method each time it's called. By avoiding the need to re-prepare the statement for each row, the application typically runs many times faster. Here's an example:</p>

<pre>  my $sth = $dbh-&gt;prepare(q{
    INSERT INTO sales (product_code, qty, price) VALUES (?, ?, ?)
  }) or die $dbh-&gt;errstr;
  while (&lt;&gt;) {
      chomp;
      my ($product_code, $qty, $price) = split /,/;
      $sth-&gt;execute($product_code, $qty, $price) or die $dbh-&gt;errstr;
  }
  $dbh-&gt;commit or die $dbh-&gt;errstr;
</pre>
<p>See &quot;execute&quot; and &quot;bind_param&quot; for more details.</p>
<p>The &quot;q{...}&quot; style quoting used in this example avoids clashing with quotes that may be used in the SQL statement. Use the double-quote like &quot;qq{...}&quot; operator if you want to interpolate variables into the string. See &quot;Quote and Quote-like Operators&quot; in perlop for more details.</p>
<p>See also the &quot;bind_columns&quot; method, which is used to associate Perl variables with the output columns of a &quot;SELECT&quot; statement.</p> <h2>THE DBI PACKAGE AND CLASS</h2>
<p>In this section, we cover the DBI class methods, utility functions, and the dynamic attributes associated with generic DBI handles.</p> <h3>DBI Constants</h3>
<p>Constants representing the values of the SQL standard types can be imported individually by name, or all together by importing the special &quot;:sql_types&quot; tag.</p>
<p>The names and values of all the defined SQL standard types can be produced like this:</p>

<pre>  foreach (@{ $DBI::EXPORT_TAGS{sql_types} }) {
    printf &quot;%s=%d\n&quot;, $_, &amp;{&quot;DBI::$_&quot;};
  }
</pre>
<p>These constants are defined by SQL/CLI, ODBC or both. &quot;SQL_BIGINT&quot; has conflicting codes in SQL/CLI and ODBC, DBI uses the ODBC one.</p>
<p>See the &quot;type_info&quot;, &quot;type_info_all&quot;, and &quot;bind_param&quot; methods for possible uses.</p>
<p>Note that just because the DBI defines a named constant for a given data type doesn't mean that drivers will support that data type.</p> <h3>DBI Class Methods</h3>
<p>The following methods are provided by the DBI class:</p>
<p><i>&quot;parse_dsn&quot;</i><i></i></p>

<pre>  ($scheme, $driver, $attr_string, $attr_hash, $driver_dsn) = DBI-&gt;parse_dsn($dsn)
      or die &quot;Can't parse DBI DSN '$dsn'&quot;;
</pre>
<p>Breaks apart a DBI Data Source Name (DSN) and returns the individual parts. If $dsn doesn't contain a valid DSN then <b>parse_dsn()</b> returns an empty list.</p>
<p>$scheme is the first part of the DSN and is currently always 'dbi'. $driver is the driver name, possibly defaulted to $ENV{DBI_DRIVER}, and may be undefined. $attr_string is the contents of the optional attribute string, which may be undefined. If $attr_string is not empty then $attr_hash is a reference to a hash containing the parsed attribute names and values. $driver_dsn is the last part of the DBI DSN string. For example:</p>

<pre>  ($scheme, $driver, $attr_string, $attr_hash, $driver_dsn)
      = DBI-&gt;parse_dsn(&quot;dbi:MyDriver(RaiseError=&gt;1):db=test;port=42&quot;);
  $scheme      = 'dbi';
  $driver      = 'MyDriver';
  $attr_string = 'RaiseError=&gt;1';
  $attr_hash   = { 'RaiseError' =&gt; '1' };
  $driver_dsn  = 'db=test;port=42';
</pre>
<p>The <b>parse_dsn()</b> method was added in DBI 1.43.</p>
<p><i>&quot;connect&quot;</i><i></i></p>

<pre>  $dbh = DBI-&gt;connect($data_source, $username, $password)
            or die $DBI::errstr;
  $dbh = DBI-&gt;connect($data_source, $username, $password, \%attr)
            or die $DBI::errstr;
</pre>
<p>Establishes a database connection, or session, to the requested $data_source. Returns a database handle object if the connection succeeds. Use &quot;$dbh-&gt;disconnect&quot; to terminate the connection.</p>
<p>If the connect fails (see below), it returns &quot;undef&quot; and sets both $DBI::err and $DBI::errstr. (It does <i>not</i> explicitly set $!.) You should generally test the return status of &quot;connect&quot; and &quot;print $DBI::errstr&quot; if it has failed.</p>
<p>Multiple simultaneous connections to multiple databases through multiple drivers can be made via the DBI. Simply make one &quot;connect&quot; call for each database and keep a copy of each returned database handle.</p>
<p>The $data_source value must begin with &quot;&quot;dbi:&quot;<i>driver_name</i>&quot;:&quot;&quot;. The <i>driver_name</i> specifies the driver that will be used to make the connection. (Letter case is significant.)</p>
<p>As a convenience, if the $data_source parameter is undefined or empty, the DBI will substitute the value of the environment variable &quot;DBI_DSN&quot;. If just the <i>driver_name</i> part is empty (i.e., the $data_source prefix is &quot;&quot;dbi::&quot;&quot;), the environment variable &quot;DBI_DRIVER&quot; is used. If neither variable is set, then &quot;connect&quot; dies.</p>
<p>Examples of $data_source values are:</p>

<pre>  dbi:DriverName:database_name
  dbi:DriverName:database_name@hostname:port
  dbi:DriverName:database=database_name;host=hostname;port=port
</pre>
<p>There is <i>no standard</i> for the text following the driver name. Each driver is free to use whatever syntax it wants. The only requirement the DBI makes is that all the information is supplied in a single string. You must consult the documentation for the drivers you are using for a description of the syntax they require.</p>
<p>It is recommended that drivers support the ODBC style, shown in the last example above. It is also recommended that they support the three common names '&quot;host&quot;', '&quot;port&quot;', and '&quot;database&quot;' (plus '&quot;db&quot;' as an alias for &quot;database&quot;). This simplifies automatic construction of basic DSNs: &quot;dbi:$driver:database=$db;host=$host;port=$port&quot;. Drivers should aim to 'do something reasonable' when given a DSN in this form, but if any part is meaningless for that driver (such as 'port' for Informix) it should generate an error if that part is not empty.</p>
<p>If the environment variable &quot;DBI_AUTOPROXY&quot; is defined (and the driver in $data_source is not &quot;&quot;Proxy&quot;&quot;) then the connect request will automatically be changed to:</p>

<pre>  $ENV{DBI_AUTOPROXY};dsn=$data_source
</pre>
<p>&quot;DBI_AUTOPROXY&quot; is typically set as &quot;&quot;dbi:Proxy:hostname=...;port=...&quot;&quot;. If $ENV{DBI_AUTOPROXY} doesn't begin with '&quot;dbi:&quot;' then &quot;dbi:Proxy:&quot; will be prepended to it first. See the DBD::Proxy documentation for more details.</p>
<p>If $username or $password are undefined (rather than just empty), then the DBI will substitute the values of the &quot;DBI_USER&quot; and &quot;DBI_PASS&quot; environment variables, respectively. The DBI will warn if the environment variables are not defined. However, the everyday use of these environment variables is not recommended for security reasons. The mechanism is primarily intended to simplify testing. See below for alternative way to specify the username and password.</p>
<p>&quot;DBI-&gt;connect&quot; automatically installs the driver if it has not been installed yet. Driver installation either returns a valid driver handle, or it <i>dies</i> with an error message that includes the string &quot;&quot;install_driver&quot;&quot; and the underlying problem. So &quot;DBI-&gt;connect&quot; will die on a driver installation failure and will only return &quot;undef&quot; on a connect failure, in which case $DBI::errstr will hold the error message. Use &quot;eval&quot; if you need to catch the &quot;&quot;install_driver&quot;&quot; error.</p>
<p>The $data_source argument (with the &quot;&quot;dbi:...:&quot;&quot; prefix removed) and the $username and $password arguments are then passed to the driver for processing. The DBI does not define any interpretation for the contents of these fields. The driver is free to interpret the $data_source, $username, and $password fields in any way, and supply whatever defaults are appropriate for the engine being accessed. (Oracle, for example, uses the ORACLE_SID and TWO_TASK environment variables if no $data_source is specified.)</p>
<p>The &quot;AutoCommit&quot; and &quot;PrintError&quot; attributes for each connection default to &quot;on&quot;. (See &quot;AutoCommit&quot; and &quot;PrintError&quot; for more information.) However, it is strongly recommended that you explicitly define &quot;AutoCommit&quot; rather than rely on the default. The &quot;PrintWarn&quot; attribute defaults to true. The &quot;RaiseWarn&quot; attribute defaults to false.</p>
<p>The &quot;\%attr&quot; parameter can be used to alter the default settings of &quot;PrintError&quot;, &quot;RaiseError&quot;, &quot;AutoCommit&quot;, and other attributes. For example:</p>

<pre>  $dbh = DBI-&gt;connect($data_source, $user, $pass, {
        PrintError =&gt; 0,
        AutoCommit =&gt; 0
  });
</pre>
<p>The username and password can also be specified using the attributes &quot;Username&quot; and &quot;Password&quot;, in which case they take precedence over the $username and $password parameters.</p>
<p>You can also define connection attribute values within the $data_source parameter. For example:</p>

<pre>  dbi:DriverName(PrintWarn=&gt;0,PrintError=&gt;0,Taint=&gt;1):...
</pre>
<p>Individual attributes values specified in this way take precedence over any conflicting values specified via the &quot;\%attr&quot; parameter to &quot;connect&quot;.</p>
<p>The &quot;dbi_connect_method&quot; attribute can be used to specify which driver method should be called to establish the connection. The only useful values are 'connect', 'connect_cached', or some specialized case like 'Apache::DBI::connect' (which is automatically the default when running within Apache).</p>
<p>Where possible, each session ($dbh) is independent from the transactions in other sessions. This is useful when you need to hold cursors open across transactions--for example, if you use one session for your long lifespan cursors (typically read-only) and another for your short update transactions.</p>
<p>For compatibility with old DBI scripts, the driver can be specified by passing its name as the fourth argument to &quot;connect&quot; (instead of &quot;\%attr&quot;):</p>

<pre>  $dbh = DBI-&gt;connect($data_source, $user, $pass, $driver);
</pre>
<p>In this &quot;old-style&quot; form of &quot;connect&quot;, the $data_source should not start with &quot;&quot;dbi:driver_name:&quot;&quot;. (If it does, the embedded driver_name will be ignored). Also note that in this older form of &quot;connect&quot;, the &quot;$dbh-&gt;{AutoCommit}&quot; attribute is <i>undefined</i>, the &quot;$dbh-&gt;{PrintError}&quot; attribute is off, and the old &quot;DBI_DBNAME&quot; environment variable is checked if &quot;DBI_DSN&quot; is not defined. Beware that this &quot;old-style&quot; &quot;connect&quot; will soon be withdrawn in a future version of DBI.</p>
<p><i>&quot;connect_cached&quot;</i><i></i></p>

<pre>  $dbh = DBI-&gt;connect_cached($data_source, $username, $password)
            or die $DBI::errstr;
  $dbh = DBI-&gt;connect_cached($data_source, $username, $password, \%attr)
            or die $DBI::errstr;
</pre>
<p>&quot;connect_cached&quot; is like &quot;connect&quot;, except that the database handle returned is also stored in a hash associated with the given parameters. If another call is made to &quot;connect_cached&quot; with the same parameter values, then the corresponding cached $dbh will be returned if it is still valid. The cached database handle is replaced with a new connection if it has been disconnected or if the &quot;ping&quot; method fails.</p>
<p>Note that the behaviour of this method differs in several respects from the behaviour of persistent connections implemented by Apache::DBI. However, if Apache::DBI is loaded then &quot;connect_cached&quot; will use it.</p>
<p>Caching connections can be useful in some applications, but it can also cause problems, such as too many connections, and so should be used with care. In particular, avoid changing the attributes of a database handle created via <b>connect_cached()</b> because it will affect other code that may be using the same handle. When <b>connect_cached()</b> returns a handle the attributes will be reset to their initial values. This can cause problems, especially with the &quot;AutoCommit&quot; attribute.</p>
<p>Also, to ensure that the attributes passed are always the same, avoid passing references inline. For example, the &quot;Callbacks&quot; attribute is specified as a hash reference. Be sure to declare it external to the call to <b>connect_cached()</b>, such that the hash reference is not re-created on every call. A package-level lexical works well:</p>

<pre>  package MyDBH;
  my $cb = {
      'connect_cached.reused' =&gt; sub { delete $_[4]-&gt;{AutoCommit} },
  };
  sub dbh {
      DBI-&gt;connect_cached( $dsn, $username, $auth, { Callbacks =&gt; $cb });
  }
</pre>
<p>Where multiple separate parts of a program are using <b>connect_cached()</b> to connect to the same database with the same (initial) attributes it is a good idea to add a private attribute to the <b>connect_cached()</b> call to effectively limit the scope of the caching. For example:</p>

<pre>  DBI-&gt;connect_cached(..., { private_foo_cachekey =&gt; &quot;Bar&quot;, ... });
</pre>
<p>Handles returned from that <b>connect_cached()</b> call will only be returned by other <b>connect_cached()</b> call elsewhere in the code if those other calls also pass in the same attribute values, including the private one. (I've used &quot;private_foo_cachekey&quot; here as an example, you can use any attribute name with a &quot;private_&quot; prefix.)</p>
<p>Taking that one step further, you can limit a particular <b>connect_cached()</b> call to return handles unique to that one place in the code by setting the private attribute to a unique value for that place:</p>

<pre>  DBI-&gt;connect_cached(..., { private_foo_cachekey =&gt; __FILE__.__LINE__, ... });
</pre>
<p>By using a private attribute you still get connection caching for the individual calls to <b>connect_cached()</b> but, by making separate database connections for separate parts of the code, the database handles are isolated from any attribute changes made to other handles.</p>
<p>The cache can be accessed (and cleared) via the &quot;CachedKids&quot; attribute:</p>

<pre>  my $CachedKids_hashref = $dbh-&gt;{Driver}-&gt;{CachedKids};
  %$CachedKids_hashref = () if $CachedKids_hashref;
</pre>
<p><i>&quot;available_drivers&quot;</i><i></i></p>

<pre>  @ary = DBI-&gt;available_drivers;
  @ary = DBI-&gt;available_drivers($quiet);
</pre>
<p>Returns a list of all available drivers by searching for &quot;DBD::*&quot; modules through the directories in @INC. By default, a warning is given if some drivers are hidden by others of the same name in earlier directories. Passing a true value for $quiet will inhibit the warning.</p>
<p><i>&quot;installed_drivers&quot;</i><i></i></p>

<pre>  %drivers = DBI-&gt;installed_drivers();
</pre>
<p>Returns a list of driver name and driver handle pairs for all drivers 'installed' (loaded) into the current process. The driver name does not include the 'DBD::' prefix.</p>
<p>To get a list of all drivers available in your perl installation you can use &quot;available_drivers&quot;.</p>
<p>Added in DBI 1.49.</p>
<p><i>&quot;installed_versions&quot;</i><i></i></p>

<pre>  DBI-&gt;installed_versions;
  @ary  = DBI-&gt;installed_versions;
  $hash = DBI-&gt;installed_versions;
</pre>
<p>Calls <b>available_drivers()</b> and attempts to load each of them in turn using <b>install_driver()</b>. For each load that succeeds the driver name and version number are added to a hash. When running under DBI::PurePerl drivers which appear not be pure-perl are ignored.</p>
<p>When called in array context the list of successfully loaded drivers is returned (without the 'DBD::' prefix).</p>
<p>When called in scalar context an extra entry for the &quot;DBI&quot; is added (and &quot;DBI::PurePerl&quot; if appropriate) and a reference to the hash is returned.</p>
<p>When called in a void context the <b>installed_versions()</b> method will print out a formatted list of the hash contents, one per line, along with some other information about the DBI version and OS.</p>
<p>Due to the potentially high memory cost and unknown risks of loading in an unknown number of drivers that just happen to be installed on the system, this method is not recommended for general use. Use <b>available_drivers()</b> instead.</p>
<p>The <b>installed_versions()</b> method is primarily intended as a quick way to see from the command line what's installed. For example:</p>

<pre>  perl -MDBI -e 'DBI-&gt;installed_versions'
</pre>
<p>The <b>installed_versions()</b> method was added in DBI 1.38.</p>
<p><i>&quot;data_sources&quot;</i><i></i></p>

<pre>  @ary = DBI-&gt;data_sources($driver);
  @ary = DBI-&gt;data_sources($driver, \%attr);
</pre>
<p>Returns a list of data sources (databases) available via the named driver. If $driver is empty or &quot;undef&quot;, then the value of the &quot;DBI_DRIVER&quot; environment variable is used.</p>
<p>The driver will be loaded if it hasn't been already. Note that if the driver loading fails then <b>data_sources()</b> <i>dies</i> with an error message that includes the string &quot;&quot;install_driver&quot;&quot; and the underlying problem.</p>
<p>Data sources are returned in a form suitable for passing to the &quot;connect&quot; method (that is, they will include the &quot;&quot;dbi:$driver:&quot;&quot; prefix).</p>
<p>Note that many drivers have no way of knowing what data sources might be available for it. These drivers return an empty or incomplete list or may require driver-specific attributes.</p>
<p>There is also a <b>data_sources()</b> method defined for database handles.</p>
<p><i>&quot;trace&quot;</i><i></i></p>

<pre>  DBI-&gt;trace($trace_setting)
  DBI-&gt;trace($trace_setting, $trace_filename)
  DBI-&gt;trace($trace_setting, $trace_filehandle)
  $trace_setting = DBI-&gt;trace;
</pre>
<p>The &quot;DBI-&gt;trace&quot; method sets the <i>global default</i> trace settings and returns the <i>previous</i> trace settings. It can also be used to change where the trace output is sent.</p>
<p>There's a similar method, &quot;$h-&gt;trace&quot;, which sets the trace settings for the specific handle it's called on.</p>
<p>See the &quot;TRACING&quot; section for full details about the DBI's powerful tracing facilities.</p>
<p><i>&quot;visit_handles&quot;</i><i></i></p>

<pre>  DBI-&gt;visit_handles( $coderef );
  DBI-&gt;visit_handles( $coderef, $info );
</pre>
<p>Where $coderef is a reference to a subroutine and $info is an arbitrary value which, if undefined, defaults to a reference to an empty hash. Returns $info.</p>
<p>For each installed driver handle, if any, $coderef is invoked as:</p>

<pre>  $coderef-&gt;($driver_handle, $info);
</pre>
<p>If the execution of $coderef returns a true value then &quot;visit_child_handles&quot; is called on that child handle and passed the returned value as $info.</p>
<p>For example:</p>

<pre>  my $info = $dbh-&gt;{Driver}-&gt;visit_child_handles(sub {
      my ($h, $info) = @_;
      ++$info-&gt;{ $h-&gt;{Type} }; # count types of handles (dr/db/st)
      return $info; # visit kids
  });
</pre>
<p>See also &quot;visit_child_handles&quot;.</p> <h3>DBI Utility Functions</h3>
<p>In addition to the DBI methods listed in the previous section, the DBI package also provides several utility functions.</p>
<p>These can be imported into your code by listing them in the &quot;use&quot; statement. For example:</p>

<pre>  use DBI qw(neat data_diff);
</pre>
<p>Alternatively, all these utility functions (except hash) can be imported using the &quot;:utils&quot; import tag. For example:</p>

<pre>  use DBI qw(:utils);
</pre>
<p><i>&quot;data_string_desc&quot;</i><i></i></p>

<pre>  $description = data_string_desc($string);
</pre>
<p>Returns an informal description of the string. For example:</p>

<pre>  UTF8 off, ASCII, 42 characters 42 bytes
  UTF8 off, non-ASCII, 42 characters 42 bytes
  UTF8 on, non-ASCII, 4 characters 6 bytes
  UTF8 on but INVALID encoding, non-ASCII, 4 characters 6 bytes
  UTF8 off, undef
</pre>
<p>The initial &quot;UTF8&quot; on/off refers to Perl's internal SvUTF8 flag. If $string has the SvUTF8 flag set but the sequence of bytes it contains are not a valid UTF-8 encoding then <b>data_string_desc()</b> will report &quot;UTF8 on but INVALID encoding&quot;.</p>
<p>The &quot;ASCII&quot; vs &quot;non-ASCII&quot; portion shows &quot;ASCII&quot; if <i>all</i> the characters in the string are ASCII (have code points &lt;= 127).</p>
<p>The <b>data_string_desc()</b> function was added in DBI 1.46.</p>
<p><i>&quot;data_string_diff&quot;</i><i></i></p>

<pre>  $diff = data_string_diff($a, $b);
</pre>
<p>Returns an informal description of the first character difference between the strings. If both $a and $b contain the same sequence of characters then <b>data_string_diff()</b> returns an empty string. For example:</p>

<pre> Params a &amp; b     Result
 ------------     ------
 'aaa', 'aaa'     ''
 'aaa', 'abc'     'Strings differ at index 2: a[2]=a, b[2]=b'
 'aaa', undef     'String b is undef, string a has 3 characters'
 'aaa', 'aa'      'String b truncated after 2 characters'
</pre>
<p>Unicode characters are reported in &quot;\x{XXXX}&quot; format. Unicode code points in the range U+0800 to U+08FF are unassigned and most likely to occur due to double-encoding. Characters in this range are reported as &quot;\x{08XX}='C'&quot; where &quot;C&quot; is the corresponding latin-1 character.</p>
<p>The <b>data_string_diff()</b> function only considers logical <i>characters</i> and not the underlying encoding. See &quot;data_diff&quot; for an alternative.</p>
<p>The <b>data_string_diff()</b> function was added in DBI 1.46.</p>
<p><i>&quot;data_diff&quot;</i><i></i></p>

<pre>  $diff = data_diff($a, $b);
  $diff = data_diff($a, $b, $logical);
</pre>
<p>Returns an informal description of the difference between two strings. It calls &quot;data_string_desc&quot; and &quot;data_string_diff&quot; and returns the combined results as a multi-line string.</p>
<p>For example, &quot;data_diff(&quot;abc&quot;, &quot;ab\x{263a}&quot;)&quot; will return:</p>

<pre>  a: UTF8 off, ASCII, 3 characters 3 bytes
  b: UTF8 on, non-ASCII, 3 characters 5 bytes
  Strings differ at index 2: a[2]=c, b[2]=\x{263A}
</pre>
<p>If $a and $b are identical in both the characters they contain <i>and</i> their physical encoding then <b>data_diff()</b> returns an empty string. If $logical is true then physical encoding differences are ignored (but are still reported if there is a difference in the characters).</p>
<p>The <b>data_diff()</b> function was added in DBI 1.46.</p>
<p><i>&quot;neat&quot;</i><i></i></p>

<pre>  $str = neat($value);
  $str = neat($value, $maxlen);
</pre>
<p>Return a string containing a neat (and tidy) representation of the supplied value.</p>
<p>Strings will be quoted, although internal quotes will <i>not</i> be escaped. Values known to be numeric will be unquoted. Undefined (NULL) values will be shown as &quot;undef&quot; (without quotes).</p>
<p>If the string is flagged internally as utf8 then double quotes will be used, otherwise single quotes are used and unprintable characters will be replaced by dot (.).</p>
<p>For result strings longer than $maxlen the result string will be truncated to &quot;$maxlen-4&quot; and &quot;&quot;...'&quot;&quot; will be appended. If $maxlen is 0 or &quot;undef&quot;, it defaults to $DBI::neat_maxlen which, in turn, defaults to 400.</p>
<p>This function is designed to format values for human consumption. It is used internally by the DBI for &quot;trace&quot; output. It should typically <i>not</i> be used for formatting values for database use. (See also &quot;quote&quot;.)</p>
<p><i>&quot;neat_list&quot;</i><i></i></p>

<pre>  $str = neat_list(\@listref, $maxlen, $field_sep);
</pre>
<p>Calls &quot;neat&quot; on each element of the list and returns a string containing the results joined with $field_sep. $field_sep defaults to &quot;, &quot;.</p>
<p><i>&quot;looks_like_number&quot;</i><i></i></p>

<pre>  @bool = looks_like_number(@array);
</pre>
<p>Returns true for each element that looks like a number. Returns false for each element that does not look like a number. Returns &quot;undef&quot; for each element that is undefined or empty.</p>
<p><i>&quot;hash&quot;</i><i></i></p>

<pre>  $hash_value = DBI::hash($buffer, $type);
</pre>
<p>Return a 32-bit integer 'hash' value corresponding to the contents of $buffer. The $type parameter selects which kind of hash algorithm should be used.</p>
<p>For the technically curious, type 0 (which is the default if $type isn't specified) is based on the Perl 5.1 hash except that the value is forced to be negative (for obscure historical reasons). Type 1 is the better &quot;Fowler / Noll / Vo&quot; (FNV) hash. See &lt;http://www.isthe.com/chongo/tech/comp/fnv/&gt; for more information. Both types are implemented in C and are very fast.</p>
<p>This function doesn't have much to do with databases, except that it can sometimes be handy to store such values in a database. It also doesn't have much to do with perl hashes, like %foo.</p>
<p><i>&quot;sql_type_cast&quot;</i><i></i></p>

<pre>  $sts = DBI::sql_type_cast($sv, $sql_type, $flags);
</pre>
<p>sql_type_cast attempts to cast $sv to the SQL type (see DBI Constants) specified in $sql_type. At present only the SQL types &quot;SQL_INTEGER&quot;, &quot;SQL_DOUBLE&quot; and &quot;SQL_NUMERIC&quot; are supported.</p>
<p>For &quot;SQL_INTEGER&quot; the effect is similar to using the value in an expression that requires an integer. It gives the perl scalar an 'integer aspect'. (Technically the value gains an IV, or possibly a UV or NV if the value is too large for an IV.)</p>
<p>For &quot;SQL_DOUBLE&quot; the effect is similar to using the value in an expression that requires a general numeric value. It gives the perl scalar a 'numeric aspect'. (Technically the value gains an NV.)</p>
<p>&quot;SQL_NUMERIC&quot; is similar to &quot;SQL_INTEGER&quot; or &quot;SQL_DOUBLE&quot; but more general and more cautious. It will look at the string first and if it looks like an integer (that will fit in an IV or UV) it will act like &quot;SQL_INTEGER&quot;, if it looks like a floating point value it will act like &quot;SQL_DOUBLE&quot;, if it looks like neither then it will do nothing - and thereby avoid the warnings that would be generated by &quot;SQL_INTEGER&quot; and &quot;SQL_DOUBLE&quot; when given non-numeric data.</p>
<p>$flags may be:</p>
<dl> 
<dt>&quot;DBIstcf_DISCARD_STRING&quot;</dt> 
<dd>If this flag is specified then when the driver successfully casts the bound perl scalar to a non-string type then the string portion of the scalar will be discarded.</dd> 
<dt>&quot;DBIstcf_STRICT&quot;</dt> 
<dd>If $sv cannot be cast to the requested $sql_type then by default it is left untouched and no error is generated. If you specify &quot;DBIstcf_STRICT&quot; and the cast fails, this will generate an error.</dd>
</dl>
<p>The returned $sts value is:</p>

<pre>  -2 sql_type is not handled
  -1 sv is undef so unchanged
   0 sv could not be cast cleanly and DBIstcf_STRICT was used
   1 sv could not be cast and DBIstcf_STRICT was not used
   2 sv was cast successfully
</pre>
<p>This method is exported by the :utils tag and was introduced in DBI 1.611.</p> <h3>DBI Dynamic Attributes</h3>
<p>Dynamic attributes are always associated with the <i>last handle used</i> (that handle is represented by $h in the descriptions below).</p>
<p>Where an attribute is equivalent to a method call, then refer to the method call for all related documentation.</p>
<p>Warning: these attributes are provided as a convenience but they do have limitations. Specifically, they have a short lifespan: because they are associated with the last handle used, they should only be used <i>immediately</i> after calling the method that &quot;sets&quot; them. If in any doubt, use the corresponding method call.</p>
<p><i>$DBI::err</i><i></i></p>
<p>Equivalent to &quot;$h-&gt;err&quot;.</p>
<p><i>$DBI::errstr</i><i></i></p>
<p>Equivalent to &quot;$h-&gt;errstr&quot;.</p>
<p><i>$DBI::state</i><i></i></p>
<p>Equivalent to &quot;$h-&gt;state&quot;.</p>
<p><i>$DBI::rows</i><i></i></p>
<p>Equivalent to &quot;$h-&gt;rows&quot;. Please refer to the documentation for the &quot;rows&quot; method.</p>
<p><i>$DBI::lasth</i><i></i></p>
<p>Returns the DBI object handle used for the most recent DBI method call. If the last DBI method call was a DESTROY then $DBI::lasth will return the handle of the parent of the destroyed handle, if there is one.</p> <h2>METHODS COMMON TO ALL HANDLES</h2>
<p>The following methods can be used by all types of DBI handles.</p>
<p><i>&quot;err&quot;</i><i></i></p>

<pre>  $rv = $h-&gt;err;
</pre>
<p>Returns the <i>native</i> database engine error code from the last driver method called. The code is typically an integer but you should not assume that.</p>
<p>The DBI resets $h-&gt;err to undef before almost all DBI method calls, so the value only has a short lifespan. Also, for most drivers, the statement handles share the same error variable as the parent database handle, so calling a method on one handle may reset the error on the related handles.</p>
<p>(Methods which don't reset err before being called include <b>err()</b> and <b>errstr()</b>, obviously, <b>state()</b>, <b>rows()</b>, <b>func()</b>, <b>trace()</b>, <b>trace_msg()</b>, <b>ping()</b>, and the tied hash attribute <b>FETCH()</b> and <b>STORE()</b> methods.)</p>
<p>If you need to test for specific error conditions <i>and</i> have your program be portable to different database engines, then you'll need to determine what the corresponding error codes are for all those engines and test for all of them.</p>
<p>The DBI uses the value of $DBI::stderr as the &quot;err&quot; value for internal errors. Drivers should also do likewise. The default value for $DBI::stderr is 2000000000.</p>
<p>A driver may return 0 from <b>err()</b> to indicate a warning condition after a method call. Similarly, a driver may return an empty string to indicate a 'success with information' condition. In both these cases the value is false but not undef. The <b>errstr()</b> and <b>state()</b> methods may be used to retrieve extra information in these cases.</p>
<p>See &quot;set_err&quot; for more information.</p>
<p><i>&quot;errstr&quot;</i><i></i></p>

<pre>  $str = $h-&gt;errstr;
</pre>
<p>Returns the native database engine error message from the last DBI method called. This has the same lifespan issues as the &quot;err&quot; method described above.</p>
<p>The returned string may contain multiple messages separated by newline characters.</p>
<p>The <b>errstr()</b> method should not be used to test for errors, use <b>err()</b> for that, because drivers may return 'success with information' or warning messages via <b>errstr()</b> for methods that have not 'failed'.</p>
<p>See &quot;set_err&quot; for more information.</p>
<p><i>&quot;state&quot;</i><i></i></p>

<pre>  $str = $h-&gt;state;
</pre>
<p>Returns a state code in the standard SQLSTATE five character format. Note that the specific success code 00000 is translated to any empty string (false). If the driver does not support SQLSTATE (and most don't), then <b>state()</b> will return &quot;S1000&quot; (General Error) for all errors.</p>
<p>The driver is free to return any value via &quot;state&quot;, e.g., warning codes, even if it has not declared an error by returning a true value via the &quot;err&quot; method described above.</p>
<p>The <b>state()</b> method should not be used to test for errors, use <b>err()</b> for that, because drivers may return a 'success with information' or warning state code via <b>state()</b> for methods that have not 'failed'.</p>
<p><i>&quot;set_err&quot;</i><i></i></p>

<pre>  $rv = $h-&gt;set_err($err, $errstr);
  $rv = $h-&gt;set_err($err, $errstr, $state);
  $rv = $h-&gt;set_err($err, $errstr, $state, $method);
  $rv = $h-&gt;set_err($err, $errstr, $state, $method, $rv);
</pre>
<p>Set the &quot;err&quot;, &quot;errstr&quot;, and &quot;state&quot; values for the handle. This method is typically only used by DBI drivers and DBI subclasses.</p>
<p>If the &quot;HandleSetErr&quot; attribute holds a reference to a subroutine it is called first. The subroutine can alter the $err, $errstr, $state, and $method values. See &quot;HandleSetErr&quot; for full details. If the subroutine returns a true value then the handle &quot;err&quot;, &quot;errstr&quot;, and &quot;state&quot; values are not altered and <b>set_err()</b> returns an empty list (it normally returns $rv which defaults to undef, see below).</p>
<p>Setting &quot;err&quot; to a <i>true</i> value indicates an error and will trigger the normal DBI error handling mechanisms, such as &quot;RaiseError&quot; and &quot;HandleError&quot;, if they are enabled, when execution returns from the DBI back to the application.</p>
<p>Setting &quot;err&quot; to &quot;&quot; indicates an 'information' state, and setting it to &quot;0&quot; indicates a 'warning' state. Setting &quot;err&quot; to &quot;undef&quot; also sets &quot;errstr&quot; to undef, and &quot;state&quot; to &quot;&quot;, irrespective of the values of the $errstr and $state parameters.</p>
<p>The $method parameter provides an alternate method name for the &quot;RaiseError&quot;/&quot;PrintError&quot;/&quot;RaiseWarn&quot;/&quot;PrintWarn&quot; error string instead of the fairly unhelpful '&quot;set_err&quot;'.</p>
<p>The &quot;set_err&quot; method normally returns undef. The $rv parameter provides an alternate return value.</p>
<p>Some special rules apply if the &quot;err&quot; or &quot;errstr&quot; values for the handle are <i>already</i> set...</p>
<p>If &quot;errstr&quot; is true then: &quot;&quot; [err was %s now %s]&quot;&quot; is appended if $err is true and &quot;err&quot; is already true and the new err value differs from the original one. Similarly &quot;&quot; [state was %s now %s]&quot;&quot; is appended if $state is true and &quot;state&quot; is already true and the new state value differs from the original one. Finally &quot;&quot;\n&quot;&quot; and the new $errstr are appended if $errstr differs from the existing errstr value. Obviously the %s's above are replaced by the corresponding values.</p>
<p>The handle &quot;err&quot; value is set to $err if: $err is true; or handle &quot;err&quot; value is undef; or $err is defined and the length is greater than the handle &quot;err&quot; length. The effect is that an 'information' state only overrides undef; a 'warning' overrides undef or 'information', and an 'error' state overrides anything.</p>
<p>The handle &quot;state&quot; value is set to $state if $state is true and the handle &quot;err&quot; value was set (by the rules above).</p>
<p>Support for warning and information states was added in DBI 1.41.</p>
<p><i>&quot;trace&quot;</i><i></i></p>

<pre>  $h-&gt;trace($trace_settings);
  $h-&gt;trace($trace_settings, $trace_filename);
  $trace_settings = $h-&gt;trace;
</pre>
<p>The <b>trace()</b> method is used to alter the trace settings for a handle (and any future children of that handle). It can also be used to change where the trace output is sent.</p>
<p>There's a similar method, &quot;DBI-&gt;trace&quot;, which sets the global default trace settings.</p>
<p>See the &quot;TRACING&quot; section for full details about the DBI's powerful tracing facilities.</p>
<p><i>&quot;trace_msg&quot;</i><i></i></p>

<pre>  $h-&gt;trace_msg($message_text);
  $h-&gt;trace_msg($message_text, $min_level);
</pre>
<p>Writes $message_text to the trace file if the trace level is greater than or equal to $min_level (which defaults to 1). Can also be called as &quot;DBI-&gt;trace_msg($msg)&quot;.</p>
<p>See &quot;TRACING&quot; for more details.</p>
<p><i>&quot;func&quot;</i><i></i></p>

<pre>  $h-&gt;func(@func_arguments, $func_name) or die ...;
</pre>
<p>The &quot;func&quot; method can be used to call private non-standard and non-portable methods implemented by the driver. Note that the function name is given as the <i>last</i> argument.</p>
<p>It's also important to note that the <b>func()</b> method does not clear a previous error ($DBI::err etc.) and it does not trigger automatic error detection (RaiseError etc.) so you must check the return status and/or $h-&gt;err to detect errors.</p>
<p>(This method is not directly related to calling stored procedures. Calling stored procedures is currently not defined by the DBI. Some drivers, such as DBD::Oracle, support it in non-portable ways. See driver documentation for more details.)</p>
<p>See also <b>install_method()</b> in DBI::DBD for how you can avoid needing to use <b>func()</b> and gain direct access to driver-private methods.</p>
<p><i>&quot;can&quot;</i><i></i></p>

<pre>  $is_implemented = $h-&gt;can($method_name);
</pre>
<p>Returns true if $method_name is implemented by the driver or a default method is provided by the DBI's driver base class. It returns false where a driver hasn't implemented a method and the default method is provided by the DBI's driver base class is just an empty stub.</p>
<p><i>&quot;parse_trace_flags&quot;</i><i></i></p>

<pre>  $trace_settings_integer = $h-&gt;parse_trace_flags($trace_settings);
</pre>
<p>Parses a string containing trace settings and returns the corresponding integer value used internally by the DBI and drivers.</p>
<p>The $trace_settings argument is a string containing a trace level between 0 and 15 and/or trace flag names separated by vertical bar (&quot;&quot;|&quot;&quot;) or comma (&quot;&quot;,&quot;&quot;) characters. For example: &quot;SQL|3|foo&quot;.</p>
<p>It uses the <b>parse_trace_flag()</b> method, described below, to process the individual trace flag names.</p>
<p>The <b>parse_trace_flags()</b> method was added in DBI 1.42.</p>
<p><i>&quot;parse_trace_flag&quot;</i><i></i></p>

<pre>  $bit_flag = $h-&gt;parse_trace_flag($trace_flag_name);
</pre>
<p>Returns the bit flag corresponding to the trace flag name in $trace_flag_name. Drivers are expected to override this method and check if $trace_flag_name is a driver specific trace flags and, if not, then call the DBI's default <b>parse_trace_flag()</b>.</p>
<p>The <b>parse_trace_flag()</b> method was added in DBI 1.42.</p>
<p><i>&quot;private_attribute_info&quot;</i><i></i></p>

<pre>  $hash_ref = $h-&gt;private_attribute_info();
</pre>
<p>Returns a reference to a hash whose keys are the names of driver-private handle attributes available for the kind of handle (driver, database, statement) that the method was called on.</p>
<p>For example, the return value when called with a DBD::Sybase $dbh could look like this:</p>

<pre>  {
      syb_dynamic_supported =&gt; undef,
      syb_oc_version =&gt; undef,
      syb_server_version =&gt; undef,
      syb_server_version_string =&gt; undef,
  }
</pre>
<p>and when called with a DBD::Sybase $sth they could look like this:</p>

<pre>  {
      syb_types =&gt; undef,
      syb_proc_status =&gt; undef,
      syb_result_type =&gt; undef,
  }
</pre>
<p>The values should be undef. Meanings may be assigned to particular values in future.</p>
<p><i>&quot;swap_inner_handle&quot;</i><i></i></p>

<pre>  $rc = $h1-&gt;swap_inner_handle( $h2 );
  $rc = $h1-&gt;swap_inner_handle( $h2, $allow_reparent );
</pre>
<p>Brain transplants for handles. You don't need to know about this unless you want to become a handle surgeon.</p>
<p>A DBI handle is a reference to a tied hash. A tied hash has an <i>inner</i> hash that actually holds the contents. The <b>swap_inner_handle()</b> method swaps the inner hashes between two handles. The $h1 and $h2 handles still point to the same tied hashes, but what those hashes are tied to has been swapped. In effect $h1 <i>becomes</i> $h2 and vice-versa. This is powerful stuff, expect problems. Use with care.</p>
<p>As a small safety measure, the two handles, $h1 and $h2, have to share the same parent unless $allow_reparent is true.</p>
<p>The <b>swap_inner_handle()</b> method was added in DBI 1.44.</p>
<p>Here's a quick kind of 'diagram' as a worked example to help think about what's happening:</p>

<pre>    Original state:
            dbh1o -&gt; dbh1i
            sthAo -&gt; sthAi(dbh1i)
            dbh2o -&gt; dbh2i
    swap_inner_handle dbh1o with dbh2o:
            dbh2o -&gt; dbh1i
            sthAo -&gt; sthAi(dbh1i)
            dbh1o -&gt; dbh2i
    create new sth from dbh1o:
            dbh2o -&gt; dbh1i
            sthAo -&gt; sthAi(dbh1i)
            dbh1o -&gt; dbh2i
            sthBo -&gt; sthBi(dbh2i)
    swap_inner_handle sthAo with sthBo:
            dbh2o -&gt; dbh1i
            sthBo -&gt; sthAi(dbh1i)
            dbh1o -&gt; dbh2i
            sthAo -&gt; sthBi(dbh2i)
</pre>
<p><i>&quot;visit_child_handles&quot;</i><i></i></p>

<pre>  $h-&gt;visit_child_handles( $coderef );
  $h-&gt;visit_child_handles( $coderef, $info );
</pre>
<p>Where $coderef is a reference to a subroutine and $info is an arbitrary value which, if undefined, defaults to a reference to an empty hash. Returns $info.</p>
<p>For each child handle of $h, if any, $coderef is invoked as:</p>

<pre>  $coderef-&gt;($child_handle, $info);
</pre>
<p>If the execution of $coderef returns a true value then &quot;visit_child_handles&quot; is called on that child handle and passed the returned value as $info.</p>
<p>For example:</p>

<pre>  # count database connections with names (DSN) matching a pattern
  my $connections = 0;
  $dbh-&gt;{Driver}-&gt;visit_child_handles(sub {
      my ($h, $info) = @_;
      ++$connections if $h-&gt;{Name} =~ /foo/;
      return 0; # don't visit kids
  })
</pre>
<p>See also &quot;visit_handles&quot;.</p> <h2>ATTRIBUTES COMMON TO ALL HANDLES</h2>
<p>These attributes are common to all types of DBI handles.</p>
<p>Some attributes are inherited by child handles. That is, the value of an inherited attribute in a newly created statement handle is the same as the value in the parent database handle. Changes to attributes in the new statement handle do not affect the parent database handle and changes to the database handle do not affect existing statement handles, only future ones.</p>
<p>Attempting to set or get the value of an unknown attribute generates a warning, except for private driver specific attributes (which all have names starting with a lowercase letter).</p>
<p>Example:</p>

<pre>  $h-&gt;{AttributeName} = ...;    # set/write
  ... = $h-&gt;{AttributeName};    # get/read
</pre>
<p><i>&quot;Warn&quot;</i><i></i></p>
<p>Type: boolean, inherited</p>
<p>The &quot;Warn&quot; attribute enables useful warnings for certain bad practices. It is enabled by default and should only be disabled in rare circumstances. Since warnings are generated using the Perl &quot;warn&quot; function, they can be intercepted using the Perl $SIG{__WARN__} hook.</p>
<p>The &quot;Warn&quot; attribute is not related to the &quot;PrintWarn&quot; attribute.</p>
<p><i>&quot;Active&quot;</i><i></i></p>
<p>Type: boolean, read-only</p>
<p>The &quot;Active&quot; attribute is true if the handle object is &quot;active&quot;. This is rarely used in applications. The exact meaning of active is somewhat vague at the moment. For a database handle it typically means that the handle is connected to a database (&quot;$dbh-&gt;disconnect&quot; sets &quot;Active&quot; off). For a statement handle it typically means that the handle is a &quot;SELECT&quot; that may have more data to fetch. (Fetching all the data or calling &quot;$sth-&gt;finish&quot; sets &quot;Active&quot; off.)</p>
<p><i>&quot;Executed&quot;</i><i></i></p>
<p>Type: boolean</p>
<p>The &quot;Executed&quot; attribute is true if the handle object has been &quot;executed&quot;. Currently only the $dbh <b>do()</b> method and the $sth <b>execute()</b>, <b>execute_array()</b>, and <b>execute_for_fetch()</b> methods set the &quot;Executed&quot; attribute.</p>
<p>When it's set on a handle it is also set on the parent handle at the same time. So calling <b>execute()</b> on a $sth also sets the &quot;Executed&quot; attribute on the parent $dbh.</p>
<p>The &quot;Executed&quot; attribute for a database handle is cleared by the <b>commit()</b> and <b>rollback()</b> methods (even if they fail). The &quot;Executed&quot; attribute of a statement handle is not cleared by the DBI under any circumstances and so acts as a permanent record of whether the statement handle was ever used.</p>
<p>The &quot;Executed&quot; attribute was added in DBI 1.41.</p>
<p><i>&quot;Kids&quot;</i><i></i></p>
<p>Type: integer, read-only</p>
<p>For a driver handle, &quot;Kids&quot; is the number of currently existing database handles that were created from that driver handle. For a database handle, &quot;Kids&quot; is the number of currently existing statement handles that were created from that database handle. For a statement handle, the value is zero.</p>
<p><i>&quot;ActiveKids&quot;</i><i></i></p>
<p>Type: integer, read-only</p>
<p>Like &quot;Kids&quot;, but only counting those that are &quot;Active&quot; (as above).</p>
<p><i>&quot;CachedKids&quot;</i><i></i></p>
<p>Type: hash ref</p>
<p>For a database handle, &quot;CachedKids&quot; returns a reference to the cache (hash) of statement handles created by the &quot;prepare_cached&quot; method. For a driver handle, returns a reference to the cache (hash) of database handles created by the &quot;connect_cached&quot; method.</p>
<p><i>&quot;Type&quot;</i><i></i></p>
<p>Type: scalar, read-only</p>
<p>The &quot;Type&quot; attribute identifies the type of a DBI handle. Returns &quot;dr&quot; for driver handles, &quot;db&quot; for database handles and &quot;st&quot; for statement handles.</p>
<p><i>&quot;ChildHandles&quot;</i><i></i></p>
<p>Type: array ref</p>
<p>The ChildHandles attribute contains a reference to an array of all the handles created by this handle which are still accessible. The contents of the array are weak-refs and will become undef when the handle goes out of scope. (They're cleared out occasionally.)</p>
<p>&quot;ChildHandles&quot; returns undef if your perl version does not support weak references (check the Scalar::Util module). The referenced array returned should be treated as read-only.</p>
<p>For example, to enumerate all driver handles, database handles and statement handles:</p>

<pre>    sub show_child_handles {
        my ($h, $level) = @_;
        printf &quot;%sh %s %s\n&quot;, $h-&gt;{Type}, &quot;\t&quot; x $level, $h;
        show_child_handles($_, $level + 1)
            for (grep { defined } @{$h-&gt;{ChildHandles}});
    }
    my %drivers = DBI-&gt;installed_drivers();
    show_child_handles($_, 0) for (values %drivers);
</pre>
<p><i>&quot;CompatMode&quot;</i><i></i></p>
<p>Type: boolean, inherited</p>
<p>The &quot;CompatMode&quot; attribute is used by emulation layers (such as Oraperl) to enable compatible behaviour in the underlying driver (e.g., DBD::Oracle) for this handle. Not normally set by application code.</p>
<p>It also has the effect of disabling the 'quick FETCH' of attribute values from the handles attribute cache. So all attribute values are handled by the drivers own FETCH method. This makes them slightly slower but is useful for special-purpose drivers like DBD::Multiplex.</p>
<p><i>&quot;InactiveDestroy&quot;</i><i></i></p>
<p>Type: boolean</p>
<p>The default value, false, means a handle will be fully destroyed as normal when the last reference to it is removed, just as you'd expect.</p>
<p>If set true then the handle will be treated by the DESTROY as if it was no longer Active, and so the <i>database engine</i> related effects of DESTROYing a handle will be skipped. Think of the name as meaning 'treat the handle as not-Active in the DESTROY method'.</p>
<p>For a database handle, this attribute does not disable an <i>explicit</i> call to the disconnect method, only the implicit call from DESTROY that happens if the handle is still marked as &quot;Active&quot;.</p>
<p>This attribute is specifically designed for use in Unix applications that &quot;fork&quot; child processes. For some drivers, when the child process exits the destruction of inherited handles cause the corresponding handles in the parent process to cease working.</p>
<p>Either the parent or the child process, but not both, should set &quot;InactiveDestroy&quot; true on all their shared handles. Alternatively, and preferably, the &quot;AutoInactiveDestroy&quot; can be set in the parent on connect.</p>
<p>To help tracing applications using fork the process id is shown in the trace log whenever a DBI or handle <b>trace()</b> method is called. The process id also shown for <i>every</i> method call if the DBI trace level (not handle trace level) is set high enough to show the trace from the DBI's method dispatcher, e.g. &gt;= 9.</p>
<p><i>&quot;AutoInactiveDestroy&quot;</i><i></i></p>
<p>Type: boolean, inherited</p>
<p>The &quot;InactiveDestroy&quot; attribute, described above, needs to be explicitly set in the child process after a <b>fork()</b>, on every active database and statement handle. This is a problem if the code that performs the <b>fork()</b> is not under your control, perhaps in a third-party module. Use &quot;AutoInactiveDestroy&quot; to get around this situation.</p>
<p>If set true, the DESTROY method will check the process id of the handle and, if different from the current process id, it will set the <i>InactiveDestroy</i> attribute. It is strongly recommended that &quot;AutoInactiveDestroy&quot; is enabled on all new code (it's only not enabled by default to avoid backwards compatibility problems).</p>
<p>This is the example it's designed to deal with:</p>

<pre>    my $dbh = DBI-&gt;connect(...);
    some_code_that_forks(); # Perhaps without your knowledge
    # Child process dies, destroying the inherited dbh
    $dbh-&gt;do(...); # Breaks because parent $dbh is now broken
</pre>
<p>The &quot;AutoInactiveDestroy&quot; attribute was added in DBI 1.614.</p>
<p><i>&quot;PrintWarn&quot;</i><i></i></p>
<p>Type: boolean, inherited</p>
<p>The &quot;PrintWarn&quot; attribute controls the printing of warnings recorded by the driver. When set to a true value (the default) the DBI will check method calls to see if a warning condition has been set. If so, the DBI will effectively do a &quot;warn(&quot;$class $method warning: $DBI::errstr&quot;)&quot; where $class is the driver class and $method is the name of the method which failed. E.g.,</p>

<pre>  DBD::Oracle::db execute warning: ... warning text here ...
</pre>
<p>If desired, the warnings can be caught and processed using a $SIG{__WARN__} handler or modules like CGI::Carp and CGI::ErrorWrap.</p>
<p>See also &quot;set_err&quot; for how warnings are recorded and &quot;HandleSetErr&quot; for how to influence it.</p>
<p>Fetching the full details of warnings can require an extra round-trip to the database server for some drivers. In which case the driver may opt to only fetch the full details of warnings if the &quot;PrintWarn&quot; attribute is true. If &quot;PrintWarn&quot; is false then these drivers should still indicate the fact that there were warnings by setting the warning string to, for example: &quot;3 warnings&quot;.</p>
<p><i>&quot;PrintError&quot;</i><i></i></p>
<p>Type: boolean, inherited</p>
<p>The &quot;PrintError&quot; attribute can be used to force errors to generate warnings (using &quot;warn&quot;) in addition to returning error codes in the normal way. When set &quot;on&quot;, any method which results in an error occurring will cause the DBI to effectively do a &quot;warn(&quot;$class $method failed: $DBI::errstr&quot;)&quot; where $class is the driver class and $method is the name of the method which failed. E.g.,</p>

<pre>  DBD::Oracle::db prepare failed: ... error text here ...
</pre>
<p>By default, &quot;DBI-&gt;connect&quot; sets &quot;PrintError&quot; &quot;on&quot;.</p>
<p>If desired, the warnings can be caught and processed using a $SIG{__WARN__} handler or modules like CGI::Carp and CGI::ErrorWrap.</p>
<p><i>&quot;RaiseWarn&quot;</i><i></i></p>
<p>Type: boolean, inherited</p>
<p>The &quot;RaiseWarn&quot; attribute can be used to force warnings to raise exceptions rather then simply printing them. It is &quot;off&quot; by default. When set &quot;on&quot;, any method which sets warning condition will cause the DBI to effectively do a &quot;die(&quot;$class $method warning: $DBI::errstr&quot;)&quot;, where $class is the driver class and $method is the name of the method that sets warning condition. E.g.,</p>

<pre>  DBD::Oracle::db execute warning: ... warning text here ...
</pre>
<p>If you turn &quot;RaiseWarn&quot; on then you'd normally turn &quot;PrintWarn&quot; off. If &quot;PrintWarn&quot; is also on, then the &quot;PrintWarn&quot; is done first (naturally).</p>
<p>This attribute was added in DBI 1.643.</p>
<p><i>&quot;RaiseError&quot;</i><i></i></p>
<p>Type: boolean, inherited</p>
<p>The &quot;RaiseError&quot; attribute can be used to force errors to raise exceptions rather than simply return error codes in the normal way. It is &quot;off&quot; by default. When set &quot;on&quot;, any method which results in an error will cause the DBI to effectively do a &quot;die(&quot;$class $method failed: $DBI::errstr&quot;)&quot;, where $class is the driver class and $method is the name of the method that failed. E.g.,</p>

<pre>  DBD::Oracle::db prepare failed: ... error text here ...
</pre>
<p>If you turn &quot;RaiseError&quot; on then you'd normally turn &quot;PrintError&quot; off. If &quot;PrintError&quot; is also on, then the &quot;PrintError&quot; is done first (naturally).</p>
<p>Typically &quot;RaiseError&quot; is used in conjunction with &quot;eval&quot;, or a module like Try::Tiny or TryCatch, to catch the exception that's been thrown and handle it. For example:</p>

<pre>  use Try::Tiny;
  try {
    ...
    $sth-&gt;execute();
    ...
  } catch {
    # $sth-&gt;err and $DBI::err will be true if error was from DBI
    warn $_; # print the error (which Try::Tiny puts into $_)
    ... # do whatever you need to deal with the error
  };
</pre>
<p>In the catch block the $DBI::lasth variable can be useful for diagnosis and reporting if you can't be sure which handle triggered the error. For example, $DBI::lasth-&gt;{Type} and $DBI::lasth-&gt;{Statement}.</p>
<p>See also &quot;Transactions&quot;.</p>
<p>If you want to temporarily turn &quot;RaiseError&quot; off (inside a library function that is likely to fail, for example), the recommended way is like this:</p>

<pre>  {
    local $h-&gt;{RaiseError};  # localize and turn off for this block
    ...
  }
</pre>
<p>The original value will automatically and reliably be restored by Perl, regardless of how the block is exited. The same logic applies to other attributes, including &quot;PrintError&quot;.</p>
<p><i>&quot;HandleError&quot;</i><i></i></p>
<p>Type: code ref, inherited</p>
<p>The &quot;HandleError&quot; attribute can be used to provide your own alternative behaviour in case of errors. If set to a reference to a subroutine then that subroutine is called when an error is detected (at the same point that &quot;RaiseError&quot; and &quot;PrintError&quot; are handled). It is called also when &quot;RaiseWarn&quot; is enabled and a warning is detected.</p>
<p>The subroutine is called with three parameters: the error message string that &quot;RaiseError&quot;, &quot;RaiseWarn&quot; or &quot;PrintError&quot; would use, the DBI handle being used (dbh, sth or drh as appropriate) and the first value being returned by the method that failed (typically undef).</p>
<p>If the subroutine returns a false value then the &quot;RaiseError&quot;, &quot;RaiseWarn&quot; and/or &quot;PrintError&quot; attributes are checked and acted upon as normal.</p>
<p>For example, to &quot;die&quot; with a full stack trace for any error:</p>

<pre>  use Carp;
  $h-&gt;{HandleError} = sub { confess(shift) };
</pre>
<p>Or to turn errors into exceptions:</p>

<pre>  use Exception; # or your own favourite exception module
  $h-&gt;{HandleError} = sub { Exception-&gt;new('DBI')-&gt;raise($_[0]) };
</pre>
<p>It is possible to 'stack' multiple HandleError handlers by using closures:</p>

<pre>  sub your_subroutine {
    my $previous_handler = $h-&gt;{HandleError};
    $h-&gt;{HandleError} = sub {
      return 1 if $previous_handler and &amp;$previous_handler(@_);
      ... your code here ...
    };
  }
</pre>
<p>Using a &quot;my&quot; inside a subroutine to store the previous &quot;HandleError&quot; value is important. See perlsub and perlref for more information about <i>closures</i>.</p>
<p>It is possible for &quot;HandleError&quot; to alter the error message that will be used by &quot;RaiseError&quot;, &quot;RaiseWarn&quot; and &quot;PrintError&quot; if it returns false. It can do that by altering the value of $_[0]. This example appends a stack trace to all errors and, unlike the previous example using Carp::confess, this will work &quot;PrintError&quot; as well as &quot;RaiseError&quot;:</p>

<pre>  $h-&gt;{HandleError} = sub { $_[0]=Carp::longmess($_[0]); 0; };
</pre>
<p>It is also possible for &quot;HandleError&quot; to hide an error, to a limited degree, by using &quot;set_err&quot; to reset $DBI::err and $DBI::errstr, and altering the return value of the failed method. For example:</p>

<pre>  $h-&gt;{HandleError} = sub {
    return 0 unless $_[0] =~ /^\S+ fetchrow_arrayref failed:/;
    return 0 unless $_[1]-&gt;err == 1234; # the error to 'hide'
    $h-&gt;set_err(undef,undef);   # turn off the error
    $_[2] = [ ... ];    # supply alternative return value
    return 1;
  };
</pre>
<p>This only works for methods which return a single value and is hard to make reliable (avoiding infinite loops, for example) and so isn't recommended for general use! If you find a <i>good</i> use for it then please let me know.</p>
<p><i>&quot;HandleSetErr&quot;</i><i></i></p>
<p>Type: code ref, inherited</p>
<p>The &quot;HandleSetErr&quot; attribute can be used to intercept the setting of handle &quot;err&quot;, &quot;errstr&quot;, and &quot;state&quot; values. If set to a reference to a subroutine then that subroutine is called whenever <b>set_err()</b> is called, typically by the driver or a subclass.</p>
<p>The subroutine is called with five arguments, the first five that were passed to <b>set_err()</b>: the handle, the &quot;err&quot;, &quot;errstr&quot;, and &quot;state&quot; values being set, and the method name. These can be altered by changing the values in the @_ array. The return value affects <b>set_err()</b> behaviour, see &quot;set_err&quot; for details.</p>
<p>It is possible to 'stack' multiple HandleSetErr handlers by using closures. See &quot;HandleError&quot; for an example.</p>
<p>The &quot;HandleSetErr&quot; and &quot;HandleError&quot; subroutines differ in subtle but significant ways. HandleError is only invoked at the point where the DBI is about to return to the application with &quot;err&quot; set true. It's not invoked by the failure of a method that's been called by another DBI method. HandleSetErr, on the other hand, is called whenever <b>set_err()</b> is called with a defined &quot;err&quot; value, even if false. So it's not just for errors, despite the name, but also warn and info states. The <b>set_err()</b> method, and thus HandleSetErr, may be called multiple times within a method and is usually invoked from deep within driver code.</p>
<p>In theory a driver can use the return value from HandleSetErr via <b>set_err()</b> to decide whether to continue or not. If <b>set_err()</b> returns an empty list, indicating that the HandleSetErr code has 'handled' the 'error', the driver could then continue instead of failing (if that's a reasonable thing to do). This isn't excepted to be common and any such cases should be clearly marked in the driver documentation and discussed on the dbi-dev mailing list.</p>
<p>The &quot;HandleSetErr&quot; attribute was added in DBI 1.41.</p>
<p><i>&quot;ErrCount&quot;</i><i></i></p>
<p>Type: unsigned integer</p>
<p>The &quot;ErrCount&quot; attribute is incremented whenever the <b>set_err()</b> method records an error. It isn't incremented by warnings or information states. It is not reset by the DBI at any time.</p>
<p>The &quot;ErrCount&quot; attribute was added in DBI 1.41. Older drivers may not have been updated to use <b>set_err()</b> to record errors and so this attribute may not be incremented when using them.</p>
<p><i>&quot;ShowErrorStatement&quot;</i><i></i></p>
<p>Type: boolean, inherited</p>
<p>The &quot;ShowErrorStatement&quot; attribute can be used to cause the relevant Statement text to be appended to the error messages generated by the &quot;RaiseError&quot;, &quot;PrintError&quot;, &quot;RaiseWarn&quot; and &quot;PrintWarn&quot; attributes. Only applies to errors on statement handles plus the <b>prepare()</b>, <b>do()</b>, and the various &quot;select*()&quot; database handle methods. (The exact format of the appended text is subject to change.)</p>
<p>If &quot;$h-&gt;{ParamValues}&quot; returns a hash reference of parameter (placeholder) values then those are formatted and appended to the end of the Statement text in the error message.</p>
<p><i>&quot;TraceLevel&quot;</i><i></i></p>
<p>Type: integer, inherited</p>
<p>The &quot;TraceLevel&quot; attribute can be used as an alternative to the &quot;trace&quot; method to set the DBI trace level and trace flags for a specific handle. See &quot;TRACING&quot; for more details.</p>
<p>The &quot;TraceLevel&quot; attribute is especially useful combined with &quot;local&quot; to alter the trace settings for just a single block of code.</p>
<p><i>&quot;FetchHashKeyName&quot;</i><i></i></p>
<p>Type: string, inherited</p>
<p>The &quot;FetchHashKeyName&quot; attribute is used to specify whether the <b>fetchrow_hashref()</b> method should perform case conversion on the field names used for the hash keys. For historical reasons it defaults to '&quot;NAME&quot;' but it is recommended to set it to '&quot;NAME_lc&quot;' (convert to lower case) or '&quot;NAME_uc&quot;' (convert to upper case) according to your preference. It can only be set for driver and database handles. For statement handles the value is frozen when <b>prepare()</b> is called.</p>
<p><i>&quot;ChopBlanks&quot;</i><i></i></p>
<p>Type: boolean, inherited</p>
<p>The &quot;ChopBlanks&quot; attribute can be used to control the trimming of trailing space characters from fixed width character (CHAR) fields. No other field types are affected, even where field values have trailing spaces.</p>
<p>The default is false (although it is possible that the default may change). Applications that need specific behaviour should set the attribute as needed.</p>
<p>Drivers are not required to support this attribute, but any driver which does not support it must arrange to return &quot;undef&quot; as the attribute value.</p>
<p><i>&quot;LongReadLen&quot;</i><i></i></p>
<p>Type: unsigned integer, inherited</p>
<p>The &quot;LongReadLen&quot; attribute may be used to control the maximum length of 'long' type fields (LONG, BLOB, CLOB, MEMO, etc.) which the driver will read from the database automatically when it fetches each row of data.</p>
<p>The &quot;LongReadLen&quot; attribute only relates to fetching and reading long values; it is not involved in inserting or updating them.</p>
<p>A value of 0 means not to automatically fetch any long data. Drivers may return undef or an empty string for long fields when &quot;LongReadLen&quot; is 0.</p>
<p>The default is typically 0 (zero) or 80 bytes but may vary between drivers. Applications fetching long fields should set this value to slightly larger than the longest long field value to be fetched.</p>
<p>Some databases return some long types encoded as pairs of hex digits. For these types, &quot;LongReadLen&quot; relates to the underlying data length and not the doubled-up length of the encoded string.</p>
<p>Changing the value of &quot;LongReadLen&quot; for a statement handle after it has been &quot;prepare&quot;'d will typically have no effect, so it's common to set &quot;LongReadLen&quot; on the $dbh before calling &quot;prepare&quot;.</p>
<p>For most drivers the value used here has a direct effect on the memory used by the statement handle while it's active, so don't be too generous. If you can't be sure what value to use you could execute an extra select statement to determine the longest value. For example:</p>

<pre>  $dbh-&gt;{LongReadLen} = $dbh-&gt;selectrow_array(qq{
      SELECT MAX(OCTET_LENGTH(long_column_name))
      FROM table WHERE ...
  });
  $sth = $dbh-&gt;prepare(qq{
      SELECT long_column_name, ... FROM table WHERE ...
  });
</pre>
<p>You may need to take extra care if the table can be modified between the first select and the second being executed. You may also need to use a different function if <b>OCTET_LENGTH()</b> does not work for long types in your database. For example, for Sybase use <b>DATALENGTH()</b> and for Oracle use <b>LENGTHB()</b>.</p>
<p>See also &quot;LongTruncOk&quot; for information on truncation of long types.</p>
<p><i>&quot;LongTruncOk&quot;</i><i></i></p>
<p>Type: boolean, inherited</p>
<p>The &quot;LongTruncOk&quot; attribute may be used to control the effect of fetching a long field value which has been truncated (typically because it's longer than the value of the &quot;LongReadLen&quot; attribute).</p>
<p>By default, &quot;LongTruncOk&quot; is false and so fetching a long value that needs to be truncated will cause the fetch to fail. (Applications should always be sure to check for errors after a fetch loop in case an error, such as a divide by zero or long field truncation, caused the fetch to terminate prematurely.)</p>
<p>If a fetch fails due to a long field truncation when &quot;LongTruncOk&quot; is false, many drivers will allow you to continue fetching further rows.</p>
<p>See also &quot;LongReadLen&quot;.</p>
<p><i>&quot;TaintIn&quot;</i><i></i></p>
<p>Type: boolean, inherited</p>
<p>If the &quot;TaintIn&quot; attribute is set to a true value <i>and</i> Perl is running in taint mode (e.g., started with the &quot;-T&quot; option), then all the arguments to most DBI method calls are checked for being tainted. <i>This may change.</i></p>
<p>The attribute defaults to off, even if Perl is in taint mode. See perlsec for more about taint mode. If Perl is not running in taint mode, this attribute has no effect.</p>
<p>When fetching data that you trust you can turn off the TaintIn attribute, for that statement handle, for the duration of the fetch loop.</p>
<p>The &quot;TaintIn&quot; attribute was added in DBI 1.31.</p>
<p><i>&quot;TaintOut&quot;</i><i></i></p>
<p>Type: boolean, inherited</p>
<p>If the &quot;TaintOut&quot; attribute is set to a true value <i>and</i> Perl is running in taint mode (e.g., started with the &quot;-T&quot; option), then most data fetched from the database is considered tainted. <i>This may change.</i></p>
<p>The attribute defaults to off, even if Perl is in taint mode. See perlsec for more about taint mode. If Perl is not running in taint mode, this attribute has no effect.</p>
<p>When fetching data that you trust you can turn off the TaintOut attribute, for that statement handle, for the duration of the fetch loop.</p>
<p>Currently only fetched data is tainted. It is possible that the results of other DBI method calls, and the value of fetched attributes, may also be tainted in future versions. That change may well break your applications unless you take great care now. If you use DBI Taint mode, please report your experience and any suggestions for changes.</p>
<p>The &quot;TaintOut&quot; attribute was added in DBI 1.31.</p>
<p><i>&quot;Taint&quot;</i><i></i></p>
<p>Type: boolean, inherited</p>
<p>The &quot;Taint&quot; attribute is a shortcut for &quot;TaintIn&quot; and &quot;TaintOut&quot; (it is also present for backwards compatibility).</p>
<p>Setting this attribute sets both &quot;TaintIn&quot; and &quot;TaintOut&quot;, and retrieving it returns a true value if and only if &quot;TaintIn&quot; and &quot;TaintOut&quot; are both set to true values.</p>
<p><i>&quot;Profile&quot;</i><i></i></p>
<p>Type: inherited</p>
<p>The &quot;Profile&quot; attribute enables the collection and reporting of method call timing statistics. See the DBI::Profile module documentation for <i>much</i> more detail.</p>
<p>The &quot;Profile&quot; attribute was added in DBI 1.24.</p>
<p><i>&quot;ReadOnly&quot;</i><i></i></p>
<p>Type: boolean, inherited</p>
<p>An application can set the &quot;ReadOnly&quot; attribute of a handle to a true value to indicate that it will not be attempting to make any changes using that handle or any children of it.</p>
<p>Note that the exact definition of 'read only' is rather fuzzy. For more details see the documentation for the driver you're using.</p>
<p>If the driver can make the handle truly read-only then it should (unless doing so would have unpleasant side effect, like changing the consistency level from per-statement to per-session). Otherwise the attribute is simply advisory.</p>
<p>A driver can set the &quot;ReadOnly&quot; attribute itself to indicate that the data it is connected to cannot be changed for some reason.</p>
<p>If the driver cannot ensure the &quot;ReadOnly&quot; attribute is adhered to it will record a warning. In this case reading the &quot;ReadOnly&quot; attribute back after it is set true will return true even if the underlying driver cannot ensure this (so any application knows the application declared itself ReadOnly).</p>
<p>Library modules and proxy drivers can use the attribute to influence their behavior. For example, the DBD::Gofer driver considers the &quot;ReadOnly&quot; attribute when making a decision about whether to retry an operation that failed.</p>
<p>The attribute should be set to 1 or 0 (or undef). Other values are reserved.</p>
<p><i>&quot;Callbacks&quot;</i><i></i></p>
<p>Type: hash ref</p>
<p>The DBI callback mechanism lets you intercept, and optionally replace, any method call on a DBI handle. At the extreme, it lets you become a puppet master, deceiving the application in any way you want.</p>
<p>The &quot;Callbacks&quot; attribute is a hash reference where the keys are DBI method names and the values are code references. For each key naming a method, the DBI will execute the associated code reference before executing the method.</p>
<p>The arguments to the code reference will be the same as to the method, including the invocant (a database handle or statement handle). For example, say that to callback to some code on a call to prepare():</p>

<pre>  $dbh-&gt;{Callbacks} = {
      prepare =&gt; sub {
          my ($dbh, $query, $attrs) = @_;
          print &quot;Preparing q{$query}\n&quot;
      },
  };
</pre>
<p>The callback would then be executed when you called the prepare() method:</p>

<pre>  $dbh-&gt;prepare('SELECT 1');
</pre>
<p>And the output of course would be:</p>

<pre>  Preparing q{SELECT 1}
</pre>
<p>Because callbacks are executed <i>before</i> the methods they're associated with, you can modify the arguments before they're passed on to the method call. For example, to make sure that all calls to prepare() are immediately prepared by DBD::Pg, add a callback that makes sure that the &quot;pg_prepare_now&quot; attribute is always set:</p>

<pre>  my $dbh = DBI-&gt;connect($dsn, $username, $auth, {
      Callbacks =&gt; {
          prepare =&gt; sub {
              $_[2] ||= {};
              $_[2]-&gt;{pg_prepare_now} = 1;
              return; # must return nothing
          },
      }
  });
</pre>
<p>Note that we are editing the contents of @_ directly. In this case we've created the attributes hash if it's not passed to the &quot;prepare&quot; call.</p>
<p>You can also prevent the associated method from ever executing. While a callback executes, $_ holds the method name. (This allows multiple callbacks to share the same code reference and still know what method was called.) To prevent the method from executing, simply &quot;undef $_&quot;. For example, if you wanted to disable calls to ping(), you could do this:</p>

<pre>  $dbh-&gt;{Callbacks} = {
      ping =&gt; sub {
          # tell dispatch to not call the method:
          undef $_;
          # return this value instead:
          return &quot;42 bells&quot;;
      }
  };
</pre>
<p>As with other attributes, Callbacks can be specified on a handle or via the attributes to connect(). Callbacks can also be applied to a statement methods on a statement handle. For example:</p>

<pre>  $sth-&gt;{Callbacks} = {
      execute =&gt; sub {
          print &quot;Executing &quot;, shift-&gt;{Statement}, &quot;\n&quot;;
      }
  };
</pre>
<p>The &quot;Callbacks&quot; attribute of a database handle isn't copied to any statement handles it creates. So setting callbacks for a statement handle requires you to set the &quot;Callbacks&quot; attribute on the statement handle yourself, as in the example above, or use the special &quot;ChildCallbacks&quot; key described below.</p>
<p><b>Special Keys in Callbacks Attribute</b></p>
<p>In addition to DBI handle method names, the &quot;Callbacks&quot; hash reference supports four additional keys.</p>
<p>The first is the &quot;ChildCallbacks&quot; key. When a statement handle is created from a database handle the &quot;ChildCallbacks&quot; key of the database handle's &quot;Callbacks&quot; attribute, if any, becomes the new &quot;Callbacks&quot; attribute of the statement handle. This allows you to define callbacks for all statement handles created from a database handle. For example, if you wanted to count how many times &quot;execute&quot; was called in your application, you could write:</p>

<pre>  my $exec_count = 0;
  my $dbh = DBI-&gt;connect( $dsn, $username, $auth, {
      Callbacks =&gt; {
          ChildCallbacks =&gt; {
              execute =&gt; sub { $exec_count++; return; }
          }
      }
  });
  END {
      print &quot;The execute method was called $exec_count times\n&quot;;
  }
</pre>
<p>The other three special keys are &quot;connect_cached.new&quot;, &quot;connect_cached.connected&quot;, and &quot;connect_cached.reused&quot;. These keys define callbacks that are called when connect_cached() is called, but allow different behaviors depending on whether a new handle is created or a handle is returned. The callback is invoked with these arguments: &quot;$dbh, $dsn, $user, $auth, $attr&quot;.</p>
<p>For example, some applications uses connect_cached() to connect with &quot;AutoCommit&quot; enabled and then disable &quot;AutoCommit&quot; temporarily for transactions. If connect_cached() is called during a transaction, perhaps in a utility method, then it might select the same cached handle and then force &quot;AutoCommit&quot; on, forcing a commit of the transaction. See the &quot;connect_cached&quot; documentation for one way to deal with that. Here we'll describe an alternative approach using a callback.</p>
<p>Because the &quot;connect_cached.new&quot; and &quot;connect_cached.reused&quot; callbacks are invoked before connect_cached() has applied the connect attributes, you can use them to edit the attributes that will be applied. To prevent a cached handle from having its transactions committed before it's returned, you can eliminate the &quot;AutoCommit&quot; attribute in a &quot;connect_cached.reused&quot; callback, like so:</p>

<pre>  my $cb = {
      'connect_cached.reused' =&gt; sub { delete $_[4]-&gt;{AutoCommit} },
  };
  sub dbh {
      my $self = shift;
      DBI-&gt;connect_cached( $dsn, $username, $auth, {
          PrintError =&gt; 0,
          RaiseError =&gt; 1,
          AutoCommit =&gt; 1,
          Callbacks  =&gt; $cb,
      });
  }
</pre>
<p>The upshot is that new database handles are created with &quot;AutoCommit&quot; enabled, while cached database handles are left in whatever transaction state they happened to be in when retrieved from the cache.</p>
<p>Note that we've also used a lexical for the callbacks hash reference. This is because connect_cached() returns a new database handle if any of the attributes passed to is have changed. If we used an inline hash reference, connect_cached() would return a new database handle every time. Which would rather defeat the purpose.</p>
<p>A more common application for callbacks is setting connection state only when a new connection is made (by <b>connect()</b> or <b>connect_cached()</b>). Adding a callback to the connected method (when using &quot;connect&quot;) or via &quot;connect_cached.connected&quot; (when using <b>connect_cached()</b>&gt;) makes this easy. The <b>connected()</b> method is a no-op by default (unless you subclass the DBI and change it). The DBI calls it to indicate that a new connection has been made and the connection attributes have all been set. You can give it a bit of added functionality by applying a callback to it. For example, to make sure that MySQL understands your application's ANSI-compliant SQL, set it up like so:</p>

<pre>  my $dbh = DBI-&gt;connect($dsn, $username, $auth, {
      Callbacks =&gt; {
          connected =&gt; sub {
              shift-&gt;do(q{
                  SET SESSION sql_mode='ansi,strict_trans_tables,no_auto_value_on_zero';
              });
              return;
          },
      }
  });
</pre>
<p>If you're using connect_cached(), use the &quot;connect_cached.connected&quot; callback, instead. This is because connected() is called for both new and reused database handles, but you want to execute a callback only the when a new database handle is returned. For example, to set the time zone on connection to a PostgreSQL database, try this:</p>

<pre>  my $cb = {
      'connect_cached.connected' =&gt; sub {
          shift-&gt;do('SET timezone = UTC');
      }
  };
  sub dbh {
      my $self = shift;
      DBI-&gt;connect_cached( $dsn, $username, $auth, { Callbacks =&gt; $cb });
  }
</pre>
<p>One significant limitation with callbacks is that there can only be one per method per handle. This means it's easy for one use of callbacks to interfere with, or typically simply overwrite, another use of callbacks. For this reason modules using callbacks should document the fact clearly so application authors can tell if use of callbacks by the module will clash with use of callbacks by the application.</p>
<p>You might be able to work around this issue by taking a copy of the original callback and calling it within your own. For example:</p>

<pre>  my $prev_cb = $h-&gt;{Callbacks}{method_name};
  $h-&gt;{Callbacks}{method_name} = sub {
    if ($prev_cb) {
        my @result = $prev_cb-&gt;(@_);
        return @result if not $_; # $prev_cb vetoed call
    }
    ... your callback logic here ...
  };
</pre>
<p><i>&quot;private_your_module_name_*&quot;</i><i></i></p>
<p>The DBI provides a way to store extra information in a DBI handle as &quot;private&quot; attributes. The DBI will allow you to store and retrieve any attribute which has a name starting with &quot;&quot;private_&quot;&quot;.</p>
<p>It is <i>strongly</i> recommended that you use just <i>one</i> private attribute (e.g., use a hash ref) <i>and</i> give it a long and unambiguous name that includes the module or application name that the attribute relates to (e.g., &quot;&quot;private_YourFullModuleName_thingy&quot;&quot;).</p>
<p>Because of the way the Perl tie mechanism works you cannot reliably use the &quot;||=&quot; operator directly to initialise the attribute, like this:</p>

<pre>  my $foo = $dbh-&gt;{private_yourmodname_foo} ||= { ... }; # WRONG
</pre>
<p>you should use a two step approach like this:</p>

<pre>  my $foo = $dbh-&gt;{private_yourmodname_foo};
  $foo ||= $dbh-&gt;{private_yourmodname_foo} = { ... };
</pre>
<p>This attribute is primarily of interest to people sub-classing DBI, or for applications to piggy-back extra information onto DBI handles.</p> <h2>DBI DATABASE HANDLE OBJECTS</h2>
<p>This section covers the methods and attributes associated with database handles.</p> <h3>Database Handle Methods</h3>
<p>The following methods are specified for DBI database handles:</p>
<p><i>&quot;clone&quot;</i><i></i></p>

<pre>  $new_dbh = $dbh-&gt;clone(\%attr);
</pre>
<p>The &quot;clone&quot; method duplicates the $dbh connection by connecting with the same parameters ($dsn, $user, $password) as originally used.</p>
<p>The attributes for the cloned connect are the same as those used for the <i>original</i> connect, with any other attributes in &quot;\%attr&quot; merged over them. Effectively the same as doing:</p>

<pre>  %attributes_used = ( %original_attributes, %attr );
</pre>
<p>If \%attr is not given then it defaults to a hash containing all the attributes in the attribute cache of $dbh excluding any non-code references, plus the main boolean attributes (RaiseError, PrintError, AutoCommit, etc.). <i>This behaviour is unreliable and so use of clone without</i> <i>an argument is deprecated and may cause a warning in a future release.</i></p>
<p>The clone method can be used even if the database handle is disconnected.</p>
<p>The &quot;clone&quot; method was added in DBI 1.33.</p>
<p><i>&quot;data_sources&quot;</i><i></i></p>

<pre>  @ary = $dbh-&gt;data_sources();
  @ary = $dbh-&gt;data_sources(\%attr);
</pre>
<p>Returns a list of data sources (databases) available via the $dbh driver's <b>data_sources()</b> method, plus any extra data sources that the driver can discover via the connected $dbh. Typically the extra data sources are other databases managed by the same server process that the $dbh is connected to.</p>
<p>Data sources are returned in a form suitable for passing to the &quot;connect&quot; method (that is, they will include the &quot;&quot;dbi:$driver:&quot;&quot; prefix).</p>
<p>The <b>data_sources()</b> method, for a $dbh, was added in DBI 1.38.</p>
<p><i>&quot;do&quot;</i><i></i></p>

<pre>  $rows = $dbh-&gt;do($statement)           or die $dbh-&gt;errstr;
  $rows = $dbh-&gt;do($statement, \%attr)   or die $dbh-&gt;errstr;
  $rows = $dbh-&gt;do($statement, \%attr, @bind_values) or die ...
</pre>
<p>Prepare and execute a single statement. Returns the number of rows affected or &quot;undef&quot; on error. A return value of -1 means the number of rows is not known, not applicable, or not available.</p>
<p>This method is typically most useful for <i>non</i>-&quot;SELECT&quot; statements that either cannot be prepared in advance (due to a limitation of the driver) or do not need to be executed repeatedly. It should not be used for &quot;SELECT&quot; statements because it does not return a statement handle (so you can't fetch any data).</p>
<p>The default &quot;do&quot; method is logically similar to:</p>

<pre>  sub do {
      my($dbh, $statement, $attr, @bind_values) = @_;
      my $sth = $dbh-&gt;prepare($statement, $attr) or return undef;
      $sth-&gt;execute(@bind_values) or return undef;
      my $rows = $sth-&gt;rows;
      ($rows == 0) ? &quot;0E0&quot; : $rows; # always return true if no error
  }
</pre>
<p>For example:</p>

<pre>  my $rows_deleted = $dbh-&gt;do(q{
      DELETE FROM table
      WHERE status = ?
  }, undef, 'DONE') or die $dbh-&gt;errstr;
</pre>
<p>Using placeholders and @bind_values with the &quot;do&quot; method can be useful because it avoids the need to correctly quote any variables in the $statement. But if you'll be executing the statement many times then it's more efficient to &quot;prepare&quot; it once and call &quot;execute&quot; many times instead.</p>
<p>The &quot;q{...}&quot; style quoting used in this example avoids clashing with quotes that may be used in the SQL statement. Use the double-quote-like &quot;qq{...}&quot; operator if you want to interpolate variables into the string. See &quot;Quote and Quote-like Operators&quot; in perlop for more details.</p>
<p>Note drivers are free to avoid the overhead of creating an DBI statement handle for <b>do()</b>, especially if there are no parameters. In this case error handlers, if invoked during <b>do()</b>, will be passed the database handle.</p>
<p><i>&quot;last_insert_id&quot;</i><i></i></p>

<pre>  $rv = $dbh-&gt;last_insert_id();
  $rv = $dbh-&gt;last_insert_id($catalog, $schema, $table, $field);
  $rv = $dbh-&gt;last_insert_id($catalog, $schema, $table, $field, \%attr);
</pre>
<p>Returns a value 'identifying' the row just inserted, if possible. Typically this would be a value assigned by the database server to a column with an <i>auto_increment</i> or <i>serial</i> type. Returns undef if the driver does not support the method or can't determine the value.</p>
<p>The $catalog, $schema, $table, and $field parameters may be required for some drivers (see below). If you don't know the parameter values and your driver does not need them, then use &quot;undef&quot; for each.</p>
<p>There are several caveats to be aware of with this method if you want to use it for portable applications:</p>
<p><b>*</b> For some drivers the value may only be available immediately after the insert statement has executed (e.g., mysql, Informix).</p>
<p><b>*</b> For some drivers the $catalog, $schema, $table, and $field parameters are required, for others they are ignored (e.g., mysql).</p>
<p><b>*</b> Drivers may return an indeterminate value if no insert has been performed yet.</p>
<p><b>*</b> For some drivers the value may only be available if placeholders have <i>not</i> been used (e.g., Sybase, MS SQL). In this case the value returned would be from the last non-placeholder insert statement.</p>
<p><b>*</b> Some drivers may need driver-specific hints about how to get the value. For example, being told the name of the database 'sequence' object that holds the value. Any such hints are passed as driver-specific attributes in the \%attr parameter.</p>
<p><b>*</b> If the underlying database offers nothing better, then some drivers may attempt to implement this method by executing &quot;&quot;select max($field) from $table&quot;&quot;. Drivers using any approach like this should issue a warning if &quot;AutoCommit&quot; is true because it is generally unsafe - another process may have modified the table between your insert and the select. For situations where you know it is safe, such as when you have locked the table, you can silence the warning by passing &quot;Warn&quot; =&gt; 0 in \%attr.</p>
<p><b>*</b> If no insert has been performed yet, or the last insert failed, then the value is implementation defined.</p>
<p>Given all the caveats above, it's clear that this method must be used with care.</p>
<p>The &quot;last_insert_id&quot; method was added in DBI 1.38.</p>
<p><i>&quot;selectrow_array&quot;</i><i></i></p>

<pre>  @row_ary = $dbh-&gt;selectrow_array($statement);
  @row_ary = $dbh-&gt;selectrow_array($statement, \%attr);
  @row_ary = $dbh-&gt;selectrow_array($statement, \%attr, @bind_values);
</pre>
<p>This utility method combines &quot;prepare&quot;, &quot;execute&quot; and &quot;fetchrow_array&quot; into a single call. If called in a list context, it returns the first row of data from the statement. The $statement parameter can be a previously prepared statement handle, in which case the &quot;prepare&quot; is skipped.</p>
<p>If any method fails, and &quot;RaiseError&quot; is not set, &quot;selectrow_array&quot; will return an empty list.</p>
<p>If called in a scalar context for a statement handle that has more than one column, it is undefined whether the driver will return the value of the first column or the last. So don't do that. Also, in a scalar context, an &quot;undef&quot; is returned if there are no more rows or if an error occurred. That &quot;undef&quot; can't be distinguished from an &quot;undef&quot; returned because the first field value was NULL. For these reasons you should exercise some caution if you use &quot;selectrow_array&quot; in a scalar context, or just don't do that.</p>
<p><i>&quot;selectrow_arrayref&quot;</i><i></i></p>

<pre>  $ary_ref = $dbh-&gt;selectrow_arrayref($statement);
  $ary_ref = $dbh-&gt;selectrow_arrayref($statement, \%attr);
  $ary_ref = $dbh-&gt;selectrow_arrayref($statement, \%attr, @bind_values);
</pre>
<p>This utility method combines &quot;prepare&quot;, &quot;execute&quot; and &quot;fetchrow_arrayref&quot; into a single call. It returns the first row of data from the statement. The $statement parameter can be a previously prepared statement handle, in which case the &quot;prepare&quot; is skipped.</p>
<p>If any method fails, and &quot;RaiseError&quot; is not set, &quot;selectrow_arrayref&quot; will return undef.</p>
<p><i>&quot;selectrow_hashref&quot;</i><i></i></p>

<pre>  $hash_ref = $dbh-&gt;selectrow_hashref($statement);
  $hash_ref = $dbh-&gt;selectrow_hashref($statement, \%attr);
  $hash_ref = $dbh-&gt;selectrow_hashref($statement, \%attr, @bind_values);
</pre>
<p>This utility method combines &quot;prepare&quot;, &quot;execute&quot; and &quot;fetchrow_hashref&quot; into a single call. It returns the first row of data from the statement. The $statement parameter can be a previously prepared statement handle, in which case the &quot;prepare&quot; is skipped.</p>
<p>If any method fails, and &quot;RaiseError&quot; is not set, &quot;selectrow_hashref&quot; will return undef.</p>
<p><i>&quot;selectall_arrayref&quot;</i><i></i></p>

<pre>  $ary_ref = $dbh-&gt;selectall_arrayref($statement);
  $ary_ref = $dbh-&gt;selectall_arrayref($statement, \%attr);
  $ary_ref = $dbh-&gt;selectall_arrayref($statement, \%attr, @bind_values);
</pre>
<p>This utility method combines &quot;prepare&quot;, &quot;execute&quot; and &quot;fetchall_arrayref&quot; into a single call. It returns a reference to an array containing a reference to an array (or hash, see below) for each row of data fetched.</p>
<p>The $statement parameter can be a previously prepared statement handle, in which case the &quot;prepare&quot; is skipped. This is recommended if the statement is going to be executed many times.</p>
<p>If &quot;RaiseError&quot; is not set and any method except &quot;fetchall_arrayref&quot; fails then &quot;selectall_arrayref&quot; will return &quot;undef&quot;; if &quot;fetchall_arrayref&quot; fails then it will return with whatever data has been fetched thus far. You should check &quot;$dbh-&gt;err&quot; afterwards (or use the &quot;RaiseError&quot; attribute) to discover if the data is complete or was truncated due to an error.</p>
<p>The &quot;fetchall_arrayref&quot; method called by &quot;selectall_arrayref&quot; supports a $max_rows parameter. You can specify a value for $max_rows by including a '&quot;MaxRows&quot;' attribute in \%attr. In which case <b>finish()</b> is called for you after <b>fetchall_arrayref()</b> returns.</p>
<p>The &quot;fetchall_arrayref&quot; method called by &quot;selectall_arrayref&quot; also supports a $slice parameter. You can specify a value for $slice by including a '&quot;Slice&quot;' or '&quot;Columns&quot;' attribute in \%attr. The only difference between the two is that if &quot;Slice&quot; is not defined and &quot;Columns&quot; is an array ref, then the array is assumed to contain column index values (which count from 1), rather than perl array index values. In which case the array is copied and each value decremented before passing to &quot;/fetchall_arrayref&quot;.</p>
<p>You may often want to fetch an array of rows where each row is stored as a hash. That can be done simply using:</p>

<pre>  my $emps = $dbh-&gt;selectall_arrayref(
      &quot;SELECT ename FROM emp ORDER BY ename&quot;,
      { Slice =&gt; {} }
  );
  foreach my $emp ( @$emps ) {
      print &quot;Employee: $emp-&gt;{ename}\n&quot;;
  }
</pre>
<p>Or, to fetch into an array instead of an array ref:</p>

<pre>  @result = @{ $dbh-&gt;selectall_arrayref($sql, { Slice =&gt; {} }) };
</pre>
<p>See &quot;fetchall_arrayref&quot; method for more details.</p>
<p><i>&quot;selectall_array&quot;</i><i></i></p>

<pre>  @ary = $dbh-&gt;selectall_array($statement);
  @ary = $dbh-&gt;selectall_array($statement, \%attr);
  @ary = $dbh-&gt;selectall_array($statement, \%attr, @bind_values);
</pre>
<p>This is a convenience wrapper around &quot;selectall_arrayref&quot; that returns the rows directly as a list, rather than a reference to an array of rows.</p>
<p>Note that if &quot;RaiseError&quot; is not set then you can't tell the difference between returning no rows and an error. Using RaiseError is best practice.</p>
<p>The &quot;selectall_array&quot; method was added in DBI 1.635.</p>
<p><i>&quot;selectall_hashref&quot;</i><i></i></p>

<pre>  $hash_ref = $dbh-&gt;selectall_hashref($statement, $key_field);
  $hash_ref = $dbh-&gt;selectall_hashref($statement, $key_field, \%attr);
  $hash_ref = $dbh-&gt;selectall_hashref($statement, $key_field, \%attr, @bind_values);
</pre>
<p>This utility method combines &quot;prepare&quot;, &quot;execute&quot; and &quot;fetchall_hashref&quot; into a single call. It returns a reference to a hash containing one entry, at most, for each row, as returned by <b>fetchall_hashref()</b>.</p>
<p>The $statement parameter can be a previously prepared statement handle, in which case the &quot;prepare&quot; is skipped. This is recommended if the statement is going to be executed many times.</p>
<p>The $key_field parameter defines which column, or columns, are used as keys in the returned hash. It can either be the name of a single field, or a reference to an array containing multiple field names. Using multiple names yields a tree of nested hashes.</p>
<p>If a row has the same key as an earlier row then it replaces the earlier row.</p>
<p>If any method except &quot;fetchall_hashref&quot; fails, and &quot;RaiseError&quot; is not set, &quot;selectall_hashref&quot; will return &quot;undef&quot;. If &quot;fetchall_hashref&quot; fails and &quot;RaiseError&quot; is not set, then it will return with whatever data it has fetched thus far. $DBI::err should be checked to catch that.</p>
<p>See <b>fetchall_hashref()</b> for more details.</p>
<p><i>&quot;selectcol_arrayref&quot;</i><i></i></p>

<pre>  $ary_ref = $dbh-&gt;selectcol_arrayref($statement);
  $ary_ref = $dbh-&gt;selectcol_arrayref($statement, \%attr);
  $ary_ref = $dbh-&gt;selectcol_arrayref($statement, \%attr, @bind_values);
</pre>
<p>This utility method combines &quot;prepare&quot;, &quot;execute&quot;, and fetching one column from all the rows, into a single call. It returns a reference to an array containing the values of the first column from each row.</p>
<p>The $statement parameter can be a previously prepared statement handle, in which case the &quot;prepare&quot; is skipped. This is recommended if the statement is going to be executed many times.</p>
<p>If any method except &quot;fetch&quot; fails, and &quot;RaiseError&quot; is not set, &quot;selectcol_arrayref&quot; will return &quot;undef&quot;. If &quot;fetch&quot; fails and &quot;RaiseError&quot; is not set, then it will return with whatever data it has fetched thus far. $DBI::err should be checked to catch that.</p>
<p>The &quot;selectcol_arrayref&quot; method defaults to pushing a single column value (the first) from each row into the result array. However, it can also push another column, or even multiple columns per row, into the result array. This behaviour can be specified via a '&quot;Columns&quot;' attribute which must be a ref to an array containing the column number or numbers to use. For example:</p>

<pre>  # get array of id and name pairs:
  my $ary_ref = $dbh-&gt;selectcol_arrayref(&quot;select id, name from table&quot;, { Columns=&gt;[1,2] });
  my %hash = @$ary_ref; # build hash from key-value pairs so $hash{$id} =&gt; name
</pre>
<p>You can specify a maximum number of rows to fetch by including a '&quot;MaxRows&quot;' attribute in \%attr.</p>
<p><i>&quot;prepare&quot;</i><i></i></p>

<pre>  $sth = $dbh-&gt;prepare($statement)          or die $dbh-&gt;errstr;
  $sth = $dbh-&gt;prepare($statement, \%attr)  or die $dbh-&gt;errstr;
</pre>
<p>Prepares a statement for later execution by the database engine and returns a reference to a statement handle object.</p>
<p>The returned statement handle can be used to get attributes of the statement and invoke the &quot;execute&quot; method. See &quot;Statement Handle Methods&quot;.</p>
<p>Drivers for engines without the concept of preparing a statement will typically just store the statement in the returned handle and process it when &quot;$sth-&gt;execute&quot; is called. Such drivers are unlikely to give much useful information about the statement, such as &quot;$sth-&gt;{NUM_OF_FIELDS}&quot;, until after &quot;$sth-&gt;execute&quot; has been called. Portable applications should take this into account.</p>
<p>In general, DBI drivers do not parse the contents of the statement (other than simply counting any Placeholders). The statement is passed directly to the database engine, sometimes known as pass-thru mode. This has advantages and disadvantages. On the plus side, you can access all the functionality of the engine being used. On the downside, you're limited if you're using a simple engine, and you need to take extra care if writing applications intended to be portable between engines.</p>
<p>Portable applications should not assume that a new statement can be prepared and/or executed while still fetching results from a previous statement.</p>
<p>Some command-line SQL tools use statement terminators, like a semicolon, to indicate the end of a statement. Such terminators should not normally be used with the DBI.</p>
<p><i>&quot;prepare_cached&quot;</i><i></i></p>

<pre>  $sth = $dbh-&gt;prepare_cached($statement)
  $sth = $dbh-&gt;prepare_cached($statement, \%attr)
  $sth = $dbh-&gt;prepare_cached($statement, \%attr, $if_active)
</pre>
<p>Like &quot;prepare&quot; except that the statement handle returned will be stored in a hash associated with the $dbh. If another call is made to &quot;prepare_cached&quot; with the same $statement and %attr parameter values, then the corresponding cached $sth will be returned without contacting the database server. Be sure to understand the cautions and caveats noted below.</p>
<p>The $if_active parameter lets you adjust the behaviour if an already cached statement handle is still Active. There are several alternatives:</p>
<dl> 
<dt><b>0</b>: A warning will be generated, and <b>finish()</b> will be called on the statement handle before it is returned. This is the default behaviour if $if_active is not passed.</dt> 
 
<dt><b>1</b>: <b>finish()</b> will be called on the statement handle, but the warning is suppressed.</dt> 
 
<dt><b>2</b>: Disables any checking.</dt> 
 
<dt><b>3</b>: The existing active statement handle will be removed from the cache and a new statement handle prepared and cached in its place. This is the safest option because it doesn't affect the state of the old handle, it just removes it from the cache. [Added in DBI 1.40]</dt> 

</dl>
<p>Here are some examples of &quot;prepare_cached&quot;:</p>

<pre>  sub insert_hash {
    my ($table, $field_values) = @_;
    # sort to keep field order, and thus sql, stable for prepare_cached
    my @fields = sort keys %$field_values;
    my @values = @{$field_values}{@fields};
    my $sql = sprintf &quot;insert into %s (%s) values (%s)&quot;,
        $table, join(&quot;,&quot;, @fields), join(&quot;,&quot;, (&quot;?&quot;)x@fields);
    my $sth = $dbh-&gt;prepare_cached($sql);
    return $sth-&gt;execute(@values);
  }
  sub search_hash {
    my ($table, $field_values) = @_;
    # sort to keep field order, and thus sql, stable for prepare_cached
    my @fields = sort keys %$field_values;
    my @values = @{$field_values}{@fields};
    my $qualifier = &quot;&quot;;
    $qualifier = &quot;where &quot;.join(&quot; and &quot;, map { &quot;$_=?&quot; } @fields) if @fields;
    $sth = $dbh-&gt;prepare_cached(&quot;SELECT * FROM $table $qualifier&quot;);
    return $dbh-&gt;selectall_arrayref($sth, {}, @values);
  }
</pre>
<p><i>Caveat emptor:</i> This caching can be useful in some applications, but it can also cause problems and should be used with care. Here is a contrived case where caching would cause a significant problem:</p>

<pre>  my $sth = $dbh-&gt;prepare_cached('SELECT * FROM foo WHERE bar=?');
  $sth-&gt;execute(...);
  while (my $data = $sth-&gt;fetchrow_hashref) {
    # later, in some other code called within the loop...
    my $sth2 = $dbh-&gt;prepare_cached('SELECT * FROM foo WHERE bar=?');
    $sth2-&gt;execute(...);
    while (my $data2 = $sth2-&gt;fetchrow_arrayref) {
      do_stuff(...);
    }
  }
</pre>
<p>In this example, since both handles are preparing the exact same statement, $sth2 will not be its own statement handle, but a duplicate of $sth returned from the cache. The results will certainly not be what you expect. Typically the inner fetch loop will work normally, fetching all the records and terminating when there are no more, but now that $sth is the same as $sth2 the outer fetch loop will also terminate.</p>
<p>You'll know if you run into this problem because <b>prepare_cached()</b> will generate a warning by default (when $if_active is false).</p>
<p>The cache used by <b>prepare_cached()</b> is keyed by both the statement and any attributes so you can also avoid this issue by doing something like:</p>

<pre>  $sth = $dbh-&gt;prepare_cached(&quot;...&quot;, { dbi_dummy =&gt; __FILE__.__LINE__ });
</pre>
<p>which will ensure that prepare_cached only returns statements cached by that line of code in that source file.</p>
<p>Also, to ensure the attributes passed are always the same, avoid passing references inline. For example, the Slice attribute is specified as a reference. Be sure to declare it external to the call to <b>prepare_cached()</b>, such that a new hash reference is not created on every call. See &quot;connect_cached&quot; for more details and examples.</p>
<p>If you'd like the cache to managed intelligently, you can tie the hashref returned by &quot;CachedKids&quot; to an appropriate caching module, such as Tie::Cache::LRU:</p>

<pre>  my $cache;
  tie %$cache, 'Tie::Cache::LRU', 500;
  $dbh-&gt;{CachedKids} = $cache;
</pre>
<p><i>&quot;commit&quot;</i><i></i></p>

<pre>  $rc  = $dbh-&gt;commit     or die $dbh-&gt;errstr;
</pre>
<p>Commit (make permanent) the most recent series of database changes if the database supports transactions and AutoCommit is off.</p>
<p>If &quot;AutoCommit&quot; is on, then calling &quot;commit&quot; will issue a &quot;commit ineffective with AutoCommit&quot; warning.</p>
<p>See also &quot;Transactions&quot; in the &quot;FURTHER INFORMATION&quot; section below.</p>
<p><i>&quot;rollback&quot;</i><i></i></p>

<pre>  $rc  = $dbh-&gt;rollback   or die $dbh-&gt;errstr;
</pre>
<p>Rollback (undo) the most recent series of uncommitted database changes if the database supports transactions and AutoCommit is off.</p>
<p>If &quot;AutoCommit&quot; is on, then calling &quot;rollback&quot; will issue a &quot;rollback ineffective with AutoCommit&quot; warning.</p>
<p>See also &quot;Transactions&quot; in the &quot;FURTHER INFORMATION&quot; section below.</p>
<p><i>&quot;begin_work&quot;</i><i></i></p>

<pre>  $rc  = $dbh-&gt;begin_work   or die $dbh-&gt;errstr;
</pre>
<p>Enable transactions (by turning &quot;AutoCommit&quot; off) until the next call to &quot;commit&quot; or &quot;rollback&quot;. After the next &quot;commit&quot; or &quot;rollback&quot;, &quot;AutoCommit&quot; will automatically be turned on again.</p>
<p>If &quot;AutoCommit&quot; is already off when &quot;begin_work&quot; is called then it does nothing except return an error. If the driver does not support transactions then when &quot;begin_work&quot; attempts to set &quot;AutoCommit&quot; off the driver will trigger a fatal error.</p>
<p>See also &quot;Transactions&quot; in the &quot;FURTHER INFORMATION&quot; section below.</p>
<p><i>&quot;disconnect&quot;</i><i></i></p>

<pre>  $rc = $dbh-&gt;disconnect  or warn $dbh-&gt;errstr;
</pre>
<p>Disconnects the database from the database handle. &quot;disconnect&quot; is typically only used before exiting the program. The handle is of little use after disconnecting.</p>
<p>The transaction behaviour of the &quot;disconnect&quot; method is, sadly, undefined. Some database systems (such as Oracle and Ingres) will automatically commit any outstanding changes, but others (such as Informix) will rollback any outstanding changes. Applications not using &quot;AutoCommit&quot; should explicitly call &quot;commit&quot; or &quot;rollback&quot; before calling &quot;disconnect&quot;.</p>
<p>The database is automatically disconnected by the &quot;DESTROY&quot; method if still connected when there are no longer any references to the handle. The &quot;DESTROY&quot; method for each driver should implicitly call &quot;rollback&quot; to undo any uncommitted changes. This is vital behaviour to ensure that incomplete transactions don't get committed simply because Perl calls &quot;DESTROY&quot; on every object before exiting. Also, do not rely on the order of object destruction during &quot;global destruction&quot;, as it is undefined.</p>
<p>Generally, if you want your changes to be committed or rolled back when you disconnect, then you should explicitly call &quot;commit&quot; or &quot;rollback&quot; before disconnecting.</p>
<p>If you disconnect from a database while you still have active statement handles (e.g., SELECT statement handles that may have more data to fetch), you will get a warning. The warning may indicate that a fetch loop terminated early, perhaps due to an uncaught error. To avoid the warning call the &quot;finish&quot; method on the active handles.</p>
<p><i>&quot;ping&quot;</i><i></i></p>

<pre>  $rc = $dbh-&gt;ping;
</pre>
<p>Attempts to determine, in a reasonably efficient way, if the database server is still running and the connection to it is still working. Individual drivers should implement this function in the most suitable manner for their database engine.</p>
<p>The current <i>default</i> implementation always returns true without actually doing anything. Actually, it returns &quot;&quot;0 but true&quot;&quot; which is true but zero. That way you can tell if the return value is genuine or just the default. Drivers should override this method with one that does the right thing for their type of database.</p>
<p>Few applications would have direct use for this method. See the specialized Apache::DBI module for one example usage.</p>
<p><i>&quot;get_info&quot;</i><i></i></p>

<pre>  $value = $dbh-&gt;get_info( $info_type );
</pre>
<p>Returns information about the implementation, i.e. driver and data source capabilities, restrictions etc. It returns &quot;undef&quot; for unknown or unimplemented information types. For example:</p>

<pre>  $database_version  = $dbh-&gt;get_info(  18 ); # SQL_DBMS_VER
  $max_select_tables = $dbh-&gt;get_info( 106 ); # SQL_MAXIMUM_TABLES_IN_SELECT
</pre>
<p>See &quot;Standards Reference Information&quot; for more detailed information about the information types and their meanings and possible return values.</p>
<p>The DBI::Const::GetInfoType module exports a %GetInfoType hash that can be used to map info type names to numbers. For example:</p>

<pre>  $database_version = $dbh-&gt;get_info( $GetInfoType{SQL_DBMS_VER} );
</pre>
<p>The names are a merging of the ANSI and ODBC standards (which differ in some cases). See DBI::Const::GetInfoType for more details.</p>
<p>Because some DBI methods make use of <b>get_info()</b>, drivers are strongly encouraged to support <i>at least</i> the following very minimal set of information types to ensure the DBI itself works properly:</p>

<pre> Type  Name                        Example A     Example B
 ----  --------------------------  ------------  ----------------
   17  SQL_DBMS_NAME               'ACCESS'      'Oracle'
   18  SQL_DBMS_VER                '03.50.0000'  '08.01.0721 ...'
   29  SQL_IDENTIFIER_QUOTE_CHAR   '`'           '&quot;'
   41  SQL_CATALOG_NAME_SEPARATOR  '.'           '@'
  114  SQL_CATALOG_LOCATION        1             2
</pre>
<p>Values from 9000 to 9999 for get_info are officially reserved for use by Perl DBI. Values in that range which have been assigned a meaning are defined here:</p>
<p>9000: true if a backslash character (&quot;\&quot;) before placeholder-like text (e.g. &quot;?&quot;, &quot;:foo&quot;) will prevent it being treated as a placeholder by the driver. The backslash will be removed before the text is passed to the backend.</p>
<p><i>&quot;table_info&quot;</i><i></i></p>

<pre>  $sth = $dbh-&gt;table_info( $catalog, $schema, $table, $type );
  $sth = $dbh-&gt;table_info( $catalog, $schema, $table, $type, \%attr );
  # then $sth-&gt;fetchall_arrayref or $sth-&gt;fetchall_hashref etc
</pre>
<p>Returns an active statement handle that can be used to fetch information about tables and views that exist in the database.</p>
<p>The arguments $catalog, $schema and $table may accept search patterns according to the database/driver, for example: $table = '%FOO%'; Remember that the underscore character ('&quot;_&quot;') is a search pattern that means match any character, so 'FOO_%' is the same as 'FOO%' and 'FOO_BAR%' will match names like 'FOO1BAR'.</p>
<p>The value of $type is a comma-separated list of one or more types of tables to be returned in the result set. Each value may optionally be quoted, e.g.:</p>

<pre>  $type = &quot;TABLE&quot;;
  $type = &quot;'TABLE','VIEW'&quot;;
</pre>
<p>In addition the following special cases may also be supported by some drivers:</p>
<ul> <li>If the value of $catalog is '%' and $schema and $table name are empty strings, the result set contains a list of catalog names. For example:  <pre>  $sth = $dbh-&gt;table_info('%', '', '');
    </pre> </li> <li>If the value of $schema is '%' and $catalog and $table are empty strings, the result set contains a list of schema names.</li> <li>If the value of $type is '%' and $catalog, $schema, and $table are all empty strings, the result set contains a list of table types.</li>
</ul>
<p>If your driver doesn't support one or more of the selection filter parameters then you may get back more than you asked for and can do the filtering yourself.</p>
<p>This method can be expensive, and can return a large amount of data. (For example, small Oracle installation returns over 2000 rows.) So it's a good idea to use the filters to limit the data as much as possible.</p>
<p>The statement handle returned has at least the following fields in the order show below. Other fields, after these, may also be present.</p>
<p><b>TABLE_CAT</b>: Table catalog identifier. This field is NULL (&quot;undef&quot;) if not applicable to the data source, which is usually the case. This field is empty if not applicable to the table.</p>
<p><b>TABLE_SCHEM</b>: The name of the schema containing the TABLE_NAME value. This field is NULL (&quot;undef&quot;) if not applicable to data source, and empty if not applicable to the table.</p>
<p><b>TABLE_NAME</b>: Name of the table (or view, synonym, etc).</p>
<p><b>TABLE_TYPE</b>: One of the following: &quot;TABLE&quot;, &quot;VIEW&quot;, &quot;SYSTEM TABLE&quot;, &quot;GLOBAL TEMPORARY&quot;, &quot;LOCAL TEMPORARY&quot;, &quot;ALIAS&quot;, &quot;SYNONYM&quot; or a type identifier that is specific to the data source.</p>
<p><b>REMARKS</b>: A description of the table. May be NULL (&quot;undef&quot;).</p>
<p>Note that &quot;table_info&quot; might not return records for all tables. Applications can use any valid table regardless of whether it's returned by &quot;table_info&quot;.</p>
<p>See also &quot;tables&quot;, &quot;Catalog Methods&quot; and &quot;Standards Reference Information&quot;.</p>
<p><i>&quot;column_info&quot;</i><i></i></p>

<pre>  $sth = $dbh-&gt;column_info( $catalog, $schema, $table, $column );
  # then $sth-&gt;fetchall_arrayref or $sth-&gt;fetchall_hashref etc
</pre>
<p>Returns an active statement handle that can be used to fetch information about columns in specified tables.</p>
<p>The arguments $schema, $table and $column may accept search patterns according to the database/driver, for example: $table = '%FOO%';</p>
<p>Note: The support for the selection criteria is driver specific. If the driver doesn't support one or more of them then you may get back more than you asked for and can do the filtering yourself.</p>
<p>Note: If your driver does not support column_info an undef is returned. This is distinct from asking for something which does not exist in a driver which supports column_info as a valid statement handle to an empty result-set will be returned in this case.</p>
<p>If the arguments don't match any tables then you'll still get a statement handle, it'll just return no rows.</p>
<p>The statement handle returned has at least the following fields in the order shown below. Other fields, after these, may also be present.</p>
<p><b>TABLE_CAT</b>: The catalog identifier. This field is NULL (&quot;undef&quot;) if not applicable to the data source, which is often the case. This field is empty if not applicable to the table.</p>
<p><b>TABLE_SCHEM</b>: The schema identifier. This field is NULL (&quot;undef&quot;) if not applicable to the data source, and empty if not applicable to the table.</p>
<p><b>TABLE_NAME</b>: The table identifier. Note: A driver may provide column metadata not only for base tables, but also for derived objects like SYNONYMS etc.</p>
<p><b>COLUMN_NAME</b>: The column identifier.</p>
<p><b>DATA_TYPE</b>: The concise data type code.</p>
<p><b>TYPE_NAME</b>: A data source dependent data type name.</p>
<p><b>COLUMN_SIZE</b>: The column size. This is the maximum length in characters for character data types, the number of digits or bits for numeric data types or the length in the representation of temporal types. See the relevant specifications for detailed information.</p>
<p><b>BUFFER_LENGTH</b>: The length in bytes of transferred data.</p>
<p><b>DECIMAL_DIGITS</b>: The total number of significant digits to the right of the decimal point.</p>
<p><b>NUM_PREC_RADIX</b>: The radix for numeric precision. The value is 10 or 2 for numeric data types and NULL (&quot;undef&quot;) if not applicable.</p>
<p><b>NULLABLE</b>: Indicates if a column can accept NULLs. The following values are defined:</p>

<pre>  SQL_NO_NULLS          0
  SQL_NULLABLE          1
  SQL_NULLABLE_UNKNOWN  2
</pre>
<p><b>REMARKS</b>: A description of the column.</p>
<p><b>COLUMN_DEF</b>: The default value of the column, in a format that can be used directly in an SQL statement.</p>
<p>Note that this may be an expression and not simply the text used for the default value in the original CREATE TABLE statement. For example, given:</p>

<pre>    col1 char(30) default current_user    -- a 'function'
    col2 char(30) default 'string'        -- a string literal
</pre>
<p>where &quot;current_user&quot; is the name of a function, the corresponding &quot;COLUMN_DEF&quot; values would be:</p>

<pre>    Database        col1                     col2
    --------        ----                     ----
    Oracle:         current_user             'string'
    Postgres:       &quot;current_user&quot;()         'string'::text
    MS SQL:         (user_name())            ('string')
</pre>
<p><b>SQL_DATA_TYPE</b>: The SQL data type.</p>
<p><b>SQL_DATETIME_SUB</b>: The subtype code for datetime and interval data types.</p>
<p><b>CHAR_OCTET_LENGTH</b>: The maximum length in bytes of a character or binary data type column.</p>
<p><b>ORDINAL_POSITION</b>: The column sequence number (starting with 1).</p>
<p><b>IS_NULLABLE</b>: Indicates if the column can accept NULLs. Possible values are: 'NO', 'YES' and ''.</p>
<p>SQL/CLI defines the following additional columns:</p>

<pre>  CHAR_SET_CAT
  CHAR_SET_SCHEM
  CHAR_SET_NAME
  COLLATION_CAT
  COLLATION_SCHEM
  COLLATION_NAME
  UDT_CAT
  UDT_SCHEM
  UDT_NAME
  DOMAIN_CAT
  DOMAIN_SCHEM
  DOMAIN_NAME
  SCOPE_CAT
  SCOPE_SCHEM
  SCOPE_NAME
  MAX_CARDINALITY
  DTD_IDENTIFIER
  IS_SELF_REF
</pre>
<p>Drivers capable of supplying any of those values should do so in the corresponding column and supply undef values for the others.</p>
<p>Drivers wishing to provide extra database/driver specific information should do so in extra columns beyond all those listed above, and use lowercase field names with the driver-specific prefix (i.e., 'ora_...'). Applications accessing such fields should do so by name and not by column number.</p>
<p>The result set is ordered by TABLE_CAT, TABLE_SCHEM, TABLE_NAME and ORDINAL_POSITION.</p>
<p>Note: There is some overlap with statement handle attributes (in perl) and SQLDescribeCol (in ODBC). However, SQLColumns provides more metadata.</p>
<p>See also &quot;Catalog Methods&quot; and &quot;Standards Reference Information&quot;.</p>
<p><i>&quot;primary_key_info&quot;</i><i></i></p>

<pre>  $sth = $dbh-&gt;primary_key_info( $catalog, $schema, $table );
  # then $sth-&gt;fetchall_arrayref or $sth-&gt;fetchall_hashref etc
</pre>
<p>Returns an active statement handle that can be used to fetch information about columns that make up the primary key for a table. The arguments don't accept search patterns (unlike <b>table_info()</b>).</p>
<p>The statement handle will return one row per column, ordered by TABLE_CAT, TABLE_SCHEM, TABLE_NAME, and KEY_SEQ. If there is no primary key then the statement handle will fetch no rows.</p>
<p>Note: The support for the selection criteria, such as $catalog, is driver specific. If the driver doesn't support catalogs and/or schemas, it may ignore these criteria.</p>
<p>The statement handle returned has at least the following fields in the order shown below. Other fields, after these, may also be present.</p>
<p><b>TABLE_CAT</b>: The catalog identifier. This field is NULL (&quot;undef&quot;) if not applicable to the data source, which is often the case. This field is empty if not applicable to the table.</p>
<p><b>TABLE_SCHEM</b>: The schema identifier. This field is NULL (&quot;undef&quot;) if not applicable to the data source, and empty if not applicable to the table.</p>
<p><b>TABLE_NAME</b>: The table identifier.</p>
<p><b>COLUMN_NAME</b>: The column identifier.</p>
<p><b>KEY_SEQ</b>: The column sequence number (starting with 1). Note: This field is named <b>ORDINAL_POSITION</b> in SQL/CLI.</p>
<p><b>PK_NAME</b>: The primary key constraint identifier. This field is NULL (&quot;undef&quot;) if not applicable to the data source.</p>
<p>See also &quot;Catalog Methods&quot; and &quot;Standards Reference Information&quot;.</p>
<p><i>&quot;primary_key&quot;</i><i></i></p>

<pre>  @key_column_names = $dbh-&gt;primary_key( $catalog, $schema, $table );
</pre>
<p>Simple interface to the <b>primary_key_info()</b> method. Returns a list of the column names that comprise the primary key of the specified table. The list is in primary key column sequence order. If there is no primary key then an empty list is returned.</p>
<p><i>&quot;foreign_key_info&quot;</i><i></i></p>

<pre>  $sth = $dbh-&gt;foreign_key_info( $pk_catalog, $pk_schema, $pk_table
                               , $fk_catalog, $fk_schema, $fk_table );
  $sth = $dbh-&gt;foreign_key_info( $pk_catalog, $pk_schema, $pk_table
                               , $fk_catalog, $fk_schema, $fk_table
                               , \%attr );
  # then $sth-&gt;fetchall_arrayref or $sth-&gt;fetchall_hashref etc
</pre>
<p>Returns an active statement handle that can be used to fetch information about foreign keys in and/or referencing the specified table(s). The arguments don't accept search patterns (unlike <b>table_info()</b>).</p>
<p>$pk_catalog, $pk_schema, $pk_table identify the primary (unique) key table (<b>PKT</b>).</p>
<p>$fk_catalog, $fk_schema, $fk_table identify the foreign key table (<b>FKT</b>).</p>
<p>If both <b>PKT</b> and <b>FKT</b> are given, the function returns the foreign key, if any, in table <b>FKT</b> that refers to the primary (unique) key of table <b>PKT</b>. (Note: In SQL/CLI, the result is implementation-defined.)</p>
<p>If only <b>PKT</b> is given, then the result set contains the primary key of that table and all foreign keys that refer to it.</p>
<p>If only <b>FKT</b> is given, then the result set contains all foreign keys in that table and the primary keys to which they refer. (Note: In SQL/CLI, the result includes unique keys too.)</p>
<p>For example:</p>

<pre>  $sth = $dbh-&gt;foreign_key_info( undef, $user, 'master');
  $sth = $dbh-&gt;foreign_key_info( undef, undef,   undef , undef, $user, 'detail');
  $sth = $dbh-&gt;foreign_key_info( undef, $user, 'master', undef, $user, 'detail');
  # then $sth-&gt;fetchall_arrayref or $sth-&gt;fetchall_hashref etc
</pre>
<p>Note: The support for the selection criteria, such as $catalog, is driver specific. If the driver doesn't support catalogs and/or schemas, it may ignore these criteria.</p>
<p>The statement handle returned has the following fields in the order shown below. Because ODBC never includes unique keys, they define different columns in the result set than SQL/CLI. SQL/CLI column names are shown in parentheses.</p>
<p><b>PKTABLE_CAT ( UK_TABLE_CAT )</b>: The primary (unique) key table catalog identifier. This field is NULL (&quot;undef&quot;) if not applicable to the data source, which is often the case. This field is empty if not applicable to the table.</p>
<p><b>PKTABLE_SCHEM ( UK_TABLE_SCHEM )</b>: The primary (unique) key table schema identifier. This field is NULL (&quot;undef&quot;) if not applicable to the data source, and empty if not applicable to the table.</p>
<p><b>PKTABLE_NAME ( UK_TABLE_NAME )</b>: The primary (unique) key table identifier.</p>
<p><b>PKCOLUMN_NAME (UK_COLUMN_NAME )</b>: The primary (unique) key column identifier.</p>
<p><b>FKTABLE_CAT ( FK_TABLE_CAT )</b>: The foreign key table catalog identifier. This field is NULL (&quot;undef&quot;) if not applicable to the data source, which is often the case. This field is empty if not applicable to the table.</p>
<p><b>FKTABLE_SCHEM ( FK_TABLE_SCHEM )</b>: The foreign key table schema identifier. This field is NULL (&quot;undef&quot;) if not applicable to the data source, and empty if not applicable to the table.</p>
<p><b>FKTABLE_NAME ( FK_TABLE_NAME )</b>: The foreign key table identifier.</p>
<p><b>FKCOLUMN_NAME ( FK_COLUMN_NAME )</b>: The foreign key column identifier.</p>
<p><b>KEY_SEQ ( ORDINAL_POSITION )</b>: The column sequence number (starting with 1).</p>
<p><b>UPDATE_RULE ( UPDATE_RULE )</b>: The referential action for the UPDATE rule. The following codes are defined:</p>

<pre>  CASCADE              0
  RESTRICT             1
  SET NULL             2
  NO ACTION            3
  SET DEFAULT          4
</pre>
<p><b>DELETE_RULE ( DELETE_RULE )</b>: The referential action for the DELETE rule. The codes are the same as for UPDATE_RULE.</p>
<p><b>FK_NAME ( FK_NAME )</b>: The foreign key name.</p>
<p><b>PK_NAME ( UK_NAME )</b>: The primary (unique) key name.</p>
<p><b>DEFERRABILITY ( DEFERABILITY )</b>: The deferrability of the foreign key constraint. The following codes are defined:</p>

<pre>  INITIALLY DEFERRED   5
  INITIALLY IMMEDIATE  6
  NOT DEFERRABLE       7
</pre>
<p><b> ( UNIQUE_OR_PRIMARY )</b>: This column is necessary if a driver includes all candidate (i.e. primary and alternate) keys in the result set (as specified by SQL/CLI). The value of this column is UNIQUE if the foreign key references an alternate key and PRIMARY if the foreign key references a primary key, or it may be undefined if the driver doesn't have access to the information.</p>
<p>See also &quot;Catalog Methods&quot; and &quot;Standards Reference Information&quot;.</p>
<p><i>&quot;statistics_info&quot;</i><i></i></p>

<pre>  $sth = $dbh-&gt;statistics_info( $catalog, $schema, $table, $unique_only, $quick );
  # then $sth-&gt;fetchall_arrayref or $sth-&gt;fetchall_hashref etc
</pre>
<p>Returns an active statement handle that can be used to fetch statistical information about a table and its indexes.</p>
<p>The arguments don't accept search patterns (unlike &quot;table_info&quot;).</p>
<p>If the boolean argument $unique_only is true, only UNIQUE indexes will be returned in the result set, otherwise all indexes will be returned.</p>
<p>If the boolean argument $quick is set, the actual statistical information columns (CARDINALITY and PAGES) will only be returned if they are readily available from the server, and might not be current. Some databases may return stale statistics or no statistics at all with this flag set.</p>
<p>The statement handle will return at most one row per column name per index, plus at most one row for the entire table itself, ordered by NON_UNIQUE, TYPE, INDEX_QUALIFIER, INDEX_NAME, and ORDINAL_POSITION.</p>
<p>Note: The support for the selection criteria, such as $catalog, is driver specific. If the driver doesn't support catalogs and/or schemas, it may ignore these criteria.</p>
<p>The statement handle returned has at least the following fields in the order shown below. Other fields, after these, may also be present.</p>
<p><b>TABLE_CAT</b>: The catalog identifier. This field is NULL (&quot;undef&quot;) if not applicable to the data source, which is often the case. This field is empty if not applicable to the table.</p>
<p><b>TABLE_SCHEM</b>: The schema identifier. This field is NULL (&quot;undef&quot;) if not applicable to the data source, and empty if not applicable to the table.</p>
<p><b>TABLE_NAME</b>: The table identifier.</p>
<p><b>NON_UNIQUE</b>: Unique index indicator. Returns 0 for unique indexes, 1 for non-unique indexes</p>
<p><b>INDEX_QUALIFIER</b>: Index qualifier identifier. The identifier that is used to qualify the index name when doing a &quot;DROP INDEX&quot;; NULL (&quot;undef&quot;) is returned if an index qualifier is not supported by the data source. If a non-NULL (defined) value is returned in this column, it must be used to qualify the index name on a &quot;DROP INDEX&quot; statement; otherwise, the TABLE_SCHEM should be used to qualify the index name.</p>
<p><b>INDEX_NAME</b>: The index identifier.</p>
<p><b>TYPE</b>: The type of information being returned. Can be any of the following values: 'table', 'btree', 'clustered', 'content', 'hashed', or 'other'.</p>
<p>In the case that this field is 'table', all fields other than TABLE_CAT, TABLE_SCHEM, TABLE_NAME, TYPE, CARDINALITY, and PAGES will be NULL (&quot;undef&quot;).</p>
<p><b>ORDINAL_POSITION</b>: Column sequence number (starting with 1).</p>
<p><b>COLUMN_NAME</b>: The column identifier.</p>
<p><b>ASC_OR_DESC</b>: Column sort sequence. &quot;A&quot; for Ascending, &quot;D&quot; for Descending, or NULL (&quot;undef&quot;) if not supported for this index.</p>
<p><b>CARDINALITY</b>: Cardinality of the table or index. For indexes, this is the number of unique values in the index. For tables, this is the number of rows in the table. If not supported, the value will be NULL (&quot;undef&quot;).</p>
<p><b>PAGES</b>: Number of storage pages used by this table or index. If not supported, the value will be NULL (&quot;undef&quot;).</p>
<p><b>FILTER_CONDITION</b>: The index filter condition as a string. If the index is not a filtered index, or it cannot be determined whether the index is a filtered index, this value is NULL (&quot;undef&quot;). If the index is a filtered index, but the filter condition cannot be determined, this value is the empty string ''. Otherwise it will be the literal filter condition as a string, such as &quot;SALARY &lt;= 4500&quot;.</p>
<p>See also &quot;Catalog Methods&quot; and &quot;Standards Reference Information&quot;.</p>
<p><i>&quot;tables&quot;</i><i></i></p>

<pre>  @names = $dbh-&gt;tables( $catalog, $schema, $table, $type );
  @names = $dbh-&gt;tables;        # deprecated
</pre>
<p>Simple interface to <b>table_info()</b>. Returns a list of matching table names, possibly including a catalog/schema prefix.</p>
<p>See &quot;table_info&quot; for a description of the parameters.</p>
<p>If &quot;$dbh-&gt;get_info(29)&quot; returns true (29 is SQL_IDENTIFIER_QUOTE_CHAR) then the table names are constructed and quoted by &quot;quote_identifier&quot; to ensure they are usable even if they contain whitespace or reserved words etc. This means that the table names returned will include quote characters.</p>
<p><i>&quot;type_info_all&quot;</i><i></i></p>

<pre>  $type_info_all = $dbh-&gt;type_info_all;
</pre>
<p>Returns a reference to an array which holds information about each data type variant supported by the database and driver. The array and its contents should be treated as read-only.</p>
<p>The first item is a reference to an 'index' hash of &quot;Name =&quot;&gt; &quot;Index&quot; pairs. The items following that are references to arrays, one per supported data type variant. The leading index hash defines the names and order of the fields within the arrays that follow it. For example:</p>

<pre>  $type_info_all = [
    {   TYPE_NAME         =&gt; 0,
        DATA_TYPE         =&gt; 1,
        COLUMN_SIZE       =&gt; 2,     # was PRECISION originally
        LITERAL_PREFIX    =&gt; 3,
        LITERAL_SUFFIX    =&gt; 4,
        CREATE_PARAMS     =&gt; 5,
        NULLABLE          =&gt; 6,
        CASE_SENSITIVE    =&gt; 7,
        SEARCHABLE        =&gt; 8,
        UNSIGNED_ATTRIBUTE=&gt; 9,
        FIXED_PREC_SCALE  =&gt; 10,    # was MONEY originally
        AUTO_UNIQUE_VALUE =&gt; 11,    # was AUTO_INCREMENT originally
        LOCAL_TYPE_NAME   =&gt; 12,
        MINIMUM_SCALE     =&gt; 13,
        MAXIMUM_SCALE     =&gt; 14,
        SQL_DATA_TYPE     =&gt; 15,
        SQL_DATETIME_SUB  =&gt; 16,
        NUM_PREC_RADIX    =&gt; 17,
        INTERVAL_PRECISION=&gt; 18,
    },
    [ 'VARCHAR', SQL_VARCHAR,
        undef, &quot;'&quot;,&quot;'&quot;, undef,0, 1,1,0,0,0,undef,1,255, undef
    ],
    [ 'INTEGER', SQL_INTEGER,
        undef,  &quot;&quot;, &quot;&quot;, undef,0, 0,1,0,0,0,undef,0,  0, 10
    ],
  ];
</pre>
<p>More than one row may have the same value in the &quot;DATA_TYPE&quot; field if there are different ways to spell the type name and/or there are variants of the type with different attributes (e.g., with and without &quot;AUTO_UNIQUE_VALUE&quot; set, with and without &quot;UNSIGNED_ATTRIBUTE&quot;, etc).</p>
<p>The rows are ordered by &quot;DATA_TYPE&quot; first and then by how closely each type maps to the corresponding ODBC SQL data type, closest first.</p>
<p>The meaning of the fields is described in the documentation for the &quot;type_info&quot; method.</p>
<p>An 'index' hash is provided so you don't need to rely on index values defined above. However, using DBD::ODBC with some old ODBC drivers may return older names, shown as comments in the example above. Another issue with the index hash is that the lettercase of the keys is not defined. It is usually uppercase, as show here, but drivers may return names with any lettercase.</p>
<p>Drivers are also free to return extra driver-specific columns of information - though it's recommended that they start at column index 50 to leave room for expansion of the DBI/ODBC specification.</p>
<p>The <b>type_info_all()</b> method is not normally used directly. The &quot;type_info&quot; method provides a more usable and useful interface to the data.</p>
<p><i>&quot;type_info&quot;</i><i></i></p>

<pre>  @type_info = $dbh-&gt;type_info($data_type);
</pre>
<p>Returns a list of hash references holding information about one or more variants of $data_type. The list is ordered by &quot;DATA_TYPE&quot; first and then by how closely each type maps to the corresponding ODBC SQL data type, closest first. If called in a scalar context then only the first (best) element is returned.</p>
<p>If $data_type is undefined or &quot;SQL_ALL_TYPES&quot;, then the list will contain hashes for all data type variants supported by the database and driver.</p>
<p>If $data_type is an array reference then &quot;type_info&quot; returns the information for the <i>first</i> type in the array that has any matches.</p>
<p>The keys of the hash follow the same letter case conventions as the rest of the DBI (see &quot;Naming Conventions and Name Space&quot;). The following uppercase items should always exist, though may be undef:</p>
<dl> 
<dt>TYPE_NAME (string)</dt> 
<dd>Data type name for use in CREATE TABLE statements etc.</dd> 
<dt>DATA_TYPE (integer)</dt> 
<dd>SQL data type number.</dd> 
<dt>COLUMN_SIZE (integer)</dt> 
<dd>For numeric types, this is either the total number of digits (if the NUM_PREC_RADIX value is 10) or the total number of bits allowed in the column (if NUM_PREC_RADIX is 2). <p>For string types, this is the maximum size of the string in characters.</p> <p>For date and interval types, this is the maximum number of characters needed to display the value.</p> </dd> 
<dt>LITERAL_PREFIX (string)</dt> 
<dd>Characters used to prefix a literal. A typical prefix is &quot;&quot;'&quot;&quot; for characters, or possibly &quot;&quot;0x&quot;&quot; for binary values passed as hexadecimal. NULL (&quot;undef&quot;) is returned for data types for which this is not applicable.</dd> 
<dt>LITERAL_SUFFIX (string)</dt> 
<dd>Characters used to suffix a literal. Typically &quot;&quot;'&quot;&quot; for characters. NULL (&quot;undef&quot;) is returned for data types where this is not applicable.</dd> 
<dt>CREATE_PARAMS (string)</dt> 
<dd>Parameter names for data type definition. For example, &quot;CREATE_PARAMS&quot; for a &quot;DECIMAL&quot; would be &quot;&quot;precision,scale&quot;&quot; if the DECIMAL type should be declared as &quot;DECIMAL(&quot;<i>precision,scale</i>&quot;)&quot; where <i>precision</i> and <i>scale</i> are integer values. For a &quot;VARCHAR&quot; it would be &quot;&quot;max length&quot;&quot;. NULL (&quot;undef&quot;) is returned for data types for which this is not applicable.</dd> 
<dt>NULLABLE (integer)</dt> 
<dd>Indicates whether the data type accepts a NULL value: 0 or an empty string = no, 1 = yes, 2 = unknown.</dd> 
<dt>CASE_SENSITIVE (boolean)</dt> 
<dd>Indicates whether the data type is case sensitive in collations and comparisons.</dd> 
<dt>SEARCHABLE (integer)</dt> 
<dd>Indicates how the data type can be used in a WHERE clause, as follows:  <pre>  0 - Cannot be used in a WHERE clause
  1 - Only with a LIKE predicate
  2 - All comparison operators except LIKE
  3 - Can be used in a WHERE clause with any comparison operator
    </pre> </dd> 
<dt>UNSIGNED_ATTRIBUTE (boolean)</dt> 
<dd>Indicates whether the data type is unsigned. NULL (&quot;undef&quot;) is returned for data types for which this is not applicable.</dd> 
<dt>FIXED_PREC_SCALE (boolean)</dt> 
<dd>Indicates whether the data type always has the same precision and scale (such as a money type). NULL (&quot;undef&quot;) is returned for data types for which this is not applicable.</dd> 
<dt>AUTO_UNIQUE_VALUE (boolean)</dt> 
<dd>Indicates whether a column of this data type is automatically set to a unique value whenever a new row is inserted. NULL (&quot;undef&quot;) is returned for data types for which this is not applicable.</dd> 
<dt>LOCAL_TYPE_NAME (string)</dt> 
<dd>Localized version of the &quot;TYPE_NAME&quot; for use in dialog with users. NULL (&quot;undef&quot;) is returned if a localized name is not available (in which case &quot;TYPE_NAME&quot; should be used).</dd> 
<dt>MINIMUM_SCALE (integer)</dt> 
<dd>The minimum scale of the data type. If a data type has a fixed scale, then &quot;MAXIMUM_SCALE&quot; holds the same value. NULL (&quot;undef&quot;) is returned for data types for which this is not applicable.</dd> 
<dt>MAXIMUM_SCALE (integer)</dt> 
<dd>The maximum scale of the data type. If a data type has a fixed scale, then &quot;MINIMUM_SCALE&quot; holds the same value. NULL (&quot;undef&quot;) is returned for data types for which this is not applicable.</dd> 
<dt>SQL_DATA_TYPE (integer)</dt> 
<dd>This column is the same as the &quot;DATA_TYPE&quot; column, except for interval and datetime data types. For interval and datetime data types, the &quot;SQL_DATA_TYPE&quot; field will return &quot;SQL_INTERVAL&quot; or &quot;SQL_DATETIME&quot;, and the &quot;SQL_DATETIME_SUB&quot; field below will return the subcode for the specific interval or datetime data type. If this field is NULL, then the driver does not support or report on interval or datetime subtypes.</dd> 
<dt>SQL_DATETIME_SUB (integer)</dt> 
<dd>For interval or datetime data types, where the &quot;SQL_DATA_TYPE&quot; field above is &quot;SQL_INTERVAL&quot; or &quot;SQL_DATETIME&quot;, this field will hold the <i>subcode</i> for the specific interval or datetime data type. Otherwise it will be NULL (&quot;undef&quot;). <p>Although not mentioned explicitly in the standards, it seems there is a simple relationship between these values:</p>  <pre>  DATA_TYPE == (10 * SQL_DATA_TYPE) + SQL_DATETIME_SUB
    </pre> </dd> 
<dt>NUM_PREC_RADIX (integer)</dt> 
<dd>The radix value of the data type. For approximate numeric types, &quot;NUM_PREC_RADIX&quot; contains the value 2 and &quot;COLUMN_SIZE&quot; holds the number of bits. For exact numeric types, &quot;NUM_PREC_RADIX&quot; contains the value 10 and &quot;COLUMN_SIZE&quot; holds the number of decimal digits. NULL (&quot;undef&quot;) is returned either for data types for which this is not applicable or if the driver cannot report this information.</dd> 
<dt>INTERVAL_PRECISION (integer)</dt> 
<dd>The interval leading precision for interval types. NULL is returned either for data types for which this is not applicable or if the driver cannot report this information.</dd>
</dl>
<p>For example, to find the type name for the fields in a select statement you can do:</p>

<pre>  @names = map { scalar $dbh-&gt;type_info($_)-&gt;{TYPE_NAME} } @{ $sth-&gt;{TYPE} }
</pre>
<p>Since DBI and ODBC drivers vary in how they map their types into the ISO standard types you may need to search for more than one type. Here's an example looking for a usable type to store a date:</p>

<pre>  $my_date_type = $dbh-&gt;type_info( [ SQL_DATE, SQL_TIMESTAMP ] );
</pre>
<p>Similarly, to more reliably find a type to store small integers, you could use a list starting with &quot;SQL_SMALLINT&quot;, &quot;SQL_INTEGER&quot;, &quot;SQL_DECIMAL&quot;, etc.</p>
<p>See also &quot;Standards Reference Information&quot;.</p>
<p><i>&quot;quote&quot;</i><i></i></p>

<pre>  $sql = $dbh-&gt;quote($value);
  $sql = $dbh-&gt;quote($value, $data_type);
</pre>
<p>Quote a string literal for use as a literal value in an SQL statement, by escaping any special characters (such as quotation marks) contained within the string and adding the required type of outer quotation marks.</p>

<pre>  $sql = sprintf &quot;SELECT foo FROM bar WHERE baz = %s&quot;,
                $dbh-&gt;quote(&quot;Don't&quot;);
</pre>
<p>For most database types, at least those that conform to SQL standards, quote would return 'Don''t' (including the outer quotation marks). For others it may return something like 'Don\'t'</p>
<p>An undefined $value value will be returned as the string &quot;NULL&quot; (without single quotation marks) to match how NULLs are represented in SQL.</p>
<p>If $data_type is supplied, it is used to try to determine the required quoting behaviour by using the information returned by &quot;type_info&quot;. As a special case, the standard numeric types are optimized to return $value without calling &quot;type_info&quot;.</p>
<p>Quote will probably <i>not</i> be able to deal with all possible input (such as binary data or data containing newlines), and is not related in any way with escaping or quoting shell meta-characters.</p>
<p>It is valid for the <b>quote()</b> method to return an SQL expression that evaluates to the desired string. For example:</p>

<pre>  $quoted = $dbh-&gt;quote(&quot;one\ntwo\0three&quot;)
</pre>
<p>may return something like:</p>

<pre>  CONCAT('one', CHAR(12), 'two', CHAR(0), 'three')
</pre>
<p>The <b>quote()</b> method should <i>not</i> be used with &quot;Placeholders and Bind Values&quot;.</p>
<p><i>&quot;quote_identifier&quot;</i><i></i></p>

<pre>  $sql = $dbh-&gt;quote_identifier( $name );
  $sql = $dbh-&gt;quote_identifier( $catalog, $schema, $table, \%attr );
</pre>
<p>Quote an identifier (table name etc.) for use in an SQL statement, by escaping any special characters (such as double quotation marks) it contains and adding the required type of outer quotation marks.</p>
<p>Undefined names are ignored and the remainder are quoted and then joined together, typically with a dot (&quot;.&quot;) character. For example:</p>

<pre>  $id = $dbh-&gt;quote_identifier( undef, 'Her schema', 'My table' );
</pre>
<p>would, for most database types, return &quot;Her schema&quot;.&quot;My table&quot; (including all the double quotation marks).</p>
<p>If three names are supplied then the first is assumed to be a catalog name and special rules may be applied based on what &quot;get_info&quot; returns for SQL_CATALOG_NAME_SEPARATOR (41) and SQL_CATALOG_LOCATION (114). For example, for Oracle:</p>

<pre>  $id = $dbh-&gt;quote_identifier( 'link', 'schema', 'table' );
</pre>
<p>would return &quot;schema&quot;.&quot;table&quot;@&quot;link&quot;.</p>
<p><i>&quot;take_imp_data&quot;</i><i></i></p>

<pre>  $imp_data = $dbh-&gt;take_imp_data;
</pre>
<p>Leaves the $dbh in an almost dead, zombie-like, state and returns a binary string of raw implementation data from the driver which describes the current database connection. Effectively it detaches the underlying database API connection data from the DBI handle. After calling <b>take_imp_data()</b>, all other methods except &quot;DESTROY&quot; will generate a warning and return undef.</p>
<p>Why would you want to do this? You don't, forget I even mentioned it. Unless, that is, you're implementing something advanced like a multi-threaded connection pool like &quot;DBI::Pool&quot;.</p>
<p>The returned $imp_data can be passed as a &quot;dbi_imp_data&quot; attribute to a later <b>connect()</b> call, even in a separate thread in the same process, where the driver can use it to 'adopt' the existing connection that the implementation data was taken from.</p>
<p>Some things to keep in mind...</p>
<p><b>*</b> the $imp_data holds the only reference to the underlying database API connection data. That connection is still 'live' and won't be cleaned up properly unless the $imp_data is used to create a new $dbh which is then allowed to <b>disconnect()</b> normally.</p>
<p><b>*</b> using the same $imp_data to create more than one other new $dbh at a time may well lead to unpleasant problems. Don't do that.</p>
<p>Any child statement handles are effectively destroyed when <b>take_imp_data()</b> is called.</p>
<p>The &quot;take_imp_data&quot; method was added in DBI 1.36 but wasn't useful till 1.49.</p> <h3>Database Handle Attributes</h3>
<p>This section describes attributes specific to database handles.</p>
<p>Changes to these database handle attributes do not affect any other existing or future database handles.</p>
<p>Attempting to set or get the value of an unknown attribute generates a warning, except for private driver-specific attributes (which all have names starting with a lowercase letter).</p>
<p>Example:</p>

<pre>  $h-&gt;{AutoCommit} = ...;       # set/write
  ... = $h-&gt;{AutoCommit};       # get/read
</pre>
<p><i>&quot;AutoCommit&quot;</i><i></i></p>
<p>Type: boolean</p>
<p>If true, then database changes cannot be rolled-back (undone). If false, then database changes automatically occur within a &quot;transaction&quot;, which must either be committed or rolled back using the &quot;commit&quot; or &quot;rollback&quot; methods.</p>
<p>Drivers should always default to &quot;AutoCommit&quot; mode (an unfortunate choice largely forced on the DBI by ODBC and JDBC conventions.)</p>
<p>Attempting to set &quot;AutoCommit&quot; to an unsupported value is a fatal error. This is an important feature of the DBI. Applications that need full transaction behaviour can set &quot;$dbh-&gt;{AutoCommit} = 0&quot; (or set &quot;AutoCommit&quot; to 0 via &quot;connect&quot;) without having to check that the value was assigned successfully.</p>
<p>For the purposes of this description, we can divide databases into three categories:</p>

<pre>  Databases which don't support transactions at all.
  Databases in which a transaction is always active.
  Databases in which a transaction must be explicitly started (C&lt;'BEGIN WORK'&gt;).
</pre>
<p><b>* Databases which don't support transactions at all</b></p>
<p>For these databases, attempting to turn &quot;AutoCommit&quot; off is a fatal error. &quot;commit&quot; and &quot;rollback&quot; both issue warnings about being ineffective while &quot;AutoCommit&quot; is in effect.</p>
<p><b>* Databases in which a transaction is always active</b></p>
<p>These are typically mainstream commercial relational databases with &quot;ANSI standard&quot; transaction behaviour. If &quot;AutoCommit&quot; is off, then changes to the database won't have any lasting effect unless &quot;commit&quot; is called (but see also &quot;disconnect&quot;). If &quot;rollback&quot; is called then any changes since the last commit are undone.</p>
<p>If &quot;AutoCommit&quot; is on, then the effect is the same as if the DBI called &quot;commit&quot; automatically after every successful database operation. So calling &quot;commit&quot; or &quot;rollback&quot; explicitly while &quot;AutoCommit&quot; is on would be ineffective because the changes would have already been committed.</p>
<p>Changing &quot;AutoCommit&quot; from off to on will trigger a &quot;commit&quot;.</p>
<p>For databases which don't support a specific auto-commit mode, the driver has to commit each statement automatically using an explicit &quot;COMMIT&quot; after it completes successfully (and roll it back using an explicit &quot;ROLLBACK&quot; if it fails). The error information reported to the application will correspond to the statement which was executed, unless it succeeded and the commit or rollback failed.</p>
<p><b>* Databases in which a transaction must be explicitly started</b></p>
<p>For these databases, the intention is to have them act like databases in which a transaction is always active (as described above).</p>
<p>To do this, the driver will automatically begin an explicit transaction when &quot;AutoCommit&quot; is turned off, or after a &quot;commit&quot; or &quot;rollback&quot; (or when the application issues the next database operation after one of those events).</p>
<p>In this way, the application does not have to treat these databases as a special case.</p>
<p>See &quot;commit&quot;, &quot;disconnect&quot; and &quot;Transactions&quot; for other important notes about transactions.</p>
<p><i>&quot;Driver&quot;</i><i></i></p>
<p>Type: handle</p>
<p>Holds the handle of the parent driver. The only recommended use for this is to find the name of the driver using:</p>

<pre>  $dbh-&gt;{Driver}-&gt;{Name}
</pre>
<p><i>&quot;Name&quot;</i><i></i></p>
<p>Type: string</p>
<p>Holds the &quot;name&quot; of the database. Usually (and recommended to be) the same as the &quot;&quot;dbi:DriverName:...&quot;&quot; string used to connect to the database, but with the leading &quot;&quot;dbi:DriverName:&quot;&quot; removed.</p>
<p><i>&quot;Statement&quot;</i><i></i></p>
<p>Type: string, read-only</p>
<p>Returns the statement string passed to the most recent &quot;prepare&quot; or &quot;do&quot; method called in this database handle, even if that method failed. This is especially useful where &quot;RaiseError&quot; is enabled and the exception handler checks $@ and sees that a 'prepare' method call failed.</p>
<p><i>&quot;RowCacheSize&quot;</i><i></i></p>
<p>Type: integer</p>
<p>A hint to the driver indicating the size of the local row cache that the application would like the driver to use for future &quot;SELECT&quot; statements. If a row cache is not implemented, then setting &quot;RowCacheSize&quot; is ignored and getting the value returns &quot;undef&quot;.</p>
<p>Some &quot;RowCacheSize&quot; values have special meaning, as follows:</p>

<pre>  0 - Automatically determine a reasonable cache size for each C&lt;SELECT&gt;
  1 - Disable the local row cache
 &gt;1 - Cache this many rows
 &lt;0 - Cache as many rows that will fit into this much memory for each C&lt;SELECT&gt;.
</pre>
<p>Note that large cache sizes may require a very large amount of memory (<i>cached rows * maximum size of row</i>). Also, a large cache will cause a longer delay not only for the first fetch, but also whenever the cache needs refilling.</p>
<p>See also the &quot;RowsInCache&quot; statement handle attribute.</p>
<p><i>&quot;Username&quot;</i><i></i></p>
<p>Type: string</p>
<p>Returns the username used to connect to the database.</p> <h2>DBI STATEMENT HANDLE OBJECTS</h2>
<p>This section lists the methods and attributes associated with DBI statement handles.</p> <h3>Statement Handle Methods</h3>
<p>The DBI defines the following methods for use on DBI statement handles:</p>
<p><i>&quot;bind_param&quot;</i><i></i></p>

<pre>  $sth-&gt;bind_param($p_num, $bind_value)
  $sth-&gt;bind_param($p_num, $bind_value, \%attr)
  $sth-&gt;bind_param($p_num, $bind_value, $bind_type)
</pre>
<p>The &quot;bind_param&quot; method takes a copy of $bind_value and associates it (binds it) with a placeholder, identified by $p_num, embedded in the prepared statement. Placeholders are indicated with question mark character (&quot;?&quot;). For example:</p>

<pre>  $dbh-&gt;{RaiseError} = 1;        # save having to check each method call
  $sth = $dbh-&gt;prepare(&quot;SELECT name, age FROM people WHERE name LIKE ?&quot;);
  $sth-&gt;bind_param(1, &quot;John%&quot;);  # placeholders are numbered from 1
  $sth-&gt;execute;
  DBI::dump_results($sth);
</pre>
<p>See &quot;Placeholders and Bind Values&quot; for more information.</p>
<p><b>Data Types for Placeholders</b></p>
<p>The &quot;\%attr&quot; parameter can be used to hint at the data type the placeholder should have. This is rarely needed. Typically, the driver is only interested in knowing if the placeholder should be bound as a number or a string.</p>

<pre>  $sth-&gt;bind_param(1, $value, { TYPE =&gt; SQL_INTEGER });
</pre>
<p>As a short-cut for the common case, the data type can be passed directly, in place of the &quot;\%attr&quot; hash reference. This example is equivalent to the one above:</p>

<pre>  $sth-&gt;bind_param(1, $value, SQL_INTEGER);
</pre>
<p>The &quot;TYPE&quot; value indicates the standard (non-driver-specific) type for this parameter. To specify the driver-specific type, the driver may support a driver-specific attribute, such as &quot;{ ora_type =&gt; 97 }&quot;.</p>
<p>The SQL_INTEGER and other related constants can be imported using</p>

<pre>  use DBI qw(:sql_types);
</pre>
<p>See &quot;DBI Constants&quot; for more information.</p>
<p>The data type is 'sticky' in that bind values passed to <b>execute()</b> are bound with the data type specified by earlier <b>bind_param()</b> calls, if any. Portable applications should not rely on being able to change the data type after the first &quot;bind_param&quot; call.</p>
<p>Perl only has string and number scalar data types. All database types that aren't numbers are bound as strings and must be in a format the database will understand except where the <b>bind_param()</b> TYPE attribute specifies a type that implies a particular format. For example, given:</p>

<pre>  $sth-&gt;bind_param(1, $value, SQL_DATETIME);
</pre>
<p>the driver should expect $value to be in the ODBC standard SQL_DATETIME format, which is 'YYYY-MM-DD HH:MM:SS'. Similarly for SQL_DATE, SQL_TIME etc.</p>
<p>As an alternative to specifying the data type in the &quot;bind_param&quot; call, you can let the driver pass the value as the default type (&quot;VARCHAR&quot;). You can then use an SQL function to convert the type within the statement. For example:</p>

<pre>  INSERT INTO price(code, price) VALUES (?, CONVERT(MONEY,?))
</pre>
<p>The &quot;CONVERT&quot; function used here is just an example. The actual function and syntax will vary between different databases and is non-portable.</p>
<p>See also &quot;Placeholders and Bind Values&quot; for more information.</p>
<p><i>&quot;bind_param_inout&quot;</i><i></i></p>

<pre>  $rc = $sth-&gt;bind_param_inout($p_num, \$bind_value, $max_len)  or die $sth-&gt;errstr;
  $rv = $sth-&gt;bind_param_inout($p_num, \$bind_value, $max_len, \%attr)     or ...
  $rv = $sth-&gt;bind_param_inout($p_num, \$bind_value, $max_len, $bind_type) or ...
</pre>
<p>This method acts like &quot;bind_param&quot;, but also enables values to be updated by the statement. The statement is typically a call to a stored procedure. The $bind_value must be passed as a reference to the actual value to be used.</p>
<p>Note that unlike &quot;bind_param&quot;, the $bind_value variable is not copied when &quot;bind_param_inout&quot; is called. Instead, the value in the variable is read at the time &quot;execute&quot; is called.</p>
<p>The additional $max_len parameter specifies the minimum amount of memory to allocate to $bind_value for the new value. If the value returned from the database is too big to fit, then the execution should fail. If unsure what value to use, pick a generous length, i.e., a length larger than the longest value that would ever be returned. The only cost of using a larger value than needed is wasted memory.</p>
<p>Undefined values or &quot;undef&quot; are used to indicate null values. See also &quot;Placeholders and Bind Values&quot; for more information.</p>
<p><i>&quot;bind_param_array&quot;</i><i></i></p>

<pre>  $rc = $sth-&gt;bind_param_array($p_num, $array_ref_or_value)
  $rc = $sth-&gt;bind_param_array($p_num, $array_ref_or_value, \%attr)
  $rc = $sth-&gt;bind_param_array($p_num, $array_ref_or_value, $bind_type)
</pre>
<p>The &quot;bind_param_array&quot; method is used to bind an array of values to a placeholder embedded in the prepared statement which is to be executed with &quot;execute_array&quot;. For example:</p>

<pre>  $dbh-&gt;{RaiseError} = 1;        # save having to check each method call
  $sth = $dbh-&gt;prepare(&quot;INSERT INTO staff (first_name, last_name, dept) VALUES(?, ?, ?)&quot;);
  $sth-&gt;bind_param_array(1, [ 'John', 'Mary', 'Tim' ]);
  $sth-&gt;bind_param_array(2, [ 'Booth', 'Todd', 'Robinson' ]);
  $sth-&gt;bind_param_array(3, &quot;SALES&quot;); # scalar will be reused for each row
  $sth-&gt;execute_array( { ArrayTupleStatus =&gt; \my @tuple_status } );
</pre>
<p>The %attr ($bind_type) argument is the same as defined for &quot;bind_param&quot;. Refer to &quot;bind_param&quot; for general details on using placeholders.</p>
<p>(Note that <b>bind_param_array()</b> can <i>not</i> be used to expand a placeholder into a list of values for a statement like &quot;SELECT foo WHERE bar IN (?)&quot;. A placeholder can only ever represent one value per execution.)</p>
<p>Scalar values, including &quot;undef&quot;, may also be bound by &quot;bind_param_array&quot;. In which case the same value will be used for each &quot;execute&quot; call. Driver-specific implementations may behave differently, e.g., when binding to a stored procedure call, some databases may permit mixing scalars and arrays as arguments.</p>
<p>The default implementation provided by DBI (for drivers that have not implemented array binding) is to iteratively call &quot;execute&quot; for each parameter tuple provided in the bound arrays. Drivers may provide more optimized implementations using whatever bulk operation support the database API provides. The default driver behaviour should match the default DBI behaviour, but always consult your driver documentation as there may be driver specific issues to consider.</p>
<p>Note that the default implementation currently only supports non-data returning statements (INSERT, UPDATE, but not SELECT). Also, &quot;bind_param_array&quot; and &quot;bind_param&quot; cannot be mixed in the same statement execution, and &quot;bind_param_array&quot; must be used with &quot;execute_array&quot;; using &quot;bind_param_array&quot; will have no effect for &quot;execute&quot;.</p>
<p>The &quot;bind_param_array&quot; method was added in DBI 1.22.</p>
<p><i>&quot;execute&quot;</i><i></i></p>

<pre>  $rv = $sth-&gt;execute                or die $sth-&gt;errstr;
  $rv = $sth-&gt;execute(@bind_values)  or die $sth-&gt;errstr;
</pre>
<p>Perform whatever processing is necessary to execute the prepared statement. An &quot;undef&quot; is returned if an error occurs. A successful &quot;execute&quot; always returns true regardless of the number of rows affected, even if it's zero (see below). It is always important to check the return status of &quot;execute&quot; (and most other DBI methods) for errors if you're not using &quot;RaiseError&quot;.</p>
<p>For a <i>non</i>-&quot;SELECT&quot; statement, &quot;execute&quot; returns the number of rows affected, if known. If no rows were affected, then &quot;execute&quot; returns &quot;0E0&quot;, which Perl will treat as 0 but will regard as true. Note that it is <i>not</i> an error for no rows to be affected by a statement. If the number of rows affected is not known, then &quot;execute&quot; returns -1.</p>
<p>For &quot;SELECT&quot; statements, execute simply &quot;starts&quot; the query within the database engine. Use one of the fetch methods to retrieve the data after calling &quot;execute&quot;. The &quot;execute&quot; method does <i>not</i> return the number of rows that will be returned by the query (because most databases can't tell in advance), it simply returns a true value.</p>
<p>You can tell if the statement was a &quot;SELECT&quot; statement by checking if &quot;$sth-&gt;{NUM_OF_FIELDS}&quot; is greater than zero after calling &quot;execute&quot;.</p>
<p>If any arguments are given, then &quot;execute&quot; will effectively call &quot;bind_param&quot; for each value before executing the statement. Values bound in this way are usually treated as &quot;SQL_VARCHAR&quot; types unless the driver can determine the correct type (which is rare), or unless &quot;bind_param&quot; (or &quot;bind_param_inout&quot;) has already been used to specify the type.</p>
<p>Note that passing &quot;execute&quot; an empty array is the same as passing no arguments at all, which will execute the statement with previously bound values. That's probably not what you want.</p>
<p>If <b>execute()</b> is called on a statement handle that's still active ($sth-&gt;{Active} is true) then it should effectively call <b>finish()</b> to tidy up the previous execution results before starting this new execution.</p>
<p><i>&quot;execute_array&quot;</i><i></i></p>

<pre>  $tuples = $sth-&gt;execute_array(\%attr) or die $sth-&gt;errstr;
  $tuples = $sth-&gt;execute_array(\%attr, @bind_values) or die $sth-&gt;errstr;
  ($tuples, $rows) = $sth-&gt;execute_array(\%attr) or die $sth-&gt;errstr;
  ($tuples, $rows) = $sth-&gt;execute_array(\%attr, @bind_values) or die $sth-&gt;errstr;
</pre>
<p>Execute the prepared statement once for each parameter tuple (group of values) provided either in the @bind_values, or by prior calls to &quot;bind_param_array&quot;, or via a reference passed in \%attr.</p>
<p>When called in scalar context the <b>execute_array()</b> method returns the number of tuples executed, or &quot;undef&quot; if an error occurred. Like <b>execute()</b>, a successful <b>execute_array()</b> always returns true regardless of the number of tuples executed, even if it's zero. If there were any errors the ArrayTupleStatus array can be used to discover which tuples failed and with what errors.</p>
<p>When called in list context the <b>execute_array()</b> method returns two scalars; $tuples is the same as calling <b>execute_array()</b> in scalar context and $rows is the number of rows affected for each tuple, if available or -1 if the driver cannot determine this. NOTE, some drivers cannot determine the number of rows affected per tuple but can provide the number of rows affected for the batch. If you are doing an update operation the returned rows affected may not be what you expect if, for instance, one or more of the tuples affected the same row multiple times. Some drivers may not yet support list context, in which case $rows will be undef, or may not be able to provide the number of rows affected when performing this batch operation, in which case $rows will be -1.</p>
<p>Bind values for the tuples to be executed may be supplied row-wise by an &quot;ArrayTupleFetch&quot; attribute, or else column-wise in the @bind_values argument, or else column-wise by prior calls to &quot;bind_param_array&quot;.</p>
<p>Where column-wise binding is used (via the @bind_values argument or calls to <b>bind_param_array()</b>) the maximum number of elements in any one of the bound value arrays determines the number of tuples executed. Placeholders with fewer values in their parameter arrays are treated as if padded with undef (NULL) values.</p>
<p>If a scalar value is bound, instead of an array reference, it is treated as a <i>variable</i> length array with all elements having the same value. It does not influence the number of tuples executed, so if all bound arrays have zero elements then zero tuples will be executed. If <i>all</i> bound values are scalars then one tuple will be executed, making <b>execute_array()</b> act just like <b>execute()</b>.</p>
<p>The &quot;ArrayTupleFetch&quot; attribute can be used to specify a reference to a subroutine that will be called to provide the bind values for each tuple execution. The subroutine should return an reference to an array which contains the appropriate number of bind values, or return an undef if there is no more data to execute.</p>
<p>As a convenience, the &quot;ArrayTupleFetch&quot; attribute can also be used to specify a statement handle. In which case the <b>fetchrow_arrayref()</b> method will be called on the given statement handle in order to provide the bind values for each tuple execution.</p>
<p>The values specified via <b>bind_param_array()</b> or the @bind_values parameter may be either scalars, or arrayrefs. If any @bind_values are given, then &quot;execute_array&quot; will effectively call &quot;bind_param_array&quot; for each value before executing the statement. Values bound in this way are usually treated as &quot;SQL_VARCHAR&quot; types unless the driver can determine the correct type (which is rare), or unless &quot;bind_param&quot;, &quot;bind_param_inout&quot;, &quot;bind_param_array&quot;, or &quot;bind_param_inout_array&quot; has already been used to specify the type. See &quot;bind_param_array&quot; for details.</p>
<p>The &quot;ArrayTupleStatus&quot; attribute can be used to specify a reference to an array which will receive the execute status of each executed parameter tuple. Note the &quot;ArrayTupleStatus&quot; attribute was mandatory until DBI 1.38.</p>
<p>For tuples which are successfully executed, the element at the same ordinal position in the status array is the resulting rowcount (or -1 if unknown). If the execution of a tuple causes an error, then the corresponding status array element will be set to a reference to an array containing &quot;err&quot;, &quot;errstr&quot; and &quot;state&quot; set by the failed execution.</p>
<p>If <b>any</b> tuple execution returns an error, &quot;execute_array&quot; will return &quot;undef&quot;. In that case, the application should inspect the status array to determine which parameter tuples failed. Some databases may not continue executing tuples beyond the first failure. In this case the status array will either hold fewer elements, or the elements beyond the failure will be undef.</p>
<p>If all parameter tuples are successfully executed, &quot;execute_array&quot; returns the number tuples executed. If no tuples were executed, then <b>execute_array()</b> returns &quot;0E0&quot;, just like <b>execute()</b> does, which Perl will treat as 0 but will regard as true.</p>
<p>For example:</p>

<pre>  $sth = $dbh-&gt;prepare(&quot;INSERT INTO staff (first_name, last_name) VALUES (?, ?)&quot;);
  my $tuples = $sth-&gt;execute_array(
      { ArrayTupleStatus =&gt; \my @tuple_status },
      \@first_names,
      \@last_names,
  );
  if ($tuples) {
      print &quot;Successfully inserted $tuples records\n&quot;;
  }
  else {
      for my $tuple (0..@last_names-1) {
          my $status = $tuple_status[$tuple];
          $status //= [0, &quot;Skipped&quot;];
          next unless ref $status;
          printf &quot;Failed to insert (%s, %s): %s\n&quot;,
              $first_names[$tuple], $last_names[$tuple], $status-&gt;[1];
      }
  }
</pre>
<p>Support for data returning statements such as SELECT is driver-specific and subject to change. At present, the default implementation provided by DBI only supports non-data returning statements.</p>
<p>Transaction semantics when using array binding are driver and database specific. If &quot;AutoCommit&quot; is on, the default DBI implementation will cause each parameter tuple to be individually committed (or rolled back in the event of an error). If &quot;AutoCommit&quot; is off, the application is responsible for explicitly committing the entire set of bound parameter tuples. Note that different drivers and databases may have different behaviours when some parameter tuples cause failures. In some cases, the driver or database may automatically rollback the effect of all prior parameter tuples that succeeded in the transaction; other drivers or databases may retain the effect of prior successfully executed parameter tuples. Be sure to check your driver and database for its specific behaviour.</p>
<p>Note that, in general, performance will usually be better with &quot;AutoCommit&quot; turned off, and using explicit &quot;commit&quot; after each &quot;execute_array&quot; call.</p>
<p>The &quot;execute_array&quot; method was added in DBI 1.22, and ArrayTupleFetch was added in 1.36.</p>
<p><i>&quot;execute_for_fetch&quot;</i><i></i></p>

<pre>  $tuples = $sth-&gt;execute_for_fetch($fetch_tuple_sub);
  $tuples = $sth-&gt;execute_for_fetch($fetch_tuple_sub, \@tuple_status);
  ($tuples, $rows) = $sth-&gt;execute_for_fetch($fetch_tuple_sub);
  ($tuples, $rows) = $sth-&gt;execute_for_fetch($fetch_tuple_sub, \@tuple_status);
</pre>
<p>The <b>execute_for_fetch()</b> method is used to perform bulk operations and although it is most often used via the <b>execute_array()</b> method you can use it directly. The main difference between execute_array and execute_for_fetch is the former does column or row-wise binding and the latter uses row-wise binding.</p>
<p>The fetch subroutine, referenced by $fetch_tuple_sub, is expected to return a reference to an array (known as a 'tuple') or undef.</p>
<p>The <b>execute_for_fetch()</b> method calls $fetch_tuple_sub, without any parameters, until it returns a false value. Each tuple returned is used to provide bind values for an $sth-&gt;execute(@$tuple) call.</p>
<p>In scalar context <b>execute_for_fetch()</b> returns &quot;undef&quot; if there were any errors and the number of tuples executed otherwise. Like <b>execute()</b> and <b>execute_array()</b> a zero is returned as &quot;0E0&quot; so <b>execute_for_fetch()</b> is only false on error. If there were any errors the @tuple_status array can be used to discover which tuples failed and with what errors.</p>
<p>When called in list context <b>execute_for_fetch()</b> returns two scalars; $tuples is the same as calling <b>execute_for_fetch()</b> in scalar context and $rows is the sum of the number of rows affected for each tuple, if available or -1 if the driver cannot determine this. If you are doing an update operation the returned rows affected may not be what you expect if, for instance, one or more of the tuples affected the same row multiple times. Some drivers may not yet support list context, in which case $rows will be undef, or may not be able to provide the number of rows affected when performing this batch operation, in which case $rows will be -1.</p>
<p>If \@tuple_status is passed then the execute_for_fetch method uses it to return status information. The tuple_status array holds one element per tuple. If the corresponding <b>execute()</b> did not fail then the element holds the return value from <b>execute()</b>, which is typically a row count. If the <b>execute()</b> did fail then the element holds a reference to an array containing ($sth-&gt;err, $sth-&gt;errstr, $sth-&gt;state).</p>
<p>If the driver detects an error that it knows means no further tuples can be executed then it may return, with an error status, even though $fetch_tuple_sub may still have more tuples to be executed.</p>
<p>Although each tuple returned by $fetch_tuple_sub is effectively used to call $sth-&gt;execute(@$tuple_array_ref) the exact timing may vary. Drivers are free to accumulate sets of tuples to pass to the database server in bulk group operations for more efficient execution. However, the $fetch_tuple_sub is specifically allowed to return the same array reference each time (which is what <b>fetchrow_arrayref()</b> usually does).</p>
<p>For example:</p>

<pre>  my $sel = $dbh1-&gt;prepare(&quot;select foo, bar from table1&quot;);
  $sel-&gt;execute;
  my $ins = $dbh2-&gt;prepare(&quot;insert into table2 (foo, bar) values (?,?)&quot;);
  my $fetch_tuple_sub = sub { $sel-&gt;fetchrow_arrayref };
  my @tuple_status;
  $rc = $ins-&gt;execute_for_fetch($fetch_tuple_sub, \@tuple_status);
  my @errors = grep { ref $_ } @tuple_status;
</pre>
<p>Similarly, if you already have an array containing the data rows to be processed you'd use a subroutine to shift off and return each array ref in turn:</p>

<pre>  $ins-&gt;execute_for_fetch( sub { shift @array_of_arrays }, \@tuple_status);
</pre>
<p>The &quot;execute_for_fetch&quot; method was added in DBI 1.38.</p>
<p><i>&quot;last_insert_id&quot;</i><i></i></p>

<pre>  $rv = $sth-&gt;last_insert_id();
  $rv = $sth-&gt;last_insert_id($catalog, $schema, $table, $field);
  $rv = $sth-&gt;last_insert_id($catalog, $schema, $table, $field, \%attr);
</pre>
<p>Returns a value 'identifying' the row inserted by last execution of the statement $sth, if possible.</p>
<p>For some drivers the value may be 'identifying' the row inserted by the last executed statement, not by $sth.</p>
<p>See database handle method last_insert_id for all details.</p>
<p>The &quot;last_insert_id&quot; statement method was added in DBI 1.642.</p>
<p><i>&quot;fetchrow_arrayref&quot;</i><i></i></p>

<pre>  $ary_ref = $sth-&gt;fetchrow_arrayref;
  $ary_ref = $sth-&gt;fetch;    # alias
</pre>
<p>Fetches the next row of data and returns a reference to an array holding the field values. Null fields are returned as &quot;undef&quot; values in the array. This is the fastest way to fetch data, particularly if used with &quot;$sth-&gt;bind_columns&quot;.</p>
<p>If there are no more rows or if an error occurs, then &quot;fetchrow_arrayref&quot; returns an &quot;undef&quot;. You should check &quot;$sth-&gt;err&quot; afterwards (or use the &quot;RaiseError&quot; attribute) to discover if the &quot;undef&quot; returned was due to an error.</p>
<p>Note that the same array reference is returned for each fetch, so don't store the reference and then use it after a later fetch. Also, the elements of the array are also reused for each row, so take care if you want to take a reference to an element. See also &quot;bind_columns&quot;.</p>
<p><i>&quot;fetchrow_array&quot;</i><i></i></p>

<pre> @ary = $sth-&gt;fetchrow_array;
</pre>
<p>An alternative to &quot;fetchrow_arrayref&quot;. Fetches the next row of data and returns it as a list containing the field values. Null fields are returned as &quot;undef&quot; values in the list.</p>
<p>If there are no more rows or if an error occurs, then &quot;fetchrow_array&quot; returns an empty list. You should check &quot;$sth-&gt;err&quot; afterwards (or use the &quot;RaiseError&quot; attribute) to discover if the empty list returned was due to an error.</p>
<p>If called in a scalar context for a statement handle that has more than one column, it is undefined whether the driver will return the value of the first column or the last. So don't do that. Also, in a scalar context, an &quot;undef&quot; is returned if there are no more rows or if an error occurred. That &quot;undef&quot; can't be distinguished from an &quot;undef&quot; returned because the first field value was NULL. For these reasons you should exercise some caution if you use &quot;fetchrow_array&quot; in a scalar context.</p>
<p><i>&quot;fetchrow_hashref&quot;</i><i></i></p>

<pre> $hash_ref = $sth-&gt;fetchrow_hashref;
 $hash_ref = $sth-&gt;fetchrow_hashref($name);
</pre>
<p>An alternative to &quot;fetchrow_arrayref&quot;. Fetches the next row of data and returns it as a reference to a hash containing field name and field value pairs. Null fields are returned as &quot;undef&quot; values in the hash.</p>
<p>If there are no more rows or if an error occurs, then &quot;fetchrow_hashref&quot; returns an &quot;undef&quot;. You should check &quot;$sth-&gt;err&quot; afterwards (or use the &quot;RaiseError&quot; attribute) to discover if the &quot;undef&quot; returned was due to an error.</p>
<p>The optional $name parameter specifies the name of the statement handle attribute. For historical reasons it defaults to &quot;&quot;NAME&quot;&quot;, however using either &quot;&quot;NAME_lc&quot;&quot; or &quot;&quot;NAME_uc&quot;&quot; is recommended for portability.</p>
<p>The keys of the hash are the same names returned by &quot;$sth-&gt;{$name}&quot;. If more than one field has the same name, there will only be one entry in the returned hash for those fields, so statements like &quot;&quot;select foo, foo from bar&quot;&quot; will return only a single key from &quot;fetchrow_hashref&quot;. In these cases use column aliases or &quot;fetchrow_arrayref&quot;. Note that it is the database server (and not the DBD implementation) which provides the <i>name</i> for fields containing functions like &quot;count(*)&quot; or &quot;max(c_foo)&quot; and they may clash with existing column names (most databases don't care about duplicate column names in a result-set). If you want these to return as unique names that are the same across databases, use <i>aliases</i>, as in &quot;&quot;select count(*) as cnt&quot;&quot; or &quot;&quot;select max(c_foo) mx_foo, ...&quot;&quot; depending on the syntax your database supports.</p>
<p>Because of the extra work &quot;fetchrow_hashref&quot; and Perl have to perform, it is not as efficient as &quot;fetchrow_arrayref&quot; or &quot;fetchrow_array&quot;.</p>
<p>By default a reference to a new hash is returned for each row. It is likely that a future version of the DBI will support an attribute which will enable the same hash to be reused for each row. This will give a significant performance boost, but it won't be enabled by default because of the risk of breaking old code.</p>
<p><i>&quot;fetchall_arrayref&quot;</i><i></i></p>

<pre>  $tbl_ary_ref = $sth-&gt;fetchall_arrayref;
  $tbl_ary_ref = $sth-&gt;fetchall_arrayref( $slice );
  $tbl_ary_ref = $sth-&gt;fetchall_arrayref( $slice, $max_rows  );
</pre>
<p>The &quot;fetchall_arrayref&quot; method can be used to fetch all the data to be returned from a prepared and executed statement handle. It returns a reference to an array that contains one reference per row.</p>
<p>If called on an <i>inactive</i> statement handle, &quot;fetchall_arrayref&quot; returns undef.</p>
<p>If there are no rows left to return from an <i>active</i> statement handle, &quot;fetchall_arrayref&quot; returns a reference to an empty array. If an error occurs, &quot;fetchall_arrayref&quot; returns the data fetched thus far, which may be none. You should check &quot;$sth-&gt;err&quot; afterwards (or use the &quot;RaiseError&quot; attribute) to discover if the data is complete or was truncated due to an error.</p>
<p>If $slice is an array reference, &quot;fetchall_arrayref&quot; uses &quot;fetchrow_arrayref&quot; to fetch each row as an array ref. If the $slice array is not empty then it is used as a slice to select individual columns by perl array index number (starting at 0, unlike column and parameter numbers which start at 1).</p>
<p>With no parameters, or if $slice is undefined, &quot;fetchall_arrayref&quot; acts as if passed an empty array ref.</p>
<p>For example, to fetch just the first column of every row:</p>

<pre>  $tbl_ary_ref = $sth-&gt;fetchall_arrayref([0]);
</pre>
<p>To fetch the second to last and last column of every row:</p>

<pre>  $tbl_ary_ref = $sth-&gt;fetchall_arrayref([-2,-1]);
</pre>
<p>Those two examples both return a reference to an array of array refs.</p>
<p>If $slice is a hash reference, &quot;fetchall_arrayref&quot; fetches each row as a hash reference. If the $slice hash is empty then the keys in the hashes have whatever name lettercase is returned by default. (See &quot;FetchHashKeyName&quot; attribute.) If the $slice hash is <i>not</i> empty, then it is used as a slice to select individual columns by name. The values of the hash should be set to 1. The key names of the returned hashes match the letter case of the names in the parameter hash, regardless of the &quot;FetchHashKeyName&quot; attribute.</p>
<p>For example, to fetch all fields of every row as a hash ref:</p>

<pre>  $tbl_ary_ref = $sth-&gt;fetchall_arrayref({});
</pre>
<p>To fetch only the fields called &quot;foo&quot; and &quot;bar&quot; of every row as a hash ref (with keys named &quot;foo&quot; and &quot;BAR&quot;, regardless of the original capitalization):</p>

<pre>  $tbl_ary_ref = $sth-&gt;fetchall_arrayref({ foo=&gt;1, BAR=&gt;1 });
</pre>
<p>Those two examples both return a reference to an array of hash refs.</p>
<p>If $slice is a <i>reference to a hash reference</i>, that hash is used to select and rename columns. The keys are 0-based column index numbers and the values are the corresponding keys for the returned row hashes.</p>
<p>For example, to fetch only the first and second columns of every row as a hash ref (with keys named &quot;k&quot; and &quot;v&quot; regardless of their original names):</p>

<pre>  $tbl_ary_ref = $sth-&gt;fetchall_arrayref( \{ 0 =&gt; 'k', 1 =&gt; 'v' } );
</pre>
<p>If $max_rows is defined and greater than or equal to zero then it is used to limit the number of rows fetched before returning. <b>fetchall_arrayref()</b> can then be called again to fetch more rows. This is especially useful when you need the better performance of <b>fetchall_arrayref()</b> but don't have enough memory to fetch and return all the rows in one go.</p>
<p>Here's an example (assumes RaiseError is enabled):</p>

<pre>  my $rows = []; # cache for batches of rows
  while( my $row = ( shift(@$rows) || # get row from cache, or reload cache:
                     shift(@{$rows=$sth-&gt;fetchall_arrayref(undef,10_000)||[]}) )
  ) {
    ...
  }
</pre>
<p>That <i>might</i> be the fastest way to fetch and process lots of rows using the DBI, but it depends on the relative cost of method calls vs memory allocation.</p>
<p>A standard &quot;while&quot; loop with column binding is often faster because the cost of allocating memory for the batch of rows is greater than the saving by reducing method calls. It's possible that the DBI may provide a way to reuse the memory of a previous batch in future, which would then shift the balance back towards <b>fetchall_arrayref()</b>.</p>
<p><i>&quot;fetchall_hashref&quot;</i><i></i></p>

<pre>  $hash_ref = $sth-&gt;fetchall_hashref($key_field);
</pre>
<p>The &quot;fetchall_hashref&quot; method can be used to fetch all the data to be returned from a prepared and executed statement handle. It returns a reference to a hash containing a key for each distinct value of the $key_field column that was fetched. For each key the corresponding value is a reference to a hash containing all the selected columns and their values, as returned by fetchrow_hashref().</p>
<p>If there are no rows to return, &quot;fetchall_hashref&quot; returns a reference to an empty hash. If an error occurs, &quot;fetchall_hashref&quot; returns the data fetched thus far, which may be none. You should check &quot;$sth-&gt;err&quot; afterwards (or use the &quot;RaiseError&quot; attribute) to discover if the data is complete or was truncated due to an error.</p>
<p>The $key_field parameter provides the name of the field that holds the value to be used for the key for the returned hash. For example:</p>

<pre>  $dbh-&gt;{FetchHashKeyName} = 'NAME_lc';
  $sth = $dbh-&gt;prepare(&quot;SELECT FOO, BAR, ID, NAME, BAZ FROM TABLE&quot;);
  $sth-&gt;execute;
  $hash_ref = $sth-&gt;fetchall_hashref('id');
  print &quot;Name for id 42 is $hash_ref-&gt;{42}-&gt;{name}\n&quot;;
</pre>
<p>The $key_field parameter can also be specified as an integer column number (counting from 1). If $key_field doesn't match any column in the statement, as a name first then as a number, then an error is returned.</p>
<p>For queries returning more than one 'key' column, you can specify multiple column names by passing $key_field as a reference to an array containing one or more key column names (or index numbers). For example:</p>

<pre>  $sth = $dbh-&gt;prepare(&quot;SELECT foo, bar, baz FROM table&quot;);
  $sth-&gt;execute;
  $hash_ref = $sth-&gt;fetchall_hashref( [ qw(foo bar) ] );
  print &quot;For foo 42 and bar 38, baz is $hash_ref-&gt;{42}-&gt;{38}-&gt;{baz}\n&quot;;
</pre>
<p>The <b>fetchall_hashref()</b> method is normally used only where the key fields values for each row are unique. If multiple rows are returned with the same values for the key fields then later rows overwrite earlier ones.</p>
<p><i>&quot;more_results&quot;</i><i></i></p>
<p>... not yet documented ...</p>
<p><i>&quot;finish&quot;</i><i></i></p>

<pre>  $rc  = $sth-&gt;finish;
</pre>
<p>Indicate that no more data will be fetched from this statement handle before it is either executed again or destroyed. You almost certainly do <i>not</i> need to call this method.</p>
<p>Adding calls to &quot;finish&quot; after loop that fetches all rows is a common mistake, don't do it, it can mask genuine problems like uncaught fetch errors.</p>
<p>When all the data has been fetched from a &quot;SELECT&quot; statement, the driver will automatically call &quot;finish&quot; for you. So you should <i>not</i> call it explicitly <i>except</i> when you know that you've not fetched all the data from a statement handle <i>and</i> the handle won't be destroyed soon.</p>
<p>The most common example is when you only want to fetch just one row, but in that case the &quot;selectrow_*&quot; methods are usually better anyway.</p>
<p>Consider a query like:</p>

<pre>  SELECT foo FROM table WHERE bar=? ORDER BY baz
</pre>
<p>on a very large table. When executed, the database server will have to use temporary buffer space to store the sorted rows. If, after executing the handle and selecting just a few rows, the handle won't be re-executed for some time and won't be destroyed, the &quot;finish&quot; method can be used to tell the server that the buffer space can be freed.</p>
<p>Calling &quot;finish&quot; resets the &quot;Active&quot; attribute for the statement. It may also make some statement handle attributes (such as &quot;NAME&quot; and &quot;TYPE&quot;) unavailable if they have not already been accessed (and thus cached).</p>
<p>The &quot;finish&quot; method does not affect the transaction status of the database connection. It has nothing to do with transactions. It's mostly an internal &quot;housekeeping&quot; method that is rarely needed. See also &quot;disconnect&quot; and the &quot;Active&quot; attribute.</p>
<p>The &quot;finish&quot; method should have been called &quot;discard_pending_rows&quot;.</p>
<p><i>&quot;rows&quot;</i><i></i></p>

<pre>  $rv = $sth-&gt;rows;
</pre>
<p>Returns the number of rows affected by the last row affecting command, or -1 if the number of rows is not known or not available.</p>
<p>Generally, you can only rely on a row count after a <i>non</i>-&quot;SELECT&quot; &quot;execute&quot; (for some specific operations like &quot;UPDATE&quot; and &quot;DELETE&quot;), or after fetching all the rows of a &quot;SELECT&quot; statement.</p>
<p>For &quot;SELECT&quot; statements, it is generally not possible to know how many rows will be returned except by fetching them all. Some drivers will return the number of rows the application has fetched so far, but others may return -1 until all rows have been fetched. So use of the &quot;rows&quot; method or $DBI::rows with &quot;SELECT&quot; statements is not recommended.</p>
<p>One alternative method to get a row count for a &quot;SELECT&quot; is to execute a &quot;SELECT COUNT(*) FROM ...&quot; SQL statement with the same &quot;...&quot; as your query and then fetch the row count from that.</p>
<p><i>&quot;bind_col&quot;</i><i></i></p>

<pre>  $rc = $sth-&gt;bind_col($column_number, \$var_to_bind);
  $rc = $sth-&gt;bind_col($column_number, \$var_to_bind, \%attr );
  $rc = $sth-&gt;bind_col($column_number, \$var_to_bind, $bind_type );
</pre>
<p>Binds a Perl variable and/or some attributes to an output column (field) of a &quot;SELECT&quot; statement. Column numbers count up from 1. You do not need to bind output columns in order to fetch data. For maximum portability between drivers, <b>bind_col()</b> should be called after <b>execute()</b> and not before. See also &quot;bind_columns&quot; for an example.</p>
<p>The binding is performed at a low level using Perl aliasing. Whenever a row is fetched from the database $var_to_bind appears to be automatically updated simply because it now refers to the same memory location as the corresponding column value. This makes using bound variables very efficient. Binding a tied variable doesn't work, currently.</p>
<p>The &quot;bind_param&quot; method performs a similar, but opposite, function for input variables.</p>
<p><b>Data Types for Column Binding</b></p>
<p>The &quot;\%attr&quot; parameter can be used to hint at the data type formatting the column should have. For example, you can use:</p>

<pre>  $sth-&gt;bind_col(1, undef, { TYPE =&gt; SQL_DATETIME });
</pre>
<p>to specify that you'd like the column (which presumably is some kind of datetime type) to be returned in the standard format for SQL_DATETIME, which is 'YYYY-MM-DD HH:MM:SS', rather than the native formatting the database would normally use.</p>
<p>There's no $var_to_bind in that example to emphasize the point that <b>bind_col()</b> works on the underlying column and not just a particular bound variable.</p>
<p>As a short-cut for the common case, the data type can be passed directly, in place of the &quot;\%attr&quot; hash reference. This example is equivalent to the one above:</p>

<pre>  $sth-&gt;bind_col(1, undef, SQL_DATETIME);
</pre>
<p>The &quot;TYPE&quot; value indicates the standard (non-driver-specific) type for this parameter. To specify the driver-specific type, the driver may support a driver-specific attribute, such as &quot;{ ora_type =&gt; 97 }&quot;.</p>
<p>The SQL_DATETIME and other related constants can be imported using</p>

<pre>  use DBI qw(:sql_types);
</pre>
<p>See &quot;DBI Constants&quot; for more information.</p>
<p>Few drivers support specifying a data type via a &quot;bind_col&quot; call (most will simply ignore the data type). Fewer still allow the data type to be altered once set. If you do set a column type the type should remain sticky through further calls to bind_col for the same column if the type is not overridden (this is important for instance when you are using a slice in fetchall_arrayref).</p>
<p>The TYPE attribute for <b>bind_col()</b> was first specified in DBI 1.41.</p>
<p>From DBI 1.611, drivers can use the &quot;TYPE&quot; attribute to attempt to cast the bound scalar to a perl type which more closely matches &quot;TYPE&quot;. At present DBI supports &quot;SQL_INTEGER&quot;, &quot;SQL_DOUBLE&quot; and &quot;SQL_NUMERIC&quot;. See &quot;sql_type_cast&quot; for details of how types are cast.</p>
<p><b>Other attributes for Column Binding</b></p>
<p>The &quot;\%attr&quot; parameter may also contain the following attributes:</p>
<dl> 
<dt>&quot;StrictlyTyped&quot;</dt> 
<dd>If a &quot;TYPE&quot; attribute is passed to bind_col, then the driver will attempt to change the bound perl scalar to match the type more closely. If the bound value cannot be cast to the requested &quot;TYPE&quot; then by default it is left untouched and no error is generated. If you specify &quot;StrictlyTyped&quot; as 1 and the cast fails, this will generate an error. <p>This attribute was first added in DBI 1.611. When 1.611 was released few drivers actually supported this attribute but DBD::Oracle and DBD::ODBC should from versions 1.24.</p> </dd> 
<dt>&quot;DiscardString&quot;</dt> 
<dd>When the &quot;TYPE&quot; attribute is passed to &quot;bind_col&quot; and the driver successfully casts the bound perl scalar to a non-string type then if &quot;DiscardString&quot; is set to 1, the string portion of the scalar will be discarded. By default, &quot;DiscardString&quot; is not set. <p>This attribute was first added in DBI 1.611. When 1.611 was released few drivers actually supported this attribute but DBD::Oracle and DBD::ODBC should from versions 1.24.</p> </dd>
</dl>
<p><i>&quot;bind_columns&quot;</i><i></i></p>

<pre>  $rc = $sth-&gt;bind_columns(@list_of_refs_to_vars_to_bind);
</pre>
<p>Calls &quot;bind_col&quot; for each column of the &quot;SELECT&quot; statement.</p>
<p>The list of references should have the same number of elements as the number of columns in the &quot;SELECT&quot; statement. If it doesn't then &quot;bind_columns&quot; will bind the elements given, up to the number of columns, and then return an error.</p>
<p>For maximum portability between drivers, <b>bind_columns()</b> should be called after <b>execute()</b> and not before.</p>
<p>For example:</p>

<pre>  $dbh-&gt;{RaiseError} = 1; # do this, or check every call for errors
  $sth = $dbh-&gt;prepare(q{ SELECT region, sales FROM sales_by_region });
  $sth-&gt;execute;
  my ($region, $sales);
  # Bind Perl variables to columns:
  $rv = $sth-&gt;bind_columns(\$region, \$sales);
  # you can also use Perl's \(...) syntax (see perlref docs):
  #     $sth-&gt;bind_columns(\($region, $sales));
  # Column binding is the most efficient way to fetch data
  while ($sth-&gt;fetch) {
      print &quot;$region: $sales\n&quot;;
  }
</pre>
<p>For compatibility with old scripts, the first parameter will be ignored if it is &quot;undef&quot; or a hash reference.</p>
<p>Here's a more fancy example that binds columns to the values <i>inside</i> a hash (thanks to H.Merijn Brand):</p>

<pre>  $sth-&gt;execute;
  my %row;
  $sth-&gt;bind_columns (\( @row{ @{$sth-&gt;{NAME_lc} }} ));
  while ($sth-&gt;fetch) {
      print &quot;$row{region}: $row{sales}\n&quot;;
  }
</pre>
<p>but has a small drawback: If the data has already been fetched, the call to &quot;bind_columns&quot; will flush current values. If you want to bind_columns after you have fetched, you can use:</p>

<pre>  use feature &quot;refaliasing&quot;;
  no warnings &quot;experimental::refaliasing&quot;;
  while (my $row = $sth-&gt;fetchrow_arrayref) {
      \(@$data{ $sth-&gt;{NAME_lc}-&gt;@* }) =  \(@$row);
  }
</pre>
<p>or, with older perl versions:</p>

<pre>  use Data::Alias;
  alias @$data{ $sth-&gt;{NAME_lc}-&gt;@* } =  @$row;
</pre>
<p>This is useful in situations when you have many left joins, but want to join your %$data hash to only subset of fetched values.</p>
<p><i>&quot;dump_results&quot;</i><i></i></p>

<pre>  $rows = $sth-&gt;dump_results($maxlen, $lsep, $fsep, $fh);
</pre>
<p>Fetches all the rows from $sth, calls &quot;DBI::neat_list&quot; for each row, and prints the results to $fh (defaults to &quot;STDOUT&quot;) separated by $lsep (default &quot;\n&quot;). $fsep defaults to &quot;, &quot; and $maxlen defaults to 35.</p>
<p>This method is designed as a handy utility for prototyping and testing queries. Since it uses &quot;neat_list&quot; to format and edit the string for reading by humans, it is not recommended for data transfer applications.</p> <h3>Statement Handle Attributes</h3>
<p>This section describes attributes specific to statement handles. Most of these attributes are read-only.</p>
<p>Changes to these statement handle attributes do not affect any other existing or future statement handles.</p>
<p>Attempting to set or get the value of an unknown attribute generates a warning, except for private driver specific attributes (which all have names starting with a lowercase letter).</p>
<p>Example:</p>

<pre>  ... = $h-&gt;{NUM_OF_FIELDS};    # get/read
</pre>
<p>Some drivers cannot provide valid values for some or all of these attributes until after &quot;$sth-&gt;execute&quot; has been successfully called. Typically the attribute will be &quot;undef&quot; in these situations.</p>
<p>Some attributes, like NAME, are not appropriate to some types of statement, like SELECT. Typically the attribute will be &quot;undef&quot; in these situations.</p>
<p>For drivers which support stored procedures and multiple result sets (see &quot;more_results&quot;) these attributes relate to the <i>current</i> result set.</p>
<p>See also &quot;finish&quot; to learn more about the effect it may have on some attributes.</p>
<p><i>&quot;NUM_OF_FIELDS&quot;</i><i></i></p>
<p>Type: integer, read-only</p>
<p>Number of fields (columns) in the data the prepared statement may return. Statements that don't return rows of data, like &quot;DELETE&quot; and &quot;CREATE&quot; set &quot;NUM_OF_FIELDS&quot; to 0 (though it may be undef in some drivers).</p>
<p><i>&quot;NUM_OF_PARAMS&quot;</i><i></i></p>
<p>Type: integer, read-only</p>
<p>The number of parameters (placeholders) in the prepared statement. See SUBSTITUTION VARIABLES below for more details.</p>
<p><i>&quot;NAME&quot;</i><i></i></p>
<p>Type: array-ref, read-only</p>
<p>Returns a reference to an array of field names for each column. The names may contain spaces but should not be truncated or have any trailing space. Note that the names have the letter case (upper, lower or mixed) as returned by the driver being used. Portable applications should use &quot;NAME_lc&quot; or &quot;NAME_uc&quot;.</p>

<pre>  print &quot;First column name: $sth-&gt;{NAME}-&gt;[0]\n&quot;;
</pre>
<p>Also note that the name returned for (aggregate) functions like count(*) or max(c_foo) is determined by the database server and not by &quot;DBI&quot; or the &quot;DBD&quot; backend.</p>
<p><i>&quot;NAME_lc&quot;</i><i></i></p>
<p>Type: array-ref, read-only</p>
<p>Like &quot;/NAME&quot; but always returns lowercase names.</p>
<p><i>&quot;NAME_uc&quot;</i><i></i></p>
<p>Type: array-ref, read-only</p>
<p>Like &quot;/NAME&quot; but always returns uppercase names.</p>
<p><i>&quot;NAME_hash&quot;</i><i></i></p>
<p>Type: hash-ref, read-only</p>
<p><i>&quot;NAME_lc_hash&quot;</i><i></i></p>
<p>Type: hash-ref, read-only</p>
<p><i>&quot;NAME_uc_hash&quot;</i><i></i></p>
<p>Type: hash-ref, read-only</p>
<p>The &quot;NAME_hash&quot;, &quot;NAME_lc_hash&quot;, and &quot;NAME_uc_hash&quot; attributes return column name information as a reference to a hash.</p>
<p>The keys of the hash are the names of the columns. The letter case of the keys corresponds to the letter case returned by the &quot;NAME&quot;, &quot;NAME_lc&quot;, and &quot;NAME_uc&quot; attributes respectively (as described above).</p>
<p>The value of each hash entry is the perl index number of the corresponding column (counting from 0). For example:</p>

<pre>  $sth = $dbh-&gt;prepare(&quot;select Id, Name from table&quot;);
  $sth-&gt;execute;
  @row = $sth-&gt;fetchrow_array;
  print &quot;Name $row[ $sth-&gt;{NAME_lc_hash}{name} ]\n&quot;;
</pre>
<p><i>&quot;TYPE&quot;</i><i></i></p>
<p>Type: array-ref, read-only</p>
<p>Returns a reference to an array of integer values for each column. The value indicates the data type of the corresponding column.</p>
<p>The values correspond to the international standards (ANSI X3.135 and ISO/IEC 9075) which, in general terms, means ODBC. Driver-specific types that don't exactly match standard types should generally return the same values as an ODBC driver supplied by the makers of the database. That might include private type numbers in ranges the vendor has officially registered with the ISO working group:</p>

<pre>  ftp://sqlstandards.org/SC32/SQL_Registry/
</pre>
<p>Where there's no vendor-supplied ODBC driver to be compatible with, the DBI driver can use type numbers in the range that is now officially reserved for use by the DBI: -9999 to -9000.</p>
<p>All possible values for &quot;TYPE&quot; should have at least one entry in the output of the &quot;type_info_all&quot; method (see &quot;type_info_all&quot;).</p>
<p><i>&quot;PRECISION&quot;</i><i></i></p>
<p>Type: array-ref, read-only</p>
<p>Returns a reference to an array of integer values for each column.</p>
<p>For numeric columns, the value is the maximum number of digits (without considering a sign character or decimal point). Note that the &quot;display size&quot; for floating point types (REAL, FLOAT, DOUBLE) can be up to 7 characters greater than the precision (for the sign + decimal point + the letter E + a sign + 2 or 3 digits).</p>
<p>For any character type column the value is the OCTET_LENGTH, in other words the number of bytes, not characters.</p>
<p>(More recent standards refer to this as COLUMN_SIZE but we stick with PRECISION for backwards compatibility.)</p>
<p><i>&quot;SCALE&quot;</i><i></i></p>
<p>Type: array-ref, read-only</p>
<p>Returns a reference to an array of integer values for each column. NULL (&quot;undef&quot;) values indicate columns where scale is not applicable.</p>
<p><i>&quot;NULLABLE&quot;</i><i></i></p>
<p>Type: array-ref, read-only</p>
<p>Returns a reference to an array indicating the possibility of each column returning a null. Possible values are 0 (or an empty string) = no, 1 = yes, 2 = unknown.</p>

<pre>  print &quot;First column may return NULL\n&quot; if $sth-&gt;{NULLABLE}-&gt;[0];
</pre>
<p><i>&quot;CursorName&quot;</i><i></i></p>
<p>Type: string, read-only</p>
<p>Returns the name of the cursor associated with the statement handle, if available. If not available or if the database driver does not support the &quot;where current of ...&quot; SQL syntax, then it returns &quot;undef&quot;.</p>
<p><i>&quot;Database&quot;</i><i></i></p>
<p>Type: dbh, read-only</p>
<p>Returns the parent $dbh of the statement handle.</p>
<p><i>&quot;Statement&quot;</i><i></i></p>
<p>Type: string, read-only</p>
<p>Returns the statement string passed to the &quot;prepare&quot; method.</p>
<p><i>&quot;ParamValues&quot;</i><i></i></p>
<p>Type: hash ref, read-only</p>
<p>Returns a reference to a hash containing the values currently bound to placeholders. The keys of the hash are the 'names' of the placeholders, typically integers starting at 1. Returns undef if not supported by the driver.</p>
<p>See &quot;ShowErrorStatement&quot; for an example of how this is used.</p>
<p>* Keys:</p>
<p>If the driver supports &quot;ParamValues&quot; but no values have been bound yet then the driver should return a hash with placeholders names in the keys but all the values undef, but some drivers may return a ref to an empty hash because they can't pre-determine the names.</p>
<p>It is possible that the keys in the hash returned by &quot;ParamValues&quot; are not exactly the same as those implied by the prepared statement. For example, DBD::Oracle translates '&quot;?&quot;' placeholders into '&quot;:pN&quot;' where N is a sequence number starting at 1 with a hard limit of 99999.</p>
<p>* Values:</p>
<p>It is possible that the values in the hash returned by &quot;ParamValues&quot; are not <i>exactly</i> the same as those passed to <b>bind_param()</b> or <b>execute()</b>. The driver may have slightly modified values in some way based on the TYPE the value was bound with. For example a floating point value bound as an SQL_INTEGER type may be returned as an integer. The values returned by &quot;ParamValues&quot; can be passed to another <b>bind_param()</b> method with the same TYPE and will be seen by the database as the same value. See also &quot;ParamTypes&quot; below.</p>
<p>The &quot;ParamValues&quot; attribute was added in DBI 1.28.</p>
<p><i>&quot;ParamTypes&quot;</i><i></i></p>
<p>Type: hash ref, read-only</p>
<p>Returns a reference to a hash containing the type information currently bound to placeholders. Returns undef if not supported by the driver.</p>
<p>* Keys:</p>
<p>See &quot;ParamValues&quot; above.</p>
<p>* Values:</p>
<p>The hash values are hashrefs of type information in the same form as that passed to the various <b>bind_param()</b> methods (See &quot;bind_param&quot; for the format and values).</p>
<p>It is possible that the values in the hash returned by &quot;ParamTypes&quot; are not exactly the same as those passed to <b>bind_param()</b> or <b>execute()</b>. Param attributes specified using the abbreviated form, like this:</p>

<pre>    $sth-&gt;bind_param(1, SQL_INTEGER);
</pre>
<p>are returned in the expanded form, as if called like this:</p>

<pre>    $sth-&gt;bind_param(1, { TYPE =&gt; SQL_INTEGER });
</pre>
<p>The driver may have modified the type information in some way based on the bound values, other hints provided by the <b>prepare()</b>'d SQL statement, or alternate type mappings required by the driver or target database system. The driver may also add private keys (with names beginning with the drivers reserved prefix, e.g., odbc_xxx).</p>
<p>* Example:</p>
<p>The keys and values in the returned hash can be passed to the various <b>bind_param()</b> methods to effectively reproduce a previous param binding. For example:</p>

<pre>  # assuming $sth1 is a previously prepared statement handle
  my $sth2 = $dbh-&gt;prepare( $sth1-&gt;{Statement} );
  my $ParamValues = $sth1-&gt;{ParamValues} || {};
  my $ParamTypes  = $sth1-&gt;{ParamTypes}  || {};
  $sth2-&gt;bind_param($_, $ParamValues-&gt;{$_}, $ParamTypes-&gt;{$_})
    for keys %{ {%$ParamValues, %$ParamTypes} };
  $sth2-&gt;execute();
</pre>
<p>The &quot;ParamTypes&quot; attribute was added in DBI 1.49. Implementation is the responsibility of individual drivers; the DBI layer default implementation simply returns undef.</p>
<p><i>&quot;ParamArrays&quot;</i><i></i></p>
<p>Type: hash ref, read-only</p>
<p>Returns a reference to a hash containing the values currently bound to placeholders with &quot;execute_array&quot; or &quot;bind_param_array&quot;. The keys of the hash are the 'names' of the placeholders, typically integers starting at 1. Returns undef if not supported by the driver or no arrays of parameters are bound.</p>
<p>Each key value is an array reference containing a list of the bound parameters for that column.</p>
<p>For example:</p>

<pre>  $sth = $dbh-&gt;prepare(&quot;INSERT INTO staff (id, name) values (?,?)&quot;);
  $sth-&gt;execute_array({},[1,2], ['fred','dave']);
  if ($sth-&gt;{ParamArrays}) {
      foreach $param (keys %{$sth-&gt;{ParamArrays}}) {
          printf &quot;Parameters for %s : %s\n&quot;, $param,
          join(&quot;,&quot;, @{$sth-&gt;{ParamArrays}-&gt;{$param}});
      }
  }
</pre>
<p>It is possible that the values in the hash returned by &quot;ParamArrays&quot; are not <i>exactly</i> the same as those passed to &quot;bind_param_array&quot; or &quot;execute_array&quot;. The driver may have slightly modified values in some way based on the TYPE the value was bound with. For example a floating point value bound as an SQL_INTEGER type may be returned as an integer.</p>
<p>It is also possible that the keys in the hash returned by &quot;ParamArrays&quot; are not exactly the same as those implied by the prepared statement. For example, DBD::Oracle translates '&quot;?&quot;' placeholders into '&quot;:pN&quot;' where N is a sequence number starting at 1 with a hard limit of 99999.</p>
<p><i>&quot;RowsInCache&quot;</i><i></i></p>
<p>Type: integer, read-only</p>
<p>If the driver supports a local row cache for &quot;SELECT&quot; statements, then this attribute holds the number of un-fetched rows in the cache. If the driver doesn't, then it returns &quot;undef&quot;. Note that some drivers pre-fetch rows on execute, whereas others wait till the first fetch.</p>
<p>See also the &quot;RowCacheSize&quot; database handle attribute.</p> <h2>FURTHER INFORMATION</h2> <h3>Catalog Methods</h3>
<p>An application can retrieve metadata information from the DBMS by issuing appropriate queries on the views of the Information Schema. Unfortunately, &quot;INFORMATION_SCHEMA&quot; views are seldom supported by the DBMS. Special methods (catalog methods) are available to return result sets for a small but important portion of that metadata:</p>

<pre>  column_info
  foreign_key_info
  primary_key_info
  table_info
  statistics_info
</pre>
<p>All catalog methods accept arguments in order to restrict the result sets. Passing &quot;undef&quot; to an optional argument does not constrain the search for that argument. However, an empty string ('') is treated as a regular search criteria and will only match an empty value.</p>
<p><b>Note</b>: SQL/CLI and ODBC differ in the handling of empty strings. An empty string will not restrict the result set in SQL/CLI.</p>
<p>Most arguments in the catalog methods accept only <i>ordinary values</i>, e.g. the arguments of primary_key_info(). Such arguments are treated as a literal string, i.e. the case is significant and quote characters are taken literally.</p>
<p>Some arguments in the catalog methods accept <i>search patterns</i> (strings containing '_' and/or '%'), e.g. the $table argument of column_info(). Passing '%' is equivalent to leaving the argument &quot;undef&quot;.</p>
<p><b>Caveat</b>: The underscore ('_') is valid and often used in SQL identifiers. Passing such a value to a search pattern argument may return more rows than expected! To include pattern characters as literals, they must be preceded by an escape character which can be achieved with</p>

<pre>  $esc = $dbh-&gt;get_info( 14 );  # SQL_SEARCH_PATTERN_ESCAPE
  $search_pattern =~ s/([_%])/$esc$1/g;
</pre>
<p>The ODBC and SQL/CLI specifications define a way to change the default behaviour described above: All arguments (except <i>list value arguments</i>) are treated as <i>identifier</i> if the &quot;SQL_ATTR_METADATA_ID&quot; attribute is set to &quot;SQL_TRUE&quot;. <i>Quoted identifiers</i> are very similar to <i>ordinary values</i>, i.e. their body (the string within the quotes) is interpreted literally. <i>Unquoted identifiers</i> are compared in UPPERCASE.</p>
<p>The DBI (currently) does not support the &quot;SQL_ATTR_METADATA_ID&quot; attribute, i.e. it behaves like an ODBC driver where &quot;SQL_ATTR_METADATA_ID&quot; is set to &quot;SQL_FALSE&quot;.</p> <h3>Transactions</h3>
<p>Transactions are a fundamental part of any robust database system. They protect against errors and database corruption by ensuring that sets of related changes to the database take place in atomic (indivisible, all-or-nothing) units.</p>
<p>This section applies to databases that support transactions and where &quot;AutoCommit&quot; is off. See &quot;AutoCommit&quot; for details of using &quot;AutoCommit&quot; with various types of databases.</p>
<p>The recommended way to implement robust transactions in Perl applications is to enable &quot;RaiseError&quot; and catch the error that's 'thrown' as an exception. For example, using Try::Tiny:</p>

<pre>  use Try::Tiny;
  $dbh-&gt;{AutoCommit} = 0;  # enable transactions, if possible
  $dbh-&gt;{RaiseError} = 1;
  try {
      foo(...)        # do lots of work here
      bar(...)        # including inserts
      baz(...)        # and updates
      $dbh-&gt;commit;   # commit the changes if we get this far
  } catch {
      warn &quot;Transaction aborted because $_&quot;; # Try::Tiny copies $@ into $_
      # now rollback to undo the incomplete changes
      # but do it in an eval{} as it may also fail
      eval { $dbh-&gt;rollback };
      # add other application on-error-clean-up code here
  };
</pre>
<p>If the &quot;RaiseError&quot; attribute is not set, then DBI calls would need to be manually checked for errors, typically like this:</p>

<pre>  $h-&gt;method(@args) or die $h-&gt;errstr;
</pre>
<p>With &quot;RaiseError&quot; set, the DBI will automatically &quot;die&quot; if any DBI method call on that handle (or a child handle) fails, so you don't have to test the return value of each method call. See &quot;RaiseError&quot; for more details.</p>
<p>A major advantage of the &quot;eval&quot; approach is that the transaction will be properly rolled back if <i>any</i> code (not just DBI calls) in the inner application dies for any reason. The major advantage of using the &quot;$h-&gt;{RaiseError}&quot; attribute is that all DBI calls will be checked automatically. Both techniques are strongly recommended.</p>
<p>After calling &quot;commit&quot; or &quot;rollback&quot; many drivers will not let you fetch from a previously active &quot;SELECT&quot; statement handle that's a child of the same database handle. A typical way round this is to connect the the database twice and use one connection for &quot;SELECT&quot; statements.</p>
<p>See &quot;AutoCommit&quot; and &quot;disconnect&quot; for other important information about transactions.</p> <h3>Handling BLOB / LONG / Memo Fields</h3>
<p>Many databases support &quot;blob&quot; (binary large objects), &quot;long&quot;, or similar datatypes for holding very long strings or large amounts of binary data in a single field. Some databases support variable length long values over 2,000,000,000 bytes in length.</p>
<p>Since values of that size can't usually be held in memory, and because databases can't usually know in advance the length of the longest long that will be returned from a &quot;SELECT&quot; statement (unlike other data types), some special handling is required.</p>
<p>In this situation, the value of the &quot;$h-&gt;{LongReadLen}&quot; attribute is used to determine how much buffer space to allocate when fetching such fields. The &quot;$h-&gt;{LongTruncOk}&quot; attribute is used to determine how to behave if a fetched value can't fit into the buffer.</p>
<p>See the description of &quot;LongReadLen&quot; for more information.</p>
<p>When trying to insert long or binary values, placeholders should be used since there are often limits on the maximum size of an &quot;INSERT&quot; statement and the &quot;quote&quot; method generally can't cope with binary data. See &quot;Placeholders and Bind Values&quot;.</p> <h3>Simple Examples</h3>
<p>Here's a complete example program to select and fetch some data:</p>

<pre>  my $data_source = &quot;dbi::DriverName:db_name&quot;;
  my $dbh = DBI-&gt;connect($data_source, $user, $password)
      or die &quot;Can't connect to $data_source: $DBI::errstr&quot;;
  my $sth = $dbh-&gt;prepare( q{
          SELECT name, phone
          FROM mytelbook
  }) or die &quot;Can't prepare statement: $DBI::errstr&quot;;
  my $rc = $sth-&gt;execute
      or die &quot;Can't execute statement: $DBI::errstr&quot;;
  print &quot;Query will return $sth-&gt;{NUM_OF_FIELDS} fields.\n\n&quot;;
  print &quot;Field names: @{ $sth-&gt;{NAME} }\n&quot;;
  while (($name, $phone) = $sth-&gt;fetchrow_array) {
      print &quot;$name: $phone\n&quot;;
  }
  # check for problems which may have terminated the fetch early
  die $sth-&gt;errstr if $sth-&gt;err;
  $dbh-&gt;disconnect;
</pre>
<p>Here's a complete example program to insert some data from a file. (This example uses &quot;RaiseError&quot; to avoid needing to check each call).</p>

<pre>  my $dbh = DBI-&gt;connect(&quot;dbi:DriverName:db_name&quot;, $user, $password, {
      RaiseError =&gt; 1, AutoCommit =&gt; 0
  });
  my $sth = $dbh-&gt;prepare( q{
      INSERT INTO table (name, phone) VALUES (?, ?)
  });
  open FH, &quot;&lt;phone.csv&quot; or die &quot;Unable to open phone.csv: $!&quot;;
  while (&lt;FH&gt;) {
      chomp;
      my ($name, $phone) = split /,/;
      $sth-&gt;execute($name, $phone);
  }
  close FH;
  $dbh-&gt;commit;
  $dbh-&gt;disconnect;
</pre>
<p>Here's how to convert fetched NULLs (undefined values) into empty strings:</p>

<pre>  while($row = $sth-&gt;fetchrow_arrayref) {
    # this is a fast and simple way to deal with nulls:
    $_ //= '' for @$row;
    print &quot;@$row\n&quot;;
  }
</pre>
<p>The &quot;q{...}&quot; style quoting used in these examples avoids clashing with quotes that may be used in the SQL statement. Use the double-quote like &quot;qq{...}&quot; operator if you want to interpolate variables into the string. See &quot;Quote and Quote-like Operators&quot; in perlop for more details.</p> <h3>Threads and Thread Safety</h3>
<p>Perl 5.7 and later support a new threading model called iThreads. (The old &quot;5.005 style&quot; threads are not supported by the DBI.)</p>
<p>In the iThreads model each thread has its own copy of the perl interpreter. When a new thread is created the original perl interpreter is 'cloned' to create a new copy for the new thread.</p>
<p>If the DBI and drivers are loaded and handles created before the thread is created then it will get a cloned copy of the DBI, the drivers and the handles.</p>
<p>However, the internal pointer data within the handles will refer to the DBI and drivers in the original interpreter. Using those handles in the new interpreter thread is not safe, so the DBI detects this and croaks on any method call using handles that don't belong to the current thread (except for DESTROY).</p>
<p>Because of this (possibly temporary) restriction, newly created threads must make their own connections to the database. Handles can't be shared across threads.</p>
<p>But BEWARE, some underlying database APIs (the code the DBD driver uses to talk to the database, often supplied by the database vendor) are not thread safe. If it's not thread safe, then allowing more than one thread to enter the code at the same time may cause subtle/serious problems. In some cases allowing more than one thread to enter the code, even if <i>not</i> at the same time, can cause problems. You have been warned.</p>
<p>Using DBI with perl threads is not yet recommended for production environments. For more information see &lt;https://www.perlmonks.org/index.pl?node_id=288022&gt;</p> <h3>Signal Handling and Canceling Operations</h3>
<p>[The following only applies to systems with unix-like signal handling. I'd welcome additions for other systems, especially Windows.]</p>
<p>Beginning in perl 5.8.0 perl implements 'safe' signal handling if your system has the POSIX <b>sigaction()</b> routine. Now when a signal is delivered perl just makes a note of it but does <i>not</i> run the %SIG handler. The handling is 'deferred' until a 'safe' moment.</p>
<p>Although this change made signal handling safe, it also lead to a problem with signals being deferred for longer than you'd like. If a signal arrived while executing a system call, such as waiting for data on a network connection, the signal is noted and then the system call that was executing returns with an EINTR error code to indicate that it was interrupted. All fine so far.</p>
<p>The problem comes when the code that made the system call sees the EINTR code and decides it's going to call it again. Perl doesn't do that, but database code sometimes does. If that happens then the signal handler doesn't get called until later. Maybe much later.</p>
<p>Fortunately there are ways around this which we'll discuss below. Unfortunately they make signals unsafe again.</p>
<p>The two most common uses of signals in relation to the DBI are for canceling operations when the user types Ctrl-C (interrupt), and for implementing a timeout using alarm() and $SIG{ALRM}.</p>
<dl> 
<dt>Cancel</dt> 
<dd>The DBI provides a &quot;cancel&quot; method for statement handles. The &quot;cancel&quot; method should abort the current operation and is designed to be called from a signal handler. For example:  <pre>  $SIG{INT} = sub { $sth-&gt;cancel };
    </pre> <p>However, few drivers implement this (the DBI provides a default method that just returns &quot;undef&quot;) and, even if implemented, there is still a possibility that the statement handle, and even the parent database handle, will not be usable afterwards.</p> <p>If &quot;cancel&quot; returns true, then it has successfully invoked the database engine's own cancel function. If it returns false, then &quot;cancel&quot; failed. If it returns &quot;undef&quot;, then the database driver does not have cancel implemented - very few do.</p> </dd> 
<dt>Timeout</dt> 
<dd>The traditional way to implement a timeout is to set $SIG{ALRM} to refer to some code that will be executed when an ALRM signal arrives and then to call alarm($seconds) to schedule an ALRM signal to be delivered $seconds in the future. For example:  <pre>  my $failed;
  eval {
    local $SIG{ALRM} = sub { die &quot;TIMEOUT\n&quot; }; # N.B. \n required
    eval {
      alarm($seconds);
      ... code to execute with timeout here (which may die) ...
      1;
    } or $failed = 1;
    # outer eval catches alarm that might fire JUST before this alarm(0)
    alarm(0);  # cancel alarm (if code ran fast)
    die &quot;$@&quot; if $failed;
    1;
  } or $failed = 1;
  if ( $failed ) {
    if ( defined $@ and $@ eq &quot;TIMEOUT\n&quot; ) { ... }
    else { ... } # some other error
  }
    </pre> <p>The first (outer) eval is used to avoid the unlikely but possible chance that the &quot;code to execute&quot; dies and the alarm fires before it is cancelled. Without the outer eval, if this happened your program will die if you have no ALRM handler or a non-local alarm handler will be called.</p> <p>Unfortunately, as described above, this won't always work as expected, depending on your perl version and the underlying database code.</p> <p>With Oracle for instance (DBD::Oracle), if the system which hosts the database is down the DBI-&gt;<b>connect()</b> call will hang for several minutes before returning an error.</p> </dd>
</dl>
<p>The solution on these systems is to use the POSIX::sigaction() routine to gain low level access to how the signal handler is installed.</p>
<p>The code would look something like this (for the DBD-Oracle <b>connect()</b>):</p>

<pre>   use POSIX qw(:signal_h);
   my $mask = POSIX::SigSet-&gt;new( SIGALRM ); # signals to mask in the handler
   my $action = POSIX::SigAction-&gt;new(
       sub { die &quot;connect timeout\n&quot; },        # the handler code ref
       $mask,
       # not using (perl 5.8.2 and later) 'safe' switch or sa_flags
   );
   my $oldaction = POSIX::SigAction-&gt;new();
   sigaction( SIGALRM, $action, $oldaction );
   my $dbh;
   my $failed;
   eval {
      eval {
        alarm(5); # seconds before time out
        $dbh = DBI-&gt;connect(&quot;dbi:Oracle:$dsn&quot; ... );
        1;
      } or $failed = 1;
      alarm(0); # cancel alarm (if connect worked fast)
      die &quot;$@\n&quot; if $failed; # connect died
      1;
   } or $failed = 1;
   sigaction( SIGALRM, $oldaction );  # restore original signal handler
   if ( $failed ) {
     if ( defined $@ and $@ eq &quot;connect timeout\n&quot; ) {...}
     else { # connect died }
   }
</pre>
<p>See previous example for the reasoning around the double eval.</p>
<p>Similar techniques can be used for canceling statement execution.</p>
<p>Unfortunately, this solution is somewhat messy.</p>
<p>For a cleaner implementation that works across perl versions, see Lincoln Baxter's Sys::SigAction module at Sys::SigAction. The documentation for Sys::SigAction includes an longer discussion of this problem, and a DBD::Oracle test script.</p>
<p>Be sure to read all the signal handling sections of the perlipc manual.</p>
<p>And finally, two more points to keep firmly in mind. Firstly, remember that what we've done here is essentially revert to old style <i>unsafe</i> handling of these signals. So do as little as possible in the handler. Ideally just <b>die()</b>. Secondly, the handles in use at the time the signal is handled may not be safe to use afterwards.</p> <h3>Subclassing the DBI</h3>
<p>DBI can be subclassed and extended just like any other object oriented module. Before we talk about how to do that, it's important to be clear about the various DBI classes and how they work together.</p>
<p>By default &quot;$dbh = DBI-&gt;connect(...)&quot; returns a $dbh blessed into the &quot;DBI::db&quot; class. And the &quot;$dbh-&gt;prepare&quot; method returns an $sth blessed into the &quot;DBI::st&quot; class (actually it simply changes the last four characters of the calling handle class to be &quot;::st&quot;).</p>
<p>The leading '&quot;DBI&quot;' is known as the 'root class' and the extra '&quot;::db&quot;' or '&quot;::st&quot;' are the 'handle type suffixes'. If you want to subclass the DBI you'll need to put your overriding methods into the appropriate classes. For example, if you want to use a root class of &quot;MySubDBI&quot; and override the <b>do()</b>, <b>prepare()</b> and <b>execute()</b> methods, then your <b>do()</b> and <b>prepare()</b> methods should be in the &quot;MySubDBI::db&quot; class and the <b>execute()</b> method should be in the &quot;MySubDBI::st&quot; class.</p>
<p>To setup the inheritance hierarchy the @ISA variable in &quot;MySubDBI::db&quot; should include &quot;DBI::db&quot; and the @ISA variable in &quot;MySubDBI::st&quot; should include &quot;DBI::st&quot;. The &quot;MySubDBI&quot; root class itself isn't currently used for anything visible and so, apart from setting @ISA to include &quot;DBI&quot;, it can be left empty.</p>
<p>So, having put your overriding methods into the right classes, and setup the inheritance hierarchy, how do you get the DBI to use them? You have two choices, either a static method call using the name of your subclass:</p>

<pre>  $dbh = MySubDBI-&gt;connect(...);
</pre>
<p>or specifying a &quot;RootClass&quot; attribute:</p>

<pre>  $dbh = DBI-&gt;connect(..., { RootClass =&gt; 'MySubDBI' });
</pre>
<p>If both forms are used then the attribute takes precedence.</p>
<p>The only differences between the two are that using an explicit RootClass attribute will a) make the DBI automatically attempt to load a module by that name if the class doesn't exist, and b) won't call your <b>MySubDBI::connect()</b> method, if you have one.</p>
<p>When subclassing is being used then, after a successful new connect, the DBI-&gt;connect method automatically calls:</p>

<pre>  $dbh-&gt;connected($dsn, $user, $pass, \%attr);
</pre>
<p>The default method does nothing. The call is made just to simplify any post-connection setup that your subclass may want to perform. The parameters are the same as passed to DBI-&gt;connect. If your subclass supplies a connected method, it should be part of the MySubDBI::db package.</p>
<p>One more thing to note: you must let the DBI do the handle creation. If you want to override the <b>connect()</b> method in your *::dr class then it must still call SUPER::connect to get a $dbh to work with. Similarly, an overridden <b>prepare()</b> method in *::db must still call SUPER::prepare to get a $sth. If you try to create your own handles using <b>bless()</b> then you'll find the DBI will reject them with an &quot;is not a DBI handle (has no magic)&quot; error.</p>
<p>Here's a brief example of a DBI subclass. A more thorough example can be found in <i>t/subclass.t</i> in the DBI distribution.</p>

<pre>  package MySubDBI;
  use strict;
  use DBI;
  our @ISA = qw(DBI);
  package MySubDBI::db;
  our @ISA = qw(DBI::db);
  sub prepare {
    my ($dbh, @args) = @_;
    my $sth = $dbh-&gt;SUPER::prepare(@args)
        or return;
    $sth-&gt;{private_mysubdbi_info} = { foo =&gt; 'bar' };
    return $sth;
  }
  package MySubDBI::st;
  our @ISA = qw(DBI::st);
  sub fetch {
    my ($sth, @args) = @_;
    my $row = $sth-&gt;SUPER::fetch(@args)
        or return;
    do_something_magical_with_row_data($row)
        or return $sth-&gt;set_err(1234, &quot;The magic failed&quot;, undef, &quot;fetch&quot;);
    return $row;
  }
</pre>
<p>When calling a SUPER::method that returns a handle, be careful to check the return value before trying to do other things with it in your overridden method. This is especially important if you want to set a hash attribute on the handle, as Perl's autovivification will bite you by (in)conveniently creating an unblessed hashref, which your method will then return with usually baffling results later on like the error &quot;dbih_getcom handle HASH(0xa4451a8) is not a DBI handle (has no magic&quot;. It's best to check right after the call and return undef immediately on error, just like DBI would and just like the example above.</p>
<p>If your method needs to record an error it should call the <b>set_err()</b> method with the error code and error string, as shown in the example above. The error code and error string will be recorded in the handle and available via &quot;$h-&gt;err&quot; and $DBI::errstr etc. The <b>set_err()</b> method always returns an undef or empty list as appropriate. Since your method should nearly always return an undef or empty list as soon as an error is detected it's handy to simply return what <b>set_err()</b> returns, as shown in the example above.</p>
<p>If the handle has &quot;RaiseError&quot;, &quot;PrintError&quot;, or &quot;HandleError&quot; etc. set then the <b>set_err()</b> method will honour them. This means that if &quot;RaiseError&quot; is set then <b>set_err()</b> won't return in the normal way but will 'throw an exception' that can be caught with an &quot;eval&quot; block.</p>
<p>You can stash private data into DBI handles via &quot;$h-&gt;{private_..._*}&quot;. See the entry under &quot;ATTRIBUTES COMMON TO ALL HANDLES&quot; for info and important caveats.</p> <h3>Memory Leaks</h3>
<p>When tracking down memory leaks using tools like Devel::Leak you'll find that some DBI internals are reported as 'leaking' memory. This is very unlikely to be a real leak. The DBI has various caches to improve performance and the apparent leaks are simply the normal operation of these caches.</p>
<p>The most frequent sources of the apparent leaks are &quot;ChildHandles&quot;, &quot;prepare_cached&quot; and &quot;connect_cached&quot;.</p>
<p>For example http://stackoverflow.com/questions/13338308/perl-dbi-memory-leak</p>
<p>Given how widely the DBI is used, you can rest assured that if a new release of the DBI did have a real leak it would be discovered, reported, and fixed immediately. The leak you're looking for is probably elsewhere. Good luck!</p> <h2>TRACING</h2>
<p>The DBI has a powerful tracing mechanism built in. It enables you to see what's going on 'behind the scenes', both within the DBI and the drivers you're using.</p> <h3>Trace Settings</h3>
<p>Which details are written to the trace output is controlled by a combination of a <i>trace level</i>, an integer from 0 to 15, and a set of <i>trace flags</i> that are either on or off. Together these are known as the <i>trace settings</i> and are stored together in a single integer. For normal use you only need to set the trace level, and generally only to a value between 1 and 4.</p>
<p>Each handle has its own trace settings, and so does the DBI. When you call a method the DBI merges the handles settings into its own for the duration of the call: the trace flags of the handle are OR'd into the trace flags of the DBI, and if the handle has a higher trace level then the DBI trace level is raised to match it. The previous DBI trace settings are restored when the called method returns.</p> <h3>Trace Levels</h3>
<p>Trace <i>levels</i> are as follows:</p>

<pre>  0 - Trace disabled.
  1 - Trace top-level DBI method calls returning with results or errors.
  2 - As above, adding tracing of top-level method entry with parameters.
  3 - As above, adding some high-level information from the driver
      and some internal information from the DBI.
  4 - As above, adding more detailed information from the driver.
      This is the first level to trace all the rows being fetched.
  5 to 15 - As above but with more and more internal information.
</pre>
<p>Trace level 1 is best for a simple overview of what's happening. Trace levels 2 thru 4 a good choice for general purpose tracing. Levels 5 and above are best reserved for investigating a specific problem, when you need to see &quot;inside&quot; the driver and DBI.</p>
<p>The trace output is detailed and typically very useful. Much of the trace output is formatted using the &quot;neat&quot; function, so strings in the trace output may be edited and truncated by that function.</p> <h3>Trace Flags</h3>
<p>Trace <i>flags</i> are used to enable tracing of specific activities within the DBI and drivers. The DBI defines some trace flags and drivers can define others. DBI trace flag names begin with a capital letter and driver specific names begin with a lowercase letter, as usual.</p>
<p>Currently the DBI defines these trace flags:</p>

<pre>  ALL - turn on all DBI and driver flags (not recommended)
  SQL - trace SQL statements executed
        (not yet implemented in DBI but implemented in some DBDs)
  CON - trace connection process
  ENC - trace encoding (unicode translations etc)
        (not yet implemented in DBI but implemented in some DBDs)
  DBD - trace only DBD messages
        (not implemented by all DBDs yet)
  TXN - trace transactions
        (not implemented in all DBDs yet)
</pre>
<p>The &quot;parse_trace_flags&quot; and &quot;parse_trace_flag&quot; methods are used to convert trace flag names into the corresponding integer bit flags.</p> <h3>Enabling Trace</h3>
<p>The &quot;$h-&gt;trace&quot; method sets the trace settings for a handle and &quot;DBI-&gt;trace&quot; does the same for the DBI.</p>
<p>In addition to the &quot;trace&quot; method, you can enable the same trace information, and direct the output to a file, by setting the &quot;DBI_TRACE&quot; environment variable before starting Perl. See &quot;DBI_TRACE&quot; for more information.</p>
<p>Finally, you can set, or get, the trace settings for a handle using the &quot;TraceLevel&quot; attribute.</p>
<p>All of those methods use <b>parse_trace_flags()</b> and so allow you set both the trace level and multiple trace flags by using a string containing the trace level and/or flag names separated by vertical bar (&quot;&quot;|&quot;&quot;) or comma (&quot;&quot;,&quot;&quot;) characters. For example:</p>

<pre>  local $h-&gt;{TraceLevel} = &quot;3|SQL|foo&quot;;
</pre> <h3>Trace Output</h3>
<p>Initially trace output is written to &quot;STDERR&quot;. Both the &quot;$h-&gt;trace&quot; and &quot;DBI-&gt;trace&quot; methods take an optional $trace_file parameter, which may be either the name of a file to be opened by DBI in append mode, or a reference to an existing writable (possibly layered) filehandle. If $trace_file is a filename, and can be opened in append mode, or $trace_file is a writable filehandle, then <i>all</i> trace output (currently including that from other handles) is redirected to that file. A warning is generated if $trace_file can't be opened or is not writable.</p>
<p>Further calls to <b>trace()</b> without $trace_file do not alter where the trace output is sent. If $trace_file is undefined, then trace output is sent to &quot;STDERR&quot; and, if the prior trace was opened with $trace_file as a filename, the previous trace file is closed; if $trace_file was a filehandle, the filehandle is <b>not</b> closed.</p>
<p><b>NOTE</b>: If $trace_file is specified as a filehandle, the filehandle should not be closed until all DBI operations are completed, or the application has reset the trace file via another call to trace() that changes the trace file.</p> <h3>Tracing to Layered Filehandles</h3>
<p><b>NOTE</b>:</p>
<dl> 
<dt>•</dt> 
<dd>Tied filehandles are not currently supported, as tie operations are not available to the PerlIO methods used by the DBI.</dd>
</dl>
<p>Perl provides the ability to layer various &quot;disciplines&quot; on an open filehandle via the PerlIO module.</p>
<p>A simple example of using PerlIO layers is to use a scalar as the output:</p>

<pre>    my $scalar = '';
    open( my $fh, &quot;+&gt;:scalar&quot;, \$scalar );
    $dbh-&gt;trace( 2, $fh );
</pre>
<p>Now all trace output is simply appended to $scalar.</p>
<p>A more complex application of tracing to a layered filehandle is the use of a custom layer (<i>Refer to </i>Perlio::via <i>for details</i> <i>on creating custom PerlIO layers.</i>). Consider an application with the following logger module:</p>

<pre>    package MyFancyLogger;
    sub new
    {
        my $self = {};
        my $fh;
        open $fh, '&gt;', 'fancylog.log';
        $self-&gt;{_fh} = $fh;
        $self-&gt;{_buf} = '';
        return bless $self, shift;
    }
    sub log
    {
        my $self = shift;
        return unless exists $self-&gt;{_fh};
        my $fh = $self-&gt;{_fh};
        $self-&gt;{_buf} .= shift;
    #
    # DBI feeds us pieces at a time, so accumulate a complete line
    # before outputting
    #
        print $fh &quot;At &quot;, scalar localtime(), ':', $self-&gt;{_buf}, &quot;\n&quot; and
        $self-&gt;{_buf} = ''
            if $self-&gt;{_buf}=~tr/\n//;
    }
    sub close {
        my $self = shift;
        return unless exists $self-&gt;{_fh};
        my $fh = $self-&gt;{_fh};
        print $fh &quot;At &quot;, scalar localtime(), ':', $self-&gt;{_buf}, &quot;\n&quot; and
        $self-&gt;{_buf} = ''
            if $self-&gt;{_buf};
        close $fh;
        delete $self-&gt;{_fh};
    }
    1;
</pre>
<p>To redirect DBI traces to this logger requires creating a package for the layer:</p>

<pre>    package PerlIO::via::MyFancyLogLayer;
    sub PUSHED
    {
        my ($class,$mode,$fh) = @_;
        my $logger;
        return bless \$logger,$class;
    }
    sub OPEN {
        my ($self, $path, $mode, $fh) = @_;
        #
        # $path is actually our logger object
        #
        $$self = $path;
        return 1;
    }
    sub WRITE
    {
        my ($self, $buf, $fh) = @_;
        $$self-&gt;log($buf);
        return length($buf);
    }
    sub CLOSE {
        my $self = shift;
        $$self-&gt;close();
        return 0;
    }
    1;
</pre>
<p>The application can then cause DBI traces to be routed to the logger using</p>

<pre>    use PerlIO::via::MyFancyLogLayer;
    open my $fh, '&gt;:via(MyFancyLogLayer)', MyFancyLogger-&gt;new();
    $dbh-&gt;trace('SQL', $fh);
</pre>
<p>Now all trace output will be processed by MyFancyLogger's <b>log()</b> method.</p> <h3>Trace Content</h3>
<p>Many of the values embedded in trace output are formatted using the <b>neat()</b> utility function. This means they may be quoted, sanitized, and possibly truncated if longer than $DBI::neat_maxlen. See &quot;neat&quot; for more details.</p> <h3>Tracing Tips</h3>
<p>You can add tracing to your own application code using the &quot;trace_msg&quot; method.</p>
<p>It can sometimes be handy to compare trace files from two different runs of the same script. However using a tool like &quot;diff&quot; on the original log output doesn't work well because the trace file is full of object addresses that may differ on each run.</p>
<p>The DBI includes a handy utility called dbilogstrip that can be used to 'normalize' the log content. It can be used as a filter like this:</p>

<pre>    DBI_TRACE=2 perl yourscript.pl ...args1... 2&gt;&amp;1 | dbilogstrip &gt; dbitrace1.log
    DBI_TRACE=2 perl yourscript.pl ...args2... 2&gt;&amp;1 | dbilogstrip &gt; dbitrace2.log
    diff -u dbitrace1.log dbitrace2.log
</pre>
<p>See dbilogstrip for more information.</p> <h2>DBI ENVIRONMENT VARIABLES</h2>
<p>The DBI module recognizes a number of environment variables, but most of them should not be used most of the time. It is better to be explicit about what you are doing to avoid the need for environment variables, especially in a web serving system where web servers are stingy about which environment variables are available.</p> <h3>DBI_DSN</h3>
<p>The DBI_DSN environment variable is used by DBI-&gt;connect if you do not specify a data source when you issue the connect. It should have a format such as &quot;dbi:Driver:databasename&quot;.</p> <h3>DBI_DRIVER</h3>
<p>The DBI_DRIVER environment variable is used to fill in the database driver name in DBI-&gt;connect if the data source string starts &quot;dbi::&quot; (thereby omitting the driver). If DBI_DSN omits the driver name, DBI_DRIVER can fill the gap.</p> <h3>DBI_AUTOPROXY</h3>
<p>The DBI_AUTOPROXY environment variable takes a string value that starts &quot;dbi:Proxy:&quot; and is typically followed by &quot;hostname=...;port=...&quot;. It is used to alter the behaviour of DBI-&gt;connect. For full details, see DBI::Proxy documentation.</p> <h3>DBI_USER</h3>
<p>The DBI_USER environment variable takes a string value that is used as the user name if the DBI-&gt;connect call is given undef (as distinct from an empty string) as the username argument. Be wary of the security implications of using this.</p> <h3>DBI_PASS</h3>
<p>The DBI_PASS environment variable takes a string value that is used as the password if the DBI-&gt;connect call is given undef (as distinct from an empty string) as the password argument. Be extra wary of the security implications of using this.</p> <h3>DBI_DBNAME (obsolete)</h3>
<p>The DBI_DBNAME environment variable takes a string value that is used only when the obsolescent style of DBI-&gt;connect (with driver name as fourth parameter) is used, and when no value is provided for the first (database name) argument.</p> <h3>DBI_TRACE</h3>
<p>The DBI_TRACE environment variable specifies the global default trace settings for the DBI at startup. Can also be used to direct trace output to a file. When the DBI is loaded it does:</p>

<pre>  DBI-&gt;trace(split /=/, $ENV{DBI_TRACE}, 2) if $ENV{DBI_TRACE};
</pre>
<p>So if &quot;DBI_TRACE&quot; contains an &quot;&quot;=&quot;&quot; character then what follows it is used as the name of the file to append the trace to.</p>
<p>output appended to that file. If the name begins with a number followed by an equal sign (&quot;=&quot;), then the number and the equal sign are stripped off from the name, and the number is used to set the trace level. For example:</p>

<pre>  DBI_TRACE=1=dbitrace.log perl your_test_script.pl
</pre>
<p>On Unix-like systems using a Bourne-like shell, you can do this easily on the command line:</p>

<pre>  DBI_TRACE=2 perl your_test_script.pl
</pre>
<p>See &quot;TRACING&quot; for more information.</p> <h3>PERL_DBI_DEBUG (obsolete)</h3>
<p>An old variable that should no longer be used; equivalent to DBI_TRACE.</p> <h3>DBI_PROFILE</h3>
<p>The DBI_PROFILE environment variable can be used to enable profiling of DBI method calls. See DBI::Profile for more information.</p> <h3>DBI_PUREPERL</h3>
<p>The DBI_PUREPERL environment variable can be used to enable the use of DBI::PurePerl. See DBI::PurePerl for more information.</p> <h2>WARNING AND ERROR MESSAGES</h2> <h3>Fatal Errors</h3>
<dl> 
<dt>Can't call method &quot;prepare&quot; without a package or object reference</dt> 
<dd>The $dbh handle you're using to call &quot;prepare&quot; is probably undefined because the preceding &quot;connect&quot; failed. You should always check the return status of DBI methods, or use the &quot;RaiseError&quot; attribute.</dd> 
<dt>Can't call method &quot;execute&quot; without a package or object reference</dt> 
<dd>The $sth handle you're using to call &quot;execute&quot; is probably undefined because the preceding &quot;prepare&quot; failed. You should always check the return status of DBI methods, or use the &quot;RaiseError&quot; attribute.</dd> 
<dt>DBI/DBD internal version mismatch</dt> 
<dd>The DBD driver module was built with a different version of DBI than the one currently being used. You should rebuild the DBD module under the current version of DBI. <p>(Some rare platforms require &quot;static linking&quot;. On those platforms, there may be an old DBI or DBD driver version actually embedded in the Perl executable being used.)</p> </dd> 
<dt>DBD driver has not implemented the AutoCommit attribute</dt> 
<dd>The DBD driver implementation is incomplete. Consult the author.</dd> 
<dt>Can't [sg]et %s-&gt;{%s}: unrecognised attribute</dt> 
<dd>You attempted to set or get an unknown attribute of a handle. Make sure you have spelled the attribute name correctly; case is significant (e.g., &quot;Autocommit&quot; is not the same as &quot;AutoCommit&quot;).</dd>
</dl> <h2>Pure-Perl DBI</h2>
<p>A pure-perl emulation of the DBI is included in the distribution for people using pure-perl drivers who, for whatever reason, can't install the compiled DBI. See DBI::PurePerl.</p> <h2>SEE ALSO</h2> <h3>Driver and Database Documentation</h3>
<p>Refer to the documentation for the DBD driver that you are using.</p>
<p>Refer to the SQL Language Reference Manual for the database engine that you are using.</p> <h3>ODBC and SQL/CLI Standards Reference Information</h3>
<p>More detailed information about the semantics of certain DBI methods that are based on ODBC and SQL/CLI standards is available on-line via microsoft.com, for ODBC, and www.jtc1sc32.org for the SQL/CLI standard:</p>

<pre> DBI method        ODBC function     SQL/CLI Working Draft
 ----------        -------------     ---------------------
 column_info       SQLColumns        Page 124
 foreign_key_info  SQLForeignKeys    Page 163
 get_info          SQLGetInfo        Page 214
 primary_key_info  SQLPrimaryKeys    Page 254
 table_info        SQLTables         Page 294
 type_info         SQLGetTypeInfo    Page 239
 statistics_info   SQLStatistics
</pre>
<p>To find documentation on the ODBC function you can use the MSDN search facility at:</p>

<pre>    http://msdn.microsoft.com/Search
</pre>
<p>and search for something like &quot;SQLColumns returns&quot;.</p>
<p>And for SQL/CLI standard information on SQLColumns you'd read page 124 of the (very large) SQL/CLI Working Draft available from:</p>

<pre>  http://jtc1sc32.org/doc/N0701-0750/32N0744T.pdf
</pre> <h3>Standards Reference Information</h3>
<p>A hyperlinked, browsable version of the BNF syntax for SQL92 (plus Oracle 7 SQL and PL/SQL) is available here:</p>

<pre>  http://cui.unige.ch/db-research/Enseignement/analyseinfo/SQL92/BNFindex.html
</pre>
<p>You can find more information about SQL standards online by searching for the appropriate standard names and numbers. For example, searching for &quot;ANSI/ISO/IEC International Standard (IS) Database Language SQL - Part 1: SQL/Framework&quot; you'll find a copy at:</p>

<pre>  ftp://ftp.iks-jena.de/mitarb/lutz/standards/sql/ansi-iso-9075-1-1999.pdf
</pre> <h3>Books and Articles</h3>
<p>Programming the Perl DBI, by Alligator Descartes and Tim Bunce. &lt;http://books.perl.org/book/154&gt;</p>
<p>Programming Perl 3rd Ed. by Larry Wall, Tom Christiansen &amp; Jon Orwant. &lt;http://books.perl.org/book/134&gt;</p>
<p>Learning Perl by Randal Schwartz. &lt;http://books.perl.org/book/101&gt;</p>
<p>Details of many other books related to perl can be found at &lt;http://books.perl.org&gt;</p> <h3>Perl Modules</h3>
<p>Index of DBI related modules available from CPAN:</p>

<pre> L&lt;https://metacpan.org/search?q=DBD%3A%3A&gt;
 L&lt;https://metacpan.org/search?q=DBIx%3A%3A&gt;
 L&lt;https://metacpan.org/search?q=DBI&gt;
</pre>
<p>For a good comparison of RDBMS-OO mappers and some OO-RDBMS mappers (including Class::DBI, Alzabo, and DBIx::RecordSet in the former category and Tangram and SPOPS in the latter) see the Perl Object-Oriented Persistence project pages at:</p>

<pre> http://poop.sourceforge.net
</pre>
<p>A similar page for Java toolkits can be found at:</p>

<pre> http://c2.com/cgi-bin/wiki?ObjectRelationalToolComparison
</pre> <h3>Mailing List</h3>
<p>The <i>dbi-users</i> mailing list is the primary means of communication among users of the DBI and its related modules. For details send email to:</p>

<pre> L&lt;dbi-users-help@perl.org&gt;
</pre>
<p>There are typically between 700 and 900 messages per month. You have to subscribe in order to be able to post. However you can opt for a 'post-only' subscription.</p>
<p>Mailing list archives (of variable quality) are held at:</p>

<pre> http://groups.google.com/groups?group=perl.dbi.users
 http://www.xray.mpe.mpg.de/mailing-lists/dbi/
 http://www.mail-archive.com/dbi-users%40perl.org/
</pre> <h3>Assorted Related Links</h3>
<p>The DBI &quot;Home Page&quot;:</p>

<pre> http://dbi.perl.org/
</pre>
<p>Other DBI related links:</p>

<pre> http://www.perlmonks.org/?node=DBI%20recipes
 http://www.perlmonks.org/?node=Speeding%20up%20the%20DBI
</pre>
<p>Other database related links:</p>

<pre> http://www.connectionstrings.com/
</pre>
<p>Security, especially the &quot;SQL Injection&quot; attack:</p>

<pre> http://bobby-tables.com/
 http://online.securityfocus.com/infocus/1644
</pre> <h3>FAQ</h3>
<p>See &lt;http://dbi.perl.org/support/&gt;</p> <h2>AUTHORS</h2>
<p>DBI by Tim Bunce (1994-2024), The DBI developer group (2024..)</p>
<p>This pod text by Tim Bunce, J. Douglas Dunlop, Jonathan Leffler and others. Perl by Larry Wall and the &quot;perl5-porters&quot;.</p> <h2>COPYRIGHT</h2>
<p>The DBI module is Copyright (c) 1994-2024 Tim Bunce. Ireland. The DBI developer group (2024-2024) All rights reserved.</p>
<p>You may distribute under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl 5.12.0 README file.</p> <h2>SUPPORT / WARRANTY</h2>
<p>The DBI is free Open Source software. IT COMES WITHOUT WARRANTY OF ANY KIND.</p> <h3>Support</h3>
<p>My consulting company, Data Plan Services, offers annual and multi-annual support contracts for the DBI. These provide sustained support for DBI development, and sustained value for you in return. Contact me for details.</p> <h3>Sponsor Enhancements</h3>
<p>If your company would benefit from a specific new DBI feature, please consider sponsoring its development. Work is performed rapidly, and usually on a fixed-price payment-on-delivery basis. Contact me for details.</p>
<p>Using such targeted financing allows you to contribute to DBI development, and rapidly get something specific and valuable in return.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>The creator: Tim Bunce!</p>
<p>I would like to acknowledge the valuable contributions of the many people Tim has worked with on the DBI project, especially in the early years (1992-1994). In no particular order: Kevin Stock, Buzz Moschetti, Kurt Andersen, Ted Lemon, William Hails, Garth Kennedy, Michael Peppler, Neil S. Briscoe, Jeff Urlwin, David J. Hughes, Jeff Stander, Forrest D Whitcher, Larry Wall, Jeff Fried, Roy Johnson, Paul Hudson, Georg Rehfeld, Steve Sizemore, Ron Pool, Jon Meek, Tom Christiansen, Steve Baumgarten, Randal Schwartz, and a whole lot more.</p>
<p>Then, of course, there are the poor souls who have struggled through untold and undocumented obstacles to actually implement DBI drivers. Among their ranks are Jochen Wiedmann, Alligator Descartes, Jonathan Leffler, Jeff Urlwin, Michael Peppler, Henrik Tougaard, Edwin Pratomo, Davide Migliavacca, Jan Pazdziora, Peter Haworth, Edmund Mergl, Steve Williams, Thomas Lowery, and Phlip Plumlee. Without them, the DBI would not be the practical reality it is today. I'm also especially grateful to Alligator Descartes for starting work on the first edition of the &quot;Programming the Perl DBI&quot; book and letting me jump on board.</p>
<p>The DBI and DBD::Oracle were originally developed while I was Technical Director (CTO) of the Paul Ingram Group in the UK. So I'd especially like to thank Paul for his generosity and vision in supporting this work for many years.</p>
<p>A couple of specific DBI features have been sponsored by enlightened companies:</p>
<p>The development of the <b>swap_inner_handle()</b> method was sponsored by BizRate.com</p>
<p>The development of DBD::Gofer and related modules was sponsored by Shopzilla.com (https::connexity.com).</p>
<p>After the release of version 1.643, the development was lead by H.Merijn Brand with the help of the DBI team. Thanks to all that added issues, did Pull Requests or helped in any way to keep the DBI healthy.</p> <h2>CONTRIBUTING</h2>
<p>As you can see above, many people have contributed to the DBI and drivers in many ways over many years.</p>
<p>If you'd like to help then see <i>CONTRIBUTING.md</i>.</p>
<p>If you'd like the DBI to do something new or different then a good way to make that happen is to do it yourself and send me a patch to the source code that shows the changes. (But read &quot;Speak before you patch&quot; below.)</p> <h3>Browsing the source code repository</h3>
<p>Use https://github.com/perl5-dbi/dbi</p> <h3>How to create a patch using Git</h3>
<p>The DBI source code is maintained using Git. To access the source you'll need to install a Git client. Then, to get the source code, do:</p>

<pre>  git clone https://github.com/perl5-dbi/dbi.git DBI-git
</pre>
<p>The source code will now be available in the new subdirectory &quot;DBI-git&quot;.</p>
<p>When you want to synchronize later, issue the command</p>

<pre>  git pull --all
</pre>
<p>Make your changes, test them, test them again until everything passes. If there are no tests for the new feature you added or a behaviour change, the change should include a new test. Then commit the changes. Either use</p>

<pre>  git gui
</pre>
<p>or</p>

<pre>  git commit -a -m 'Message to my changes'
</pre>
<p>If you get any conflicts reported you'll need to fix them first.</p>
<p>Then generate the patch file to be mailed:</p>

<pre>  git format-patch -1 --attach
</pre>
<p>which will create a file 0001-*.patch (where * relates to the commit message). Read the patch file, as a sanity check, and then email it to dbi-dev@perl.org.</p>
<p>If you have a github &lt;https://github.com&gt; account, you can also fork the repository, commit your changes to the forked repository and then do a pull request.</p> <h3>How to create a patch without Git</h3>
<p>Unpack a fresh copy of the distribution:</p>

<pre>  wget http://cpan.metacpan.org/authors/id/T/TI/TIMB/DBI-1.627.tar.gz
  tar xfz DBI-1.627.tar.gz
</pre>
<p>Rename the newly created top level directory:</p>

<pre>  mv DBI-1.627 DBI-1.627.your_foo
</pre>
<p>Edit the contents of DBI-1.627.your_foo/* till it does what you want.</p>
<p>Test your changes and then remove all temporary files:</p>

<pre>  make test &amp;&amp; make distclean
</pre>
<p>Go back to the directory you originally unpacked the distribution:</p>

<pre>  cd ..
</pre>
<p>Unpack <i>another</i> copy of the original distribution you started with:</p>

<pre>  tar xfz DBI-1.627.tar.gz
</pre>
<p>Then create a patch file by performing a recursive &quot;diff&quot; on the two top level directories:</p>

<pre>  diff -purd DBI-1.627 DBI-1.627.your_foo &gt; DBI-1.627.your_foo.patch
</pre> <h3>Speak before you patch</h3>
<p>For anything non-trivial or possibly controversial it's a good idea to discuss (on dbi-dev@perl.org) the changes you propose before actually spending time working on them. Otherwise you run the risk of them being rejected because they don't fit into some larger plans you may not be aware of.</p>
<p>You can also reach the developers on IRC (chat). If they are on-line, the most likely place to talk to them is the #dbi channel on irc.perl.org</p> <h2>TRANSLATIONS</h2>
<p>A German translation of this manual (possibly slightly out of date) is available, thanks to O'Reilly, at:</p>

<pre>  http://www.oreilly.de/catalog/perldbiger/
</pre> <h2>OTHER RELATED WORK AND PERL MODULES</h2>
<dl> 
<dt>Apache::DBI</dt> 
<dd>To be used with the Apache daemon together with an embedded Perl interpreter like &quot;mod_perl&quot;. Establishes a database connection which remains open for the lifetime of the HTTP daemon. This way the CGI connect and disconnect for every database access becomes superfluous.</dd> 
<dt>SQL Parser</dt> 
<dd>See also the SQL::Statement module, SQL parser and engine.</dd>
</dl> <h2>TODO</h2> <h3>Documentation</h3>
<p>These entries are still to be written:</p>
<dl> 
<dt>DBIf_TRACE_CON</dt> 
 
<dt>DBIf_TRACE_DBD</dt> 
 
<dt>DBIf_TRACE_ENC</dt> 
 
<dt>DBIf_TRACE_SQL</dt> 
 
<dt>DBIf_TRACE_TXN</dt> 
 
<dt>DBIpp_cm_XX</dt> 
 
<dt>DBIpp_cm_br</dt> 
 
<dt>DBIpp_cm_cs</dt> 
 
<dt>DBIpp_cm_dd</dt> 
 
<dt>DBIpp_cm_dw</dt> 
 
<dt>DBIpp_cm_hs</dt> 
 
<dt>DBIpp_ph_XX</dt> 
 
<dt>DBIpp_ph_cn</dt> 
 
<dt>DBIpp_ph_cs</dt> 
 
<dt>DBIpp_ph_qm</dt> 
 
<dt>DBIpp_ph_sp</dt> 
 
<dt>DBIpp_st_XX</dt> 
 
<dt>DBIpp_st_bs</dt> 
 
<dt>DBIpp_st_qq</dt> 
 
<dt>SQL_ALL_TYPES</dt> 
 
<dt>SQL_ARRAY</dt> 
 
<dt>SQL_ARRAY_LOCATOR</dt> 
 
<dt>SQL_BIGINT</dt> 
 
<dt>SQL_BINARY</dt> 
 
<dt>SQL_BIT</dt> 
 
<dt>SQL_BLOB</dt> 
 
<dt>SQL_BLOB_LOCATOR</dt> 
 
<dt>SQL_BOOLEAN</dt> 
 
<dt>SQL_CHAR</dt> 
 
<dt>SQL_CLOB</dt> 
 
<dt>SQL_CLOB_LOCATOR</dt> 
 
<dt>SQL_CURSOR_DYNAMIC</dt> 
 
<dt>SQL_CURSOR_FORWARD_ONLY</dt> 
 
<dt>SQL_CURSOR_KEYSET_DRIVEN</dt> 
 
<dt>SQL_CURSOR_STATIC</dt> 
 
<dt>SQL_CURSOR_TYPE_DEFAULT</dt> 
 
<dt>SQL_DATE</dt> 
 
<dt>SQL_DATETIME</dt> 
 
<dt>SQL_DECIMAL</dt> 
 
<dt>SQL_DOUBLE</dt> 
 
<dt>SQL_FLOAT</dt> 
 
<dt>SQL_GUID</dt> 
 
<dt>SQL_INTEGER</dt> 
 
<dt>SQL_INTERVAL</dt> 
 
<dt>SQL_INTERVAL_DAY</dt> 
 
<dt>SQL_INTERVAL_DAY_TO_HOUR</dt> 
 
<dt>SQL_INTERVAL_DAY_TO_MINUTE</dt> 
 
<dt>SQL_INTERVAL_DAY_TO_SECOND</dt> 
 
<dt>SQL_INTERVAL_HOUR</dt> 
 
<dt>SQL_INTERVAL_HOUR_TO_MINUTE</dt> 
 
<dt>SQL_INTERVAL_HOUR_TO_SECOND</dt> 
 
<dt>SQL_INTERVAL_MINUTE</dt> 
 
<dt>SQL_INTERVAL_MINUTE_TO_SECOND</dt> 
 
<dt>SQL_INTERVAL_MONTH</dt> 
 
<dt>SQL_INTERVAL_SECOND</dt> 
 
<dt>SQL_INTERVAL_YEAR</dt> 
 
<dt>SQL_INTERVAL_YEAR_TO_MONTH</dt> 
 
<dt>SQL_LONGVARBINARY</dt> 
 
<dt>SQL_LONGVARCHAR</dt> 
 
<dt>SQL_MULTISET</dt> 
 
<dt>SQL_MULTISET_LOCATOR</dt> 
 
<dt>SQL_NUMERIC</dt> 
 
<dt>SQL_REAL</dt> 
 
<dt>SQL_REF</dt> 
 
<dt>SQL_ROW</dt> 
 
<dt>SQL_SMALLINT</dt> 
 
<dt>SQL_TIME</dt> 
 
<dt>SQL_TIMESTAMP</dt> 
 
<dt>SQL_TINYINT</dt> 
 
<dt>SQL_TYPE_DATE</dt> 
 
<dt>SQL_TYPE_TIME</dt> 
 
<dt>SQL_TYPE_TIMESTAMP</dt> 
 
<dt>SQL_TYPE_TIMESTAMP_WITH_TIMEZONE</dt> 
 
<dt>SQL_TYPE_TIME_WITH_TIMEZONE</dt> 
 
<dt>SQL_UDT</dt> 
 
<dt>SQL_UDT_LOCATOR</dt> 
 
<dt>SQL_UNKNOWN_TYPE</dt> 
 
<dt>SQL_VARBINARY</dt> 
 
<dt>SQL_VARCHAR</dt> 
 
<dt>SQL_WCHAR</dt> 
 
<dt>SQL_WLONGVARCHAR</dt> 
 
<dt>SQL_WVARCHAR</dt> 
 
<dt>connect_test_perf</dt> 
 
<dt>constant</dt> 
 
<dt>dbi_profile</dt> 
 
<dt>dbi_profile_merge</dt> 
 
<dt>dbi_profile_merge_nodes</dt> 
 
<dt>dbi_time</dt> 
 
<dt>disconnect_all</dt> 
 
<dt>driver_prefix</dt> 
 
<dt>dump_dbd_registry</dt> 
 
<dt>dump_handle</dt> 
 
<dt>init_rootclass</dt> 
 
<dt>install_driver</dt> 
 
<dt>installed_methods</dt> 
 
<dt>setup_driver</dt> 

</dl>
