---
title: "SQL::Abstract(3)"
name: "sql-abstract"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-abstract/"
description: "SQL::Abstract – Generate SQL from Perl data structures"
---

<p>SQL::Abstract – Generate SQL from Perl data structures</p> <h2>SYNOPSIS</h2>
<pre><code>    use SQL::Abstract;
    my $sql = SQL::Abstract-&gt;new;
    my($stmt, @bind) = $sql-&gt;select($source, \@fields, \%where, $order);
    my($stmt, @bind) = $sql-&gt;insert($table, \%fieldvals || \@values);
    my($stmt, @bind) = $sql-&gt;update($table, \%fieldvals, \%where);
    my($stmt, @bind) = $sql-&gt;delete($table, \%where);
    # Then, use these in your DBI statements
    my $sth = $dbh-&gt;prepare($stmt);
    $sth-&gt;execute(@bind);
    # Just generate the WHERE clause
    my($stmt, @bind) = $sql-&gt;where(\%where, $order);
    # Return values in the same order, for hashed queries
    # See PERFORMANCE section for more details
    my @bind = $sql-&gt;values(\%fieldvals);</code></pre><h2>DESCRIPTION</h2>
<p>This module was inspired by the excellent DBIx::Abstract. However, in using that module I found that what I really wanted to do was generate SQL, but still retain complete control over my statement handles and use the DBI interface. So, I set out to create an abstract SQL generation module.</p>
<p>While based on the concepts used by DBIx::Abstract, there are several important differences, especially when it comes to WHERE clauses. I have modified the concepts used to make the SQL easier to generate from Perl data structures and, IMO, more intuitive. The underlying idea is for this module to do what you mean, based on the data structures you provide it. The big advantage is that you don't have to modify your code every time your data changes, as this module figures it out.</p>
<p>To begin with, an SQL INSERT is as easy as just specifying a hash of &quot;key=value&quot; pairs:</p>

<pre>    my %data = (
        name =&gt; 'Jimbo Bobson',
        phone =&gt; '123-456-7890',
        address =&gt; '42 Sister Lane',
        city =&gt; 'St. Louis',
        state =&gt; 'Louisiana',
    );
</pre>
<p>The SQL can then be generated with this:</p>

<pre>    my($stmt, @bind) = $sql-&gt;insert('people', \%data);
</pre>
<p>Which would give you something like this:</p>

<pre>    $stmt = &quot;INSERT INTO people
                    (address, city, name, phone, state)
                    VALUES (?, ?, ?, ?, ?)&quot;;
    @bind = ('42 Sister Lane', 'St. Louis', 'Jimbo Bobson',
             '123-456-7890', 'Louisiana');
</pre>
<p>These are then used directly in your DBI code:</p>

<pre>    my $sth = $dbh-&gt;prepare($stmt);
    $sth-&gt;execute(@bind);
</pre> <h3>Inserting and Updating Arrays</h3>
<p>If your database has array types (like for example Postgres), activate the special option &quot;array_datatypes =&gt; 1&quot; when creating the &quot;SQL::Abstract&quot; object. Then you may use an arrayref to insert and update database array types:</p>

<pre>    my $sql = SQL::Abstract-&gt;new(array_datatypes =&gt; 1);
    my %data = (
        planets =&gt; [qw/Mercury Venus Earth Mars/]
    );
    my($stmt, @bind) = $sql-&gt;insert('solar_system', \%data);
</pre>
<p>This results in:</p>

<pre>    $stmt = &quot;INSERT INTO solar_system (planets) VALUES (?)&quot;
    @bind = (['Mercury', 'Venus', 'Earth', 'Mars']);
</pre> <h3>Inserting and Updating SQL</h3>
<p>In order to apply SQL functions to elements of your %data you may specify a reference to an arrayref for the given hash value. For example, if you need to execute the Oracle &quot;to_date&quot; function on a value, you can say something like this:</p>

<pre>    my %data = (
        name =&gt; 'Bill',
        date_entered =&gt; \[ &quot;to_date(?,'MM/DD/YYYY')&quot;, &quot;03/02/2003&quot; ],
    );
</pre>
<p>The first value in the array is the actual SQL. Any other values are optional and would be included in the bind values array. This gives you:</p>

<pre>    my($stmt, @bind) = $sql-&gt;insert('people', \%data);
    $stmt = &quot;INSERT INTO people (name, date_entered)
                VALUES (?, to_date(?,'MM/DD/YYYY'))&quot;;
    @bind = ('Bill', '03/02/2003');
</pre>
<p>An UPDATE is just as easy, all you change is the name of the function:</p>

<pre>    my($stmt, @bind) = $sql-&gt;update('people', \%data);
</pre>
<p>Notice that your %data isn't touched; the module will generate the appropriately quirky SQL for you automatically. Usually you'll want to specify a WHERE clause for your UPDATE, though, which is where handling %where hashes comes in handy...</p> <h3>Complex where statements</h3>
<p>This module can generate pretty complicated WHERE statements easily. For example, simple &quot;key=value&quot; pairs are taken to mean equality, and if you want to see if a field is within a set of values, you can use an arrayref. Let's say we wanted to SELECT some data based on this criteria:</p>

<pre>    my %where = (
       requestor =&gt; 'inna',
       worker =&gt; ['nwiger', 'rcwe', 'sfz'],
       status =&gt; { '!=', 'completed' }
    );
    my($stmt, @bind) = $sql-&gt;select('tickets', '*', \%where);
</pre>
<p>The above would give you something like this:</p>

<pre>    $stmt = &quot;SELECT * FROM tickets WHERE
                ( requestor = ? ) AND ( status != ? )
                AND ( worker = ? OR worker = ? OR worker = ? )&quot;;
    @bind = ('inna', 'completed', 'nwiger', 'rcwe', 'sfz');
</pre>
<p>Which you could then use in DBI code like so:</p>

<pre>    my $sth = $dbh-&gt;prepare($stmt);
    $sth-&gt;execute(@bind);
</pre>
<p>Easy, eh?</p> <h2>METHODS</h2>
<p>The methods are simple. There's one for every major SQL operation, and a constructor you use first. The arguments are specified in a similar order for each method (table, then fields, then a where clause) to try and simplify things.</p> <h3>new(option =&gt; 'value')</h3>
<p>The &quot;new()&quot; function takes a list of options and values, and returns a new <b>SQL::Abstract</b> object which can then be used to generate SQL through the methods below. The options accepted are:</p>
<dl> 
<dt>case</dt> 
<dd>If set to 'lower', then SQL will be generated in all lowercase. By default SQL is generated in &quot;textbook&quot; case meaning something like:  <pre>    SELECT a_field FROM a_table WHERE some_field LIKE '%someval%'
    </pre> <p>Any setting other than 'lower' is ignored.</p> </dd> 
<dt>cmp</dt> 
<dd>This determines what the default comparison operator is. By default it is &quot;=&quot;, meaning that a hash like this:  <pre>    %where = (name =&gt; 'nwiger', email =&gt; 'nate@wiger.org');
    </pre> <p>Will generate SQL like this:</p>  <pre>    WHERE name = 'nwiger' AND email = 'nate@wiger.org'
    </pre> <p>However, you may want loose comparisons by default, so if you set &quot;cmp&quot; to &quot;like&quot; you would get SQL such as:</p>  <pre>    WHERE name like 'nwiger' AND email like 'nate@wiger.org'
    </pre> <p>You can also override the comparison on an individual basis - see the huge section on &quot;WHERE CLAUSES&quot; at the bottom.</p> </dd> 
<dt>sqltrue, sqlfalse</dt> 
<dd>Expressions for inserting boolean values within SQL statements. By default these are &quot;1=1&quot; and &quot;1=0&quot;. They are used by the special operators &quot;-in&quot; and &quot;-not_in&quot; for generating correct SQL even when the argument is an empty array (see below).</dd> 
<dt>logic</dt> 
<dd>This determines the default logical operator for multiple WHERE statements in arrays or hashes. If absent, the default logic is &quot;or&quot; for arrays, and &quot;and&quot; for hashes. This means that a WHERE array of the form:  <pre>    @where = (
        event_date =&gt; {'&gt;=', '2/13/99'},
        event_date =&gt; {'&lt;=', '4/24/03'},
    );
    </pre> <p>will generate SQL like this:</p>  <pre>    WHERE event_date &gt;= '2/13/99' OR event_date &lt;= '4/24/03'
    </pre> <p>This is probably not what you want given this query, though (look at the dates). To change the &quot;OR&quot; to an &quot;AND&quot;, simply specify:</p>  <pre>    my $sql = SQL::Abstract-&gt;new(logic =&gt; 'and');
    </pre> <p>Which will change the above &quot;WHERE&quot; to:</p>  <pre>    WHERE event_date &gt;= '2/13/99' AND event_date &lt;= '4/24/03'
    </pre> <p>The logic can also be changed locally by inserting a modifier in front of an arrayref:</p>  <pre>    @where = (-and =&gt; [event_date =&gt; {'&gt;=', '2/13/99'},
                       event_date =&gt; {'&lt;=', '4/24/03'} ]);
    </pre> <p>See the &quot;WHERE CLAUSES&quot; section for explanations.</p> </dd> 
<dt>convert</dt> 
<dd>This will automatically convert comparisons using the specified SQL function for both column and value. This is mostly used with an argument of &quot;upper&quot; or &quot;lower&quot;, so that the SQL will have the effect of case-insensitive &quot;searches&quot;. For example, this:  <pre>    $sql = SQL::Abstract-&gt;new(convert =&gt; 'upper');
    %where = (keywords =&gt; 'MaKe iT CAse inSeNSItive');
    </pre> <p>Will turn out the following SQL:</p>  <pre>    WHERE upper(keywords) like upper('MaKe iT CAse inSeNSItive')
    </pre> <p>The conversion can be &quot;upper()&quot;, &quot;lower()&quot;, or any other SQL function that can be applied symmetrically to fields (actually <b>SQL::Abstract</b> does not validate this option; it will just pass through what you specify verbatim).</p> </dd> 
<dt>bindtype</dt> 
<dd>This is a kludge because many databases suck. For example, you can't just bind values using DBI's &quot;execute()&quot; for Oracle &quot;CLOB&quot; or &quot;BLOB&quot; fields. Instead, you have to use &quot;bind_param()&quot;:  <pre>    $sth-&gt;bind_param(1, 'reg data');
    $sth-&gt;bind_param(2, $lots, {ora_type =&gt; ORA_CLOB});
    </pre> <p>The problem is, <b>SQL::Abstract</b> will normally just return a @bind array, which loses track of which field each slot refers to. Fear not.</p> <p>If you specify &quot;bindtype&quot; in new, you can determine how @bind is returned. Currently, you can specify either &quot;normal&quot; (default) or &quot;columns&quot;. If you specify &quot;columns&quot;, you will get an array that looks like this:</p>  <pre>    my $sql = SQL::Abstract-&gt;new(bindtype =&gt; 'columns');
    my($stmt, @bind) = $sql-&gt;insert(...);
    @bind = (
        [ 'column1', 'value1' ],
        [ 'column2', 'value2' ],
        [ 'column3', 'value3' ],
    );
    </pre> <p>You can then iterate through this manually, using DBI's &quot;bind_param()&quot;.</p>  <pre>    $sth-&gt;prepare($stmt);
    my $i = 1;
    for (@bind) {
        my($col, $data) = @$_;
        if ($col eq 'details' || $col eq 'comments') {
            $sth-&gt;bind_param($i, $data, {ora_type =&gt; ORA_CLOB});
        } elsif ($col eq 'image') {
            $sth-&gt;bind_param($i, $data, {ora_type =&gt; ORA_BLOB});
        } else {
            $sth-&gt;bind_param($i, $data);
        }
        $i++;
    }
    $sth-&gt;execute;      # execute without @bind now
    </pre> <p>Now, why would you still use <b>SQL::Abstract</b> if you have to do this crap? Basically, the advantage is still that you don't have to care which fields are or are not included. You could wrap that above &quot;for&quot; loop in a simple sub called &quot;bind_fields()&quot; or something and reuse it repeatedly. You still get a layer of abstraction over manual SQL specification.</p> <p>Note that if you set &quot;bindtype&quot; to &quot;columns&quot;, the &quot;\[ $sql, @bind ]&quot; construct (see &quot;Literal SQL with placeholders and bind values (subqueries)&quot;) will expect the bind values in this format.</p> </dd> 
<dt>quote_char</dt> 
<dd>This is the character that a table or column name will be quoted with. By default this is an empty string, but you could set it to the character &quot;`&quot;, to generate SQL like this:  <pre>  SELECT `a_field` FROM `a_table` WHERE `some_field` LIKE '%someval%'
    </pre> <p>Alternatively, you can supply an array ref of two items, the first being the left hand quote character, and the second the right hand quote character. For example, you could supply &quot;['[',']']&quot; for SQL Server 2000 compliant quotes that generates SQL like this:</p>  <pre>  SELECT [a_field] FROM [a_table] WHERE [some_field] LIKE '%someval%'
    </pre> <p>Quoting is useful if you have tables or columns names that are reserved words in your database's SQL dialect.</p> </dd> 
<dt>escape_char</dt> 
<dd>This is the character that will be used to escape &quot;quote_char&quot;s appearing in an identifier before it has been quoted. <p>The parameter default in case of a single &quot;quote_char&quot; character is the quote character itself.</p> <p>When opening-closing-style quoting is used (&quot;quote_char&quot; is an arrayref) this parameter defaults to the <b>closing (right)</b> &quot;quote_char&quot;. Occurrences of the <b>opening (left)</b> &quot;quote_char&quot; within the identifier are currently left untouched. The default for opening-closing-style quotes may change in future versions, thus you are <b>strongly encouraged</b> to specify the escape character explicitly.</p> </dd> 
<dt>name_sep</dt> 
<dd>This is the character that separates a table and column name. It is necessary to specify this when the &quot;quote_char&quot; option is selected, so that tables and column names can be individually quoted like this:  <pre>  SELECT `table`.`one_field` FROM `table` WHERE `table`.`other_field` = 1
    </pre> </dd> 
<dt>injection_guard</dt> 
<dd>A regular expression &quot;qr/.../&quot; that is applied to any &quot;-function&quot; and unquoted column name specified in a query structure. This is a safety mechanism to avoid injection attacks when mishandling user input e.g.:  <pre>  my %condition_as_column_value_pairs = get_values_from_user();
  $sqla-&gt;select( ... , \%condition_as_column_value_pairs );
    </pre> <p>If the expression matches an exception is thrown. Note that literal SQL supplied via &quot;\'...'&quot; or &quot;\['...']&quot; is <b>not</b> checked in any way.</p> <p>Defaults to checking for &quot;;&quot; and the &quot;GO&quot; keyword (TransactSQL)</p> </dd> 
<dt>array_datatypes</dt> 
<dd>When this option is true, arrayrefs in INSERT or UPDATE are interpreted as array datatypes and are passed directly to the DBI layer. When this option is false, arrayrefs are interpreted as literal SQL, just like refs to arrayrefs (but this behavior is for backwards compatibility; when writing new queries, use the &quot;reference to arrayref&quot; syntax for literal SQL).</dd> 
<dt>special_ops</dt> 
<dd>Takes a reference to a list of &quot;special operators&quot; to extend the syntax understood by SQL::Abstract. See section &quot;SPECIAL OPERATORS&quot; for details.</dd> 
<dt>unary_ops</dt> 
<dd>Takes a reference to a list of &quot;unary operators&quot; to extend the syntax understood by SQL::Abstract. See section &quot;UNARY OPERATORS&quot; for details.</dd>
</dl> <h3>insert($table, \@values || \%fieldvals, \%options)</h3>
<p>This is the simplest function. You simply give it a table name and either an arrayref of values or hashref of field/value pairs. It returns an SQL INSERT statement and a list of bind values. See the sections on &quot;Inserting and Updating Arrays&quot; and &quot;Inserting and Updating SQL&quot; for information on how to insert with those data types.</p>
<p>The optional &quot;\%options&quot; hash reference may contain additional options to generate the insert SQL. Currently supported options are:</p>
<dl> 
<dt>returning</dt> 
<dd>Takes either a scalar of raw SQL fields, or an array reference of field names, and adds on an SQL &quot;RETURNING&quot; statement at the end. This allows you to return data generated by the insert statement (such as row IDs) without performing another &quot;SELECT&quot; statement. Note, however, this is not part of the SQL standard and may not be supported by all database engines.</dd>
</dl> <h3>update($table, \%fieldvals, \%where, \%options)</h3>
<p>This takes a table, hashref of field/value pairs, and an optional hashref WHERE clause. It returns an SQL UPDATE function and a list of bind values. See the sections on &quot;Inserting and Updating Arrays&quot; and &quot;Inserting and Updating SQL&quot; for information on how to insert with those data types.</p>
<p>The optional &quot;\%options&quot; hash reference may contain additional options to generate the update SQL. Currently supported options are:</p>
<dl> 
<dt>returning</dt> 
<dd>See the &quot;returning&quot; option to insert.</dd>
</dl> <h3>select($source, $fields, $where, $order)</h3>
<p>This returns a SQL SELECT statement and associated list of bind values, as specified by the arguments:</p>
<dl> 
<dt>$source</dt> 
<dd>Specification of the 'FROM' part of the statement. The argument can be either a plain scalar (interpreted as a table name, will be quoted), or an arrayref (interpreted as a list of table names, joined by commas, quoted), or a scalarref (literal SQL, not quoted).</dd> 
<dt>$fields</dt> 
<dd>Specification of the list of fields to retrieve from the source. The argument can be either an arrayref (interpreted as a list of field names, will be joined by commas and quoted), or a plain scalar (literal SQL, not quoted). Please observe that this API is not as flexible as that of the first argument $source, for backwards compatibility reasons.</dd> 
<dt>$where</dt> 
<dd>Optional argument to specify the WHERE part of the query. The argument is most often a hashref, but can also be an arrayref or plain scalar -- see section WHERE clause for details.</dd> 
<dt>$order</dt> 
<dd>Optional argument to specify the ORDER BY part of the query. The argument can be a scalar, a hashref or an arrayref -- see section ORDER BY clause for details.</dd>
</dl> <h3>delete($table, \%where, \%options)</h3>
<p>This takes a table name and optional hashref WHERE clause. It returns an SQL DELETE statement and list of bind values.</p>
<p>The optional &quot;\%options&quot; hash reference may contain additional options to generate the delete SQL. Currently supported options are:</p>
<dl> 
<dt>returning</dt> 
<dd>See the &quot;returning&quot; option to insert.</dd>
</dl> <h3>where(\%where, $order)</h3>
<p>This is used to generate just the WHERE clause. For example, if you have an arbitrary data structure and know what the rest of your SQL is going to look like, but want an easy way to produce a WHERE clause, use this. It returns an SQL WHERE clause and list of bind values.</p> <h3>values(\%data)</h3>
<p>This just returns the values from the hash %data, in the same order that would be returned from any of the other above queries. Using this allows you to markedly speed up your queries if you are affecting lots of rows. See below under the &quot;PERFORMANCE&quot; section.</p> <h3>generate($any, 'number', $of, \@data, $struct, \%types)</h3>
<p>Warning: This is an experimental method and subject to change.</p>
<p>This returns arbitrarily generated SQL. It's a really basic shortcut. It will return two different things, depending on return context:</p>

<pre>    my($stmt, @bind) = $sql-&gt;generate('create table', \$table, \@fields);
    my $stmt_and_val = $sql-&gt;generate('create table', \$table, \@fields);
</pre>
<p>These would return the following:</p>

<pre>    # First calling form
    $stmt = &quot;CREATE TABLE test (?, ?)&quot;;
    @bind = (field1, field2);
    # Second calling form
    $stmt_and_val = &quot;CREATE TABLE test (field1, field2)&quot;;
</pre>
<p>Depending on what you're trying to do, it's up to you to choose the correct format. In this example, the second form is what you would want.</p>
<p>By the same token:</p>

<pre>    $sql-&gt;generate('alter session', { nls_date_format =&gt; 'MM/YY' });
</pre>
<p>Might give you:</p>

<pre>    ALTER SESSION SET nls_date_format = 'MM/YY'
</pre>
<p>You get the idea. Strings get their case twiddled, but everything else remains verbatim.</p> <h2>EXPORTABLE FUNCTIONS</h2> <h3>is_plain_value</h3>
<p>Determines if the supplied argument is a plain value as understood by this module:</p>
<ul> <li>The value is &quot;undef&quot;</li> <li>The value is a non-reference</li> <li>The value is an object with stringification overloading</li> <li>The value is of the form &quot;{ -value =&gt; $anything }&quot;</li>
</ul>
<p>On failure returns &quot;undef&quot;, on success returns a <b>scalar</b> reference to the original supplied argument.</p>
<dl> 
<dt>•</dt> 
<dd>Note <p>The stringification overloading detection is rather advanced: it takes into consideration not only the presence of a &quot;&quot; overload, but if that fails also checks for enabled autogenerated versions of &quot;&quot;, based on either &quot;0+&quot; or &quot;bool&quot;.</p> <p>Unfortunately testing in the field indicates that this detection <b>may tickle a latent bug in perl versions before 5.018</b>, but only when very large numbers of stringifying objects are involved. At the time of writing ( Sep 2014 ) there is no clear explanation of the direct cause, nor is there a manageably small test case that reliably reproduces the problem.</p> <p>If you encounter any of the following exceptions in <b>random places within</b> <b>your application stack</b> - this module may be to blame:</p>  <pre>  Operation &quot;ne&quot;: no method found,
    left argument in overloaded package &lt;something&gt;,
    right argument in overloaded package &lt;something&gt;
    </pre> <p>or perhaps even</p>  <pre>  Stub found while resolving method &quot;???&quot; overloading &quot;&quot;&quot;&quot; in package &lt;something&gt;
    </pre> <p>If you fall victim to the above - please attempt to reduce the problem to something that could be sent to the SQL::Abstract developers</p> <p>(either publicly or privately). As a workaround in the meantime you can set $ENV{SQLA_ISVALUE_IGNORE_AUTOGENERATED_STRINGIFICATION} to a true value, which will most likely eliminate your problem (at the expense of not being able to properly detect exotic forms of stringification).</p> <p>This notice and environment variable will be removed in a future version, as soon as the underlying problem is found and a reliable workaround is devised.</p> </dd>
</dl> <h3>is_literal_value</h3>
<p>Determines if the supplied argument is a literal value as understood by this module:</p>
<ul> <li>&quot;\$sql_string&quot;</li> <li>&quot;\[ $sql_string, @bind_values ]&quot;</li>
</ul>
<p>On failure returns &quot;undef&quot;, on success returns an <b>array</b> reference containing the unpacked version of the supplied literal SQL and bind values.</p> <h3>is_undef_value</h3>
<p>Tests for undef, whether expanded or not.</p> <h2>WHERE CLAUSES</h2> <h3>Introduction</h3>
<p>This module uses a variation on the idea from DBIx::Abstract. It is <b>NOT</b>, repeat <i>not</i> 100% compatible. <b>The main logic of this</b> <b>module is that things in arrays are OR'ed, and things in hashes</b> <b>are AND'ed.</b></p>
<p>The easiest way to explain is to show lots of examples. After each %where hash shown, it is assumed you used:</p>

<pre>    my($stmt, @bind) = $sql-&gt;where(\%where);
</pre>
<p>However, note that the %where hash can be used directly in any of the other functions as well, as described above.</p> <h3>Key-value pairs</h3>
<p>So, let's get started. To begin, a simple hash:</p>

<pre>    my %where  = (
        user   =&gt; 'nwiger',
        status =&gt; 'completed'
    );
</pre>
<p>Is converted to SQL &quot;key = val&quot; statements:</p>

<pre>    $stmt = &quot;WHERE user = ? AND status = ?&quot;;
    @bind = ('nwiger', 'completed');
</pre>
<p>One common thing I end up doing is having a list of values that a field can be in. To do this, simply specify a list inside of an arrayref:</p>

<pre>    my %where  = (
        user   =&gt; 'nwiger',
        status =&gt; ['assigned', 'in-progress', 'pending'];
    );
</pre>
<p>This simple code will create the following:</p>

<pre>    $stmt = &quot;WHERE user = ? AND ( status = ? OR status = ? OR status = ? )&quot;;
    @bind = ('nwiger', 'assigned', 'in-progress', 'pending');
</pre>
<p>A field associated to an empty arrayref will be considered a logical false and will generate 0=1.</p> <h3>Tests for NULL values</h3>
<p>If the value part is &quot;undef&quot; then this is converted to SQL &lt;IS NULL&gt;</p>

<pre>    my %where  = (
        user   =&gt; 'nwiger',
        status =&gt; undef,
    );
</pre>
<p>becomes:</p>

<pre>    $stmt = &quot;WHERE user = ? AND status IS NULL&quot;;
    @bind = ('nwiger');
</pre>
<p>To test if a column IS NOT NULL:</p>

<pre>    my %where  = (
        user   =&gt; 'nwiger',
        status =&gt; { '!=', undef },
    );
</pre> <h3>Specific comparison operators</h3>
<p>If you want to specify a different type of operator for your comparison, you can use a hashref for a given column:</p>

<pre>    my %where  = (
        user   =&gt; 'nwiger',
        status =&gt; { '!=', 'completed' }
    );
</pre>
<p>Which would generate:</p>

<pre>    $stmt = &quot;WHERE user = ? AND status != ?&quot;;
    @bind = ('nwiger', 'completed');
</pre>
<p>To test against multiple values, just enclose the values in an arrayref:</p>

<pre>    status =&gt; { '=', ['assigned', 'in-progress', 'pending'] };
</pre>
<p>Which would give you:</p>

<pre>    &quot;WHERE status = ? OR status = ? OR status = ?&quot;
</pre>
<p>The hashref can also contain multiple pairs, in which case it is expanded into an &quot;AND&quot; of its elements:</p>

<pre>    my %where  = (
        user   =&gt; 'nwiger',
        status =&gt; { '!=', 'completed', -not_like =&gt; 'pending%' }
    );
    # Or more dynamically, like from a form
    $where{user} = 'nwiger';
    $where{status}{'!='} = 'completed';
    $where{status}{'-not_like'} = 'pending%';
    # Both generate this
    $stmt = &quot;WHERE user = ? AND status != ? AND status NOT LIKE ?&quot;;
    @bind = ('nwiger', 'completed', 'pending%');
</pre>
<p>To get an OR instead, you can combine it with the arrayref idea:</p>

<pre>    my %where =&gt; (
         user =&gt; 'nwiger',
         priority =&gt; [ { '=', 2 }, { '&gt;', 5 } ]
    );
</pre>
<p>Which would generate:</p>

<pre>    $stmt = &quot;WHERE ( priority = ? OR priority &gt; ? ) AND user = ?&quot;;
    @bind = ('2', '5', 'nwiger');
</pre>
<p>If you want to include literal SQL (with or without bind values), just use a scalar reference or reference to an arrayref as the value:</p>

<pre>    my %where  = (
        date_entered =&gt; { '&gt;' =&gt; \[&quot;to_date(?, 'MM/DD/YYYY')&quot;, &quot;11/26/2008&quot;] },
        date_expires =&gt; { '&lt;' =&gt; \&quot;now()&quot; }
    );
</pre>
<p>Which would generate:</p>

<pre>    $stmt = &quot;WHERE date_entered &gt; to_date(?, 'MM/DD/YYYY') AND date_expires &lt; now()&quot;;
    @bind = ('11/26/2008');
</pre> <h3>Logic and nesting operators</h3>
<p>In the example above, there is a subtle trap if you want to say something like this (notice the &quot;AND&quot;):</p>

<pre>    WHERE priority != ? AND priority != ?
</pre>
<p>Because, in Perl you <i>can't</i> do this:</p>

<pre>    priority =&gt; { '!=' =&gt; 2, '!=' =&gt; 1 }
</pre>
<p>As the second &quot;!=&quot; key will obliterate the first. The solution is to use the special &quot;-modifier&quot; form inside an arrayref:</p>

<pre>    priority =&gt; [ -and =&gt; {'!=', 2},
                          {'!=', 1} ]
</pre>
<p>Normally, these would be joined by &quot;OR&quot;, but the modifier tells it to use &quot;AND&quot; instead. (Hint: You can use this in conjunction with the &quot;logic&quot; option to &quot;new()&quot; in order to change the way your queries work by default.) <b>Important:</b> Note that the &quot;-modifier&quot; goes <b>INSIDE</b> the arrayref, as an extra first element. This will <b>NOT</b> do what you think it might:</p>

<pre>    priority =&gt; -and =&gt; [{'!=', 2}, {'!=', 1}]   # WRONG!
</pre>
<p>Here is a quick list of equivalencies, since there is some overlap:</p>

<pre>    # Same
    status =&gt; {'!=', 'completed', 'not like', 'pending%' }
    status =&gt; [ -and =&gt; {'!=', 'completed'}, {'not like', 'pending%'}]
    # Same
    status =&gt; {'=', ['assigned', 'in-progress']}
    status =&gt; [ -or =&gt; {'=', 'assigned'}, {'=', 'in-progress'}]
    status =&gt; [ {'=', 'assigned'}, {'=', 'in-progress'} ]
</pre> <h3>Special operators: IN, BETWEEN, etc.</h3>
<p>You can also use the hashref format to compare a list of fields using the &quot;IN&quot; comparison operator, by specifying the list as an arrayref:</p>

<pre>    my %where  = (
        status   =&gt; 'completed',
        reportid =&gt; { -in =&gt; [567, 2335, 2] }
    );
</pre>
<p>Which would generate:</p>

<pre>    $stmt = &quot;WHERE status = ? AND reportid IN (?,?,?)&quot;;
    @bind = ('completed', '567', '2335', '2');
</pre>
<p>The reverse operator &quot;-not_in&quot; generates SQL &quot;NOT IN&quot; and is used in the same way.</p>
<p>If the argument to &quot;-in&quot; is an empty array, 'sqlfalse' is generated (by default: &quot;1=0&quot;). Similarly, &quot;-not_in =&gt; []&quot; generates 'sqltrue' (by default: &quot;1=1&quot;).</p>
<p>In addition to the array you can supply a chunk of literal sql or literal sql with bind:</p>

<pre>    my %where = {
      customer =&gt; { -in =&gt; \[
        'SELECT cust_id FROM cust WHERE balance &gt; ?',
        2000,
      ],
      status =&gt; { -in =&gt; \'SELECT status_codes FROM states' },
    };
</pre>
<p>would generate:</p>

<pre>    $stmt = &quot;WHERE (
          customer IN ( SELECT cust_id FROM cust WHERE balance &gt; ? )
      AND status IN ( SELECT status_codes FROM states )
    )&quot;;
    @bind = ('2000');
</pre>
<p>Finally, if the argument to &quot;-in&quot; is not a reference, it will be treated as a single-element array.</p>
<p>Another pair of operators is &quot;-between&quot; and &quot;-not_between&quot;, used with an arrayref of two values:</p>

<pre>    my %where  = (
        user   =&gt; 'nwiger',
        completion_date =&gt; {
           -not_between =&gt; ['2002-10-01', '2003-02-06']
        }
    );
</pre>
<p>Would give you:</p>

<pre>    WHERE user = ? AND completion_date NOT BETWEEN ( ? AND ? )
</pre>
<p>Just like with &quot;-in&quot; all plausible combinations of literal SQL are possible:</p>

<pre>    my %where = {
      start0 =&gt; { -between =&gt; [ 1, 2 ] },
      start1 =&gt; { -between =&gt; \[&quot;? AND ?&quot;, 1, 2] },
      start2 =&gt; { -between =&gt; \&quot;lower(x) AND upper(y)&quot; },
      start3 =&gt; { -between =&gt; [
        \&quot;lower(x)&quot;,
        \[&quot;upper(?)&quot;, 'stuff' ],
      ] },
    };
</pre>
<p>Would give you:</p>

<pre>    $stmt = &quot;WHERE (
          ( start0 BETWEEN ? AND ?                )
      AND ( start1 BETWEEN ? AND ?                )
      AND ( start2 BETWEEN lower(x) AND upper(y)  )
      AND ( start3 BETWEEN lower(x) AND upper(?)  )
    )&quot;;
    @bind = (1, 2, 1, 2, 'stuff');
</pre>
<p>These are the two builtin &quot;special operators&quot;; but the list can be expanded: see section &quot;SPECIAL OPERATORS&quot; below.</p> <h3>Unary operators: bool</h3>
<p>If you wish to test against boolean columns or functions within your database you can use the &quot;-bool&quot; and &quot;-not_bool&quot; operators. For example to test the column &quot;is_user&quot; being true and the column &quot;is_enabled&quot; being false you would use:-</p>

<pre>    my %where  = (
        -bool       =&gt; 'is_user',
        -not_bool   =&gt; 'is_enabled',
    );
</pre>
<p>Would give you:</p>

<pre>    WHERE is_user AND NOT is_enabled
</pre>
<p>If a more complex combination is required, testing more conditions, then you should use the and/or operators:-</p>

<pre>    my %where  = (
        -and           =&gt; [
            -bool      =&gt; 'one',
            -not_bool  =&gt; { two=&gt; { -rlike =&gt; 'bar' } },
            -not_bool  =&gt; { three =&gt; [ { '=', 2 }, { '&gt;', 5 } ] },
        ],
    );
</pre>
<p>Would give you:</p>

<pre>    WHERE
      one
        AND
      (NOT two RLIKE ?)
        AND
      (NOT ( three = ? OR three &gt; ? ))
</pre> <h3>Nested conditions, -and/-or prefixes</h3>
<p>So far, we've seen how multiple conditions are joined with a top-level &quot;AND&quot;. We can change this by putting the different conditions we want in hashes and then putting those hashes in an array. For example:</p>

<pre>    my @where = (
        {
            user   =&gt; 'nwiger',
            status =&gt; { -like =&gt; ['pending%', 'dispatched'] },
        },
        {
            user   =&gt; 'robot',
            status =&gt; 'unassigned',
        }
    );
</pre>
<p>This data structure would create the following:</p>

<pre>    $stmt = &quot;WHERE ( user = ? AND ( status LIKE ? OR status LIKE ? ) )
                OR ( user = ? AND status = ? ) )&quot;;
    @bind = ('nwiger', 'pending', 'dispatched', 'robot', 'unassigned');
</pre>
<p>Clauses in hashrefs or arrayrefs can be prefixed with an &quot;-and&quot; or &quot;-or&quot; to change the logic inside:</p>

<pre>    my @where = (
         -and =&gt; [
            user =&gt; 'nwiger',
            [
                -and =&gt; [ workhrs =&gt; {'&gt;', 20}, geo =&gt; 'ASIA' ],
                -or =&gt; { workhrs =&gt; {'&lt;', 50}, geo =&gt; 'EURO' },
            ],
        ],
    );
</pre>
<p>That would yield:</p>

<pre>    $stmt = &quot;WHERE ( user = ?
               AND ( ( workhrs &gt; ? AND geo = ? )
                  OR ( workhrs &lt; ? OR geo = ? ) ) )&quot;;
    @bind = ('nwiger', '20', 'ASIA', '50', 'EURO');
</pre>
<p><i>Algebraic inconsistency, for historical reasons</i></p>
<p>&quot;Important note&quot;: when connecting several conditions, the &quot;-and-&quot;|&quot;-or&quot; operator goes &quot;outside&quot; of the nested structure; whereas when connecting several constraints on one column, the &quot;-and&quot; operator goes &quot;inside&quot; the arrayref. Here is an example combining both features:</p>

<pre>   my @where = (
     -and =&gt; [a =&gt; 1, b =&gt; 2],
     -or  =&gt; [c =&gt; 3, d =&gt; 4],
      e   =&gt; [-and =&gt; {-like =&gt; 'foo%'}, {-like =&gt; '%bar'} ]
   )
</pre>
<p>yielding</p>

<pre>  WHERE ( (    ( a = ? AND b = ? )
            OR ( c = ? OR d = ? )
            OR ( e LIKE ? AND e LIKE ? ) ) )
</pre>
<p>This difference in syntax is unfortunate but must be preserved for historical reasons. So be careful: the two examples below would seem algebraically equivalent, but they are not</p>

<pre>  { col =&gt; [ -and =&gt;
    { -like =&gt; 'foo%' },
    { -like =&gt; '%bar' },
  ] }
  # yields: WHERE ( ( col LIKE ? AND col LIKE ? ) )
  [ -and =&gt;
    { col =&gt; { -like =&gt; 'foo%' } },
    { col =&gt; { -like =&gt; '%bar' } },
  ]
  # yields: WHERE ( ( col LIKE ? OR col LIKE ? ) )
</pre> <h3>Literal SQL and value type operators</h3>
<p>The basic premise of SQL::Abstract is that in WHERE specifications the &quot;left side&quot; is a column name and the &quot;right side&quot; is a value (normally rendered as a placeholder). This holds true for both hashrefs and arrayref pairs as you see in the &quot;WHERE CLAUSES&quot; examples above. Sometimes it is necessary to alter this behavior. There are several ways of doing so.</p>
<p><i>-ident</i></p>
<p>This is a virtual operator that signals the string to its right side is an identifier (a column name) and not a value. For example to compare two columns you would write:</p>

<pre>    my %where = (
        priority =&gt; { '&lt;', 2 },
        requestor =&gt; { -ident =&gt; 'submitter' },
    );
</pre>
<p>which creates:</p>

<pre>    $stmt = &quot;WHERE priority &lt; ? AND requestor = submitter&quot;;
    @bind = ('2');
</pre>
<p>If you are maintaining legacy code you may see a different construct as described in &quot;Deprecated usage of Literal SQL&quot;, please use &quot;-ident&quot; in new code.</p>
<p><i>-value</i></p>
<p>This is a virtual operator that signals that the construct to its right side is a value to be passed to DBI. This is for example necessary when you want to write a where clause against an array (for RDBMS that support such datatypes). For example:</p>

<pre>    my %where = (
        array =&gt; { -value =&gt; [1, 2, 3] }
    );
</pre>
<p>will result in:</p>

<pre>    $stmt = 'WHERE array = ?';
    @bind = ([1, 2, 3]);
</pre>
<p>Note that if you were to simply say:</p>

<pre>    my %where = (
        array =&gt; [1, 2, 3]
    );
</pre>
<p>the result would probably not be what you wanted:</p>

<pre>    $stmt = 'WHERE array = ? OR array = ? OR array = ?';
    @bind = (1, 2, 3);
</pre>
<p><i>Literal SQL</i></p>
<p>Finally, sometimes only literal SQL will do. To include a random snippet of SQL verbatim, you specify it as a scalar reference. Consider this only as a last resort. Usually there is a better way. For example:</p>

<pre>    my %where = (
        priority =&gt; { '&lt;', 2 },
        requestor =&gt; { -in =&gt; \'(SELECT name FROM hitmen)' },
    );
</pre>
<p>Would create:</p>

<pre>    $stmt = &quot;WHERE priority &lt; ? AND requestor IN (SELECT name FROM hitmen)&quot;
    @bind = (2);
</pre>
<p>Note that in this example, you only get one bind parameter back, since the verbatim SQL is passed as part of the statement.</p>
<p>CAVEAT</p>

<pre>  Never use untrusted input as a literal SQL argument - this is a massive
  security risk (there is no way to check literal snippets for SQL
  injections and other nastyness). If you need to deal with untrusted input
  use literal SQL with placeholders as described next.
</pre>
<p><i>Literal SQL with placeholders and bind values (subqueries)</i></p>
<p>If the literal SQL to be inserted has placeholders and bind values, use a reference to an arrayref (yes this is a double reference -- not so common, but perfectly legal Perl). For example, to find a date in Postgres you can use something like this:</p>

<pre>    my %where = (
       date_column =&gt; \[ &quot;= date '2008-09-30' - ?::integer&quot;, 10 ]
    )
</pre>
<p>This would create:</p>

<pre>    $stmt = &quot;WHERE ( date_column = date '2008-09-30' - ?::integer )&quot;
    @bind = ('10');
</pre>
<p>Note that you must pass the bind values in the same format as they are returned by where. This means that if you set &quot;bindtype&quot; to &quot;columns&quot;, you must provide the bind values in the &quot;[ column_meta =&gt; value ]&quot; format, where &quot;column_meta&quot; is an opaque scalar value; most commonly the column name, but you can use any scalar value (including references and blessed references), SQL::Abstract will simply pass it through intact. So if &quot;bindtype&quot; is set to &quot;columns&quot; the above example will look like:</p>

<pre>    my %where = (
       date_column =&gt; \[ &quot;= date '2008-09-30' - ?::integer&quot;, [ {} =&gt; 10 ] ]
    )
</pre>
<p>Literal SQL is especially useful for nesting parenthesized clauses in the main SQL query. Here is a first example:</p>

<pre>  my ($sub_stmt, @sub_bind) = (&quot;SELECT c1 FROM t1 WHERE c2 &lt; ? AND c3 LIKE ?&quot;,
                               100, &quot;foo%&quot;);
  my %where = (
    foo =&gt; 1234,
    bar =&gt; \[&quot;IN ($sub_stmt)&quot; =&gt; @sub_bind],
  );
</pre>
<p>This yields:</p>

<pre>  $stmt = &quot;WHERE (foo = ? AND bar IN (SELECT c1 FROM t1
                                             WHERE c2 &lt; ? AND c3 LIKE ?))&quot;;
  @bind = (1234, 100, &quot;foo%&quot;);
</pre>
<p>Other subquery operators, like for example &quot;&gt; ALL&quot; or &quot;NOT IN&quot;, are expressed in the same way. Of course the $sub_stmt and its associated bind values can be generated through a former call to &quot;select()&quot; :</p>

<pre>  my ($sub_stmt, @sub_bind)
     = $sql-&gt;select(&quot;t1&quot;, &quot;c1&quot;, {c2 =&gt; {&quot;&lt;&quot; =&gt; 100},
                                 c3 =&gt; {-like =&gt; &quot;foo%&quot;}});
  my %where = (
    foo =&gt; 1234,
    bar =&gt; \[&quot;&gt; ALL ($sub_stmt)&quot; =&gt; @sub_bind],
  );
</pre>
<p>In the examples above, the subquery was used as an operator on a column; but the same principle also applies for a clause within the main %where hash, like an EXISTS subquery:</p>

<pre>  my ($sub_stmt, @sub_bind)
     = $sql-&gt;select(&quot;t1&quot;, &quot;*&quot;, {c1 =&gt; 1, c2 =&gt; \&quot;&gt; t0.c0&quot;});
  my %where = ( -and =&gt; [
    foo   =&gt; 1234,
    \[&quot;EXISTS ($sub_stmt)&quot; =&gt; @sub_bind],
  ]);
</pre>
<p>which yields</p>

<pre>  $stmt = &quot;WHERE (foo = ? AND EXISTS (SELECT * FROM t1
                                        WHERE c1 = ? AND c2 &gt; t0.c0))&quot;;
  @bind = (1234, 1);
</pre>
<p>Observe that the condition on &quot;c2&quot; in the subquery refers to column &quot;t0.c0&quot; of the main query: this is <i>not</i> a bind value, so we have to express it through a scalar ref. Writing &quot;c2 =&gt; {&quot;&gt;&quot; =&gt; &quot;t0.c0&quot;}&quot; would have generated &quot;c2 &gt; ?&quot; with bind value &quot;t0.c0&quot; ... not exactly what we wanted here.</p>
<p>Finally, here is an example where a subquery is used for expressing unary negation:</p>

<pre>  my ($sub_stmt, @sub_bind)
     = $sql-&gt;where({age =&gt; [{&quot;&lt;&quot; =&gt; 10}, {&quot;&gt;&quot; =&gt; 20}]});
  $sub_stmt =~ s/^ where //i; # don't want &quot;WHERE&quot; in the subclause
  my %where = (
        lname  =&gt; {like =&gt; '%son%'},
        \[&quot;NOT ($sub_stmt)&quot; =&gt; @sub_bind],
    );
</pre>
<p>This yields</p>

<pre>  $stmt = &quot;lname LIKE ? AND NOT ( age &lt; ? OR age &gt; ? )&quot;
  @bind = ('%son%', 10, 20)
</pre>
<p><i>Deprecated usage of Literal SQL</i></p>
<p>Below are some examples of archaic use of literal SQL. It is shown only as reference for those who deal with legacy code. Each example has a much better, cleaner and safer alternative that users should opt for in new code.</p>
<ul> <li>   <pre>    my %where = ( requestor =&gt; \'IS NOT NULL' )
    $stmt = &quot;WHERE requestor IS NOT NULL&quot;
    </pre> <p>This used to be the way of generating NULL comparisons, before the handling of &quot;undef&quot; got formalized. For new code please use the superior syntax as described in &quot;Tests for NULL values&quot;.</p> </li> <li>   <pre>    my %where = ( requestor =&gt; \'= submitter' )
    $stmt = &quot;WHERE requestor = submitter&quot;
    </pre> <p>This used to be the only way to compare columns. Use the superior &quot;-ident&quot; method for all new code. For example an identifier declared in such a way will be properly quoted if &quot;quote_char&quot; is properly set, while the legacy form will remain as supplied.</p> </li> <li>   <pre>    my %where = ( is_ready  =&gt; \&quot;&quot;, completed =&gt; { '&gt;', '2012-12-21' } )
    $stmt = &quot;WHERE completed &gt; ? AND is_ready&quot;
    @bind = ('2012-12-21')
    </pre> <p>Using an empty string literal used to be the only way to express a boolean. For all new code please use the much more readable -bool operator.</p> </li>
</ul> <h3>Conclusion</h3>
<p>These pages could go on for a while, since the nesting of the data structures this module can handle are pretty much unlimited (the module implements the &quot;WHERE&quot; expansion as a recursive function internally). Your best bet is to &quot;play around&quot; with the module a little to see how the data structures behave, and choose the best format for your data based on that.</p>
<p>And of course, all the values above will probably be replaced with variables gotten from forms or the command line. After all, if you knew everything ahead of time, you wouldn't have to worry about dynamically-generating SQL and could just hardwire it into your script.</p> <h2>ORDER BY CLAUSES</h2>
<p>Some functions take an order by clause. This can either be a scalar (just a column name), a hashref of &quot;{ -desc =&gt; 'col' }&quot; or &quot;{ -asc =&gt; 'col' }&quot;, a scalarref, an arrayref-ref, or an arrayref of any of the previous forms. Examples:</p>

<pre>               Given              |         Will Generate
    ---------------------------------------------------------------
                                  |
    'colA'                        | ORDER BY colA
                                  |
    [qw/colA colB/]               | ORDER BY colA, colB
                                  |
    {-asc  =&gt; 'colA'}             | ORDER BY colA ASC
                                  |
    {-desc =&gt; 'colB'}             | ORDER BY colB DESC
                                  |
    ['colA', {-asc =&gt; 'colB'}]    | ORDER BY colA, colB ASC
                                  |
    { -asc =&gt; [qw/colA colB/] }   | ORDER BY colA ASC, colB ASC
                                  |
    \'colA DESC'                  | ORDER BY colA DESC
                                  |
    \[ 'FUNC(colA, ?)', $x ]      | ORDER BY FUNC(colA, ?)
                                  |   /* ...with $x bound to ? */
                                  |
    [                             | ORDER BY
      { -asc =&gt; 'colA' },         |     colA ASC,
      { -desc =&gt; [qw/colB/] },    |     colB DESC,
      { -asc =&gt; [qw/colC colD/] },|     colC ASC, colD ASC,
      \'colE DESC',               |     colE DESC,
      \[ 'FUNC(colF, ?)', $x ],   |     FUNC(colF, ?)
    ]                             |   /* ...with $x bound to ? */
    ===============================================================
</pre> <h2>OLD EXTENSION SYSTEM</h2> <h3>SPECIAL OPERATORS</h3>
<pre>  my $sqlmaker = SQL::Abstract-&gt;new(special_ops =&gt; [
     {
      regex =&gt; qr/.../,
      handler =&gt; sub {
        my ($self, $field, $op, $arg) = @_;
        ...
      },
     },
     {
      regex =&gt; qr/.../,
      handler =&gt; 'method_name',
     },
   ]);
</pre>
<p>A &quot;special operator&quot; is a SQL syntactic clause that can be applied to a field, instead of a usual binary operator. For example:</p>

<pre>   WHERE field IN (?, ?, ?)
   WHERE field BETWEEN ? AND ?
   WHERE MATCH(field) AGAINST (?, ?)
</pre>
<p>Special operators IN and BETWEEN are fairly standard and therefore are builtin within &quot;SQL::Abstract&quot; (as the overridable methods &quot;_where_field_IN&quot; and &quot;_where_field_BETWEEN&quot;). For other operators, like the MATCH .. AGAINST example above which is specific to MySQL, you can write your own operator handlers - supply a &quot;special_ops&quot; argument to the &quot;new&quot; method. That argument takes an arrayref of operator definitions; each operator definition is a hashref with two entries:</p>
<dl> 
<dt>regex</dt> 
<dd>the regular expression to match the operator</dd> 
<dt>handler</dt> 
<dd>Either a coderef or a plain scalar method name. In both cases the expected return is &quot;($sql, @bind)&quot;. <p>When supplied with a method name, it is simply called on the SQL::Abstract object as:</p>  <pre> $self-&gt;$method_name($field, $op, $arg)
 Where:
  $field is the LHS of the operator
  $op is the part that matched the handler regex
  $arg is the RHS
    </pre> <p>When supplied with a coderef, it is called as:</p>  <pre> $coderef-&gt;($self, $field, $op, $arg)
    </pre> </dd>
</dl>
<p>For example, here is an implementation of the MATCH .. AGAINST syntax for MySQL</p>

<pre>  my $sqlmaker = SQL::Abstract-&gt;new(special_ops =&gt; [
    # special op for MySql MATCH (field) AGAINST(word1, word2, ...)
    {regex =&gt; qr/^match$/i,
     handler =&gt; sub {
       my ($self, $field, $op, $arg) = @_;
       $arg = [$arg] if not ref $arg;
       my $label         = $self-&gt;_quote($field);
       my ($placeholder) = $self-&gt;_convert('?');
       my $placeholders  = join &quot;, &quot;, (($placeholder) x @$arg);
       my $sql           = $self-&gt;_sqlcase('match') . &quot; ($label) &quot;
                         . $self-&gt;_sqlcase('against') . &quot; ($placeholders) &quot;;
       my @bind = $self-&gt;_bindtype($field, @$arg);
       return ($sql, @bind);
       }
     },
  ]);
</pre> <h3>UNARY OPERATORS</h3>
<pre>  my $sqlmaker = SQL::Abstract-&gt;new(unary_ops =&gt; [
     {
      regex =&gt; qr/.../,
      handler =&gt; sub {
        my ($self, $op, $arg) = @_;
        ...
      },
     },
     {
      regex =&gt; qr/.../,
      handler =&gt; 'method_name',
     },
   ]);
</pre>
<p>A &quot;unary operator&quot; is a SQL syntactic clause that can be applied to a field - the operator goes before the field</p>
<p>You can write your own operator handlers - supply a &quot;unary_ops&quot; argument to the &quot;new&quot; method. That argument takes an arrayref of operator definitions; each operator definition is a hashref with two entries:</p>
<dl> 
<dt>regex</dt> 
<dd>the regular expression to match the operator</dd> 
<dt>handler</dt> 
<dd>Either a coderef or a plain scalar method name. In both cases the expected return is $sql. <p>When supplied with a method name, it is simply called on the SQL::Abstract object as:</p>  <pre> $self-&gt;$method_name($op, $arg)
 Where:
  $op is the part that matched the handler regex
  $arg is the RHS or argument of the operator
    </pre> <p>When supplied with a coderef, it is called as:</p>  <pre> $coderef-&gt;($self, $op, $arg)
    </pre> </dd>
</dl> <h2>NEW METHODS (EXPERIMENTAL)</h2>
<p>See SQL::Abstract::Reference for the &quot;expr&quot; versus &quot;aqt&quot; concept and an explanation of what the below extensions are extending.</p> <h3>plugin</h3>
<pre>  $sqla-&gt;plugin('+Foo');
</pre>
<p>Enables plugin SQL::Abstract::Plugin::Foo.</p> <h3>render_expr</h3>
<pre>  my ($sql, @bind) = $sqla-&gt;render_expr($expr);
</pre> <h3>render_statement</h3>
<p>Use this if you may be rendering a top level statement so e.g. a SELECT query doesn't get wrapped in parens</p>

<pre>  my ($sql, @bind) = $sqla-&gt;render_statement($expr);
</pre> <h3>expand_expr</h3>
<p>Expression expansion with optional default for scalars.</p>

<pre>  my $aqt = $self-&gt;expand_expr($expr);
  my $aqt = $self-&gt;expand_expr($expr, -ident);
</pre> <h3>render_aqt</h3>
<p>Top level means avoid parens on statement AQT.</p>

<pre>  my $res = $self-&gt;render_aqt($aqt, $top_level);
  my ($sql, @bind) = @$res;
</pre> <h3>join_query_parts</h3>
<p>Similar to <b>join()</b> but will render hashrefs as nodes for both join and parts, and treats arrayref as a nested &quot;[ $join, @parts ]&quot; structure.</p>

<pre>  my $part = $self-&gt;join_query_parts($join, @parts);
</pre> <h2>NEW EXTENSION SYSTEM</h2> <h3>clone</h3>
<pre>  my $sqla2 = $sqla-&gt;clone;
</pre>
<p>Performs a semi-shallow copy such that extension methods won't leak state but excessive depth is avoided.</p> <h3>expander</h3> <h3>expanders</h3> <h3>op_expander</h3> <h3>op_expanders</h3> <h3>clause_expander</h3> <h3>clause_expanders</h3>
<pre>  $sqla-&gt;expander('name' =&gt; sub { ... });
  $sqla-&gt;expanders('name1' =&gt; sub { ... }, 'name2' =&gt; sub { ... });
</pre> <h3>expander_list</h3> <h3>op_expander_list</h3> <h3>clause_expander_list</h3>
<pre>  my @names = $sqla-&gt;expander_list;
</pre> <h3>wrap_expander</h3> <h3>wrap_expanders</h3> <h3>wrap_op_expander</h3> <h3>wrap_op_expanders</h3> <h3>wrap_clause_expander</h3> <h3>wrap_clause_expanders</h3>
<pre>  $sqla-&gt;wrap_expander('name' =&gt; sub { my ($orig) = @_; sub { ... } });
  $sqla-&gt;wrap_expanders(
    'name1' =&gt; sub { my ($orig1) = @_; sub { ... } },
    'name2' =&gt; sub { my ($orig2) = @_; sub { ... } },
  );
</pre> <h3>renderer</h3> <h3>renderers</h3> <h3>op_renderer</h3> <h3>op_renderers</h3> <h3>clause_renderer</h3> <h3>clause_renderers</h3>
<pre>  $sqla-&gt;renderer('name' =&gt; sub { ... });
  $sqla-&gt;renderers('name1' =&gt; sub { ... }, 'name2' =&gt; sub { ... });
</pre> <h3>renderer_list</h3> <h3>op_renderer_list</h3> <h3>clause_renderer_list</h3>
<pre>  my @names = $sqla-&gt;renderer_list;
</pre> <h3>wrap_renderer</h3> <h3>wrap_renderers</h3> <h3>wrap_op_renderer</h3> <h3>wrap_op_renderers</h3> <h3>wrap_clause_renderer</h3> <h3>wrap_clause_renderers</h3>
<pre>  $sqla-&gt;wrap_renderer('name' =&gt; sub { my ($orig) = @_; sub { ... } });
  $sqla-&gt;wrap_renderers(
    'name1' =&gt; sub { my ($orig1) = @_; sub { ... } },
    'name2' =&gt; sub { my ($orig2) = @_; sub { ... } },
  );
</pre> <h3>clauses_of</h3>
<pre>  my @clauses = $sqla-&gt;clauses_of('select');
  $sqla-&gt;clauses_of(select =&gt; \@new_clauses);
  $sqla-&gt;clauses_of(select =&gt; sub {
    my (undef, @old_clauses) = @_;
    ...
    return @new_clauses;
  });
</pre> <h3>statement_list</h3>
<pre>  my @list = $sqla-&gt;statement_list;
</pre> <h3>make_unop_expander</h3>
<pre>  my $exp = $sqla-&gt;make_unop_expander(sub { ... });
</pre>
<p>If the op is found as a binop, assumes it wants a default comparison, so the inner expander sub can reliably operate as</p>

<pre>  sub { my ($self, $name, $body) = @_; ... }
</pre> <h3>make_binop_expander</h3>
<pre>  my $exp = $sqla-&gt;make_binop_expander(sub { ... });
</pre>
<p>If the op is found as a unop, assumes the value will be an arrayref with the LHS as the first entry, and converts that to an ident node if it's a simple scalar. So the inner expander sub looks like</p>

<pre>  sub {
    my ($self, $name, $body, $k) = @_;
    { -blah =&gt; [ map $self-&gt;expand_expr($_), $k, $body ] }
  }
</pre> <h3>unop_expander</h3> <h3>unop_expanders</h3> <h3>binop_expander</h3> <h3>binop_expanders</h3>
<p>The above methods operate exactly like the op_ versions but wrap the coderef using the appropriate make_ method first.</p> <h2>PERFORMANCE</h2>
<p>Thanks to some benchmarking by Mark Stosberg, it turns out that this module is many orders of magnitude faster than using &quot;DBIx::Abstract&quot;. I must admit this wasn't an intentional design issue, but it's a byproduct of the fact that you get to control your &quot;DBI&quot; handles yourself.</p>
<p>To maximize performance, use a code snippet like the following:</p>

<pre>    # prepare a statement handle using the first row
    # and then reuse it for the rest of the rows
    my($sth, $stmt);
    for my $href (@array_of_hashrefs) {
        $stmt ||= $sql-&gt;insert('table', $href);
        $sth  ||= $dbh-&gt;prepare($stmt);
        $sth-&gt;execute($sql-&gt;values($href));
    }
</pre>
<p>The reason this works is because the keys in your $href are sorted internally by <b>SQL::Abstract</b>. Thus, as long as your data retains the same structure, you only have to generate the SQL the first time around. On subsequent queries, simply use the &quot;values&quot; function provided by this module to return your values in the correct order.</p>
<p>However this depends on the values having the same type - if, for example, the values of a where clause may either have values (resulting in sql of the form &quot;column = ?&quot; with a single bind value), or alternatively the values might be &quot;undef&quot; (resulting in sql of the form &quot;column IS NULL&quot; with no bind value) then the caching technique suggested will not work.</p> <h2>FORMBUILDER</h2>
<p>If you use my &quot;CGI::FormBuilder&quot; module at all, you'll hopefully really like this part (I do, at least). Building up a complex query can be as simple as the following:</p>

<pre>    #!/usr/bin/perl
    use warnings;
    use strict;
    use CGI::FormBuilder;
    use SQL::Abstract;
    my $form = CGI::FormBuilder-&gt;new(...);
    my $sql  = SQL::Abstract-&gt;new;
    if ($form-&gt;submitted) {
        my $field = $form-&gt;field;
        my $id = delete $field-&gt;{id};
        my($stmt, @bind) = $sql-&gt;update('table', $field, {id =&gt; $id});
    }
</pre>
<p>Of course, you would still have to connect using &quot;DBI&quot; to run the query, but the point is that if you make your form look like your table, the actual query script can be extremely simplistic.</p>
<p>If you're <b>REALLY</b> lazy (I am), check out &quot;HTML::QuickTable&quot; for a fast interface to returning and formatting data. I frequently use these three modules together to write complex database query apps in under 50 lines.</p> <h2>HOW TO CONTRIBUTE</h2>
<p>Contributions are always welcome, in all usable forms (we especially welcome documentation improvements). The delivery methods include git- or unified-diff formatted patches, GitHub pull requests, or plain bug reports either via RT or the Mailing list. Contributors are generally granted full access to the official repository after their first several patches pass successful review.</p>
<p>This project is maintained in a git repository. The code and related tools are accessible at the following locations:</p>
<ul> <li>Official repo: &lt;git://git.shadowcat.co.uk/dbsrgits/SQL-Abstract.git&gt;</li> <li>Official gitweb: &lt;http://git.shadowcat.co.uk/gitweb/gitweb.cgi?p=dbsrgits/SQL-Abstract.git&gt;</li> <li>GitHub mirror: &lt;https://github.com/dbsrgits/sql-abstract&gt;</li> <li>Authorized committers: &lt;ssh://dbsrgits@git.shadowcat.co.uk/SQL-Abstract.git&gt;</li>
</ul> <h2>CHANGES</h2>
<p>Version 1.50 was a major internal refactoring of &quot;SQL::Abstract&quot;. Great care has been taken to preserve the <i>published</i> behavior documented in previous versions in the 1.* family; however, some features that were previously undocumented, or behaved differently from the documentation, had to be changed in order to clarify the semantics. Hence, client code that was relying on some dark areas of &quot;SQL::Abstract&quot; v1.* <b>might behave differently</b> in v1.50.</p>
<p>The main changes are:</p>
<ul> <li>support for literal SQL through the &quot;\ [ $sql, @bind ]&quot; syntax.</li> <li>support for the { operator =&gt; \&quot;...&quot; } construct (to embed literal SQL)</li> <li>support for the { operator =&gt; \[&quot;...&quot;, @bind] } construct (to embed literal SQL with bind values)</li> <li>optional support for array datatypes</li> <li>defensive programming: check arguments</li> <li>fixed bug with global logic, which was previously implemented through global variables yielding side-effects. Prior versions would interpret &quot;[ {cond1, cond2}, [cond3, cond4] ]&quot; as &quot;(cond1 AND cond2) OR (cond3 AND cond4)&quot;. Now this is interpreted as &quot;(cond1 AND cond2) OR (cond3 OR cond4)&quot;.</li> <li>fixed semantics of _bindtype on array args</li> <li>dropped the &quot;_anoncopy&quot; of the %where tree. No longer necessary, we just avoid shifting arrays within that tree.</li> <li>dropped the &quot;_modlogic&quot; function</li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>There are a number of individuals that have really helped out with this module. Unfortunately, most of them submitted bugs via CPAN so I have no idea who they are! But the people I do know are:</p>

<pre>    Ash Berlin (order_by hash term support)
    Matt Trout (DBIx::Class support)
    Mark Stosberg (benchmarking)
    Chas Owens (initial &quot;IN&quot; operator support)
    Philip Collins (per-field SQL functions)
    Eric Kolve (hashref &quot;AND&quot; support)
    Mike Fragassi (enhancements to &quot;BETWEEN&quot; and &quot;LIKE&quot;)
    Dan Kubb (support for &quot;quote_char&quot; and &quot;name_sep&quot;)
    Guillermo Roditi (patch to cleanup &quot;IN&quot; and &quot;BETWEEN&quot;, fix and tests for _order_by)
    Laurent Dami (internal refactoring, extensible list of special operators, literal SQL)
    Norbert Buchmuller (support for literal SQL in hashpair, misc. fixes &amp; tests)
    Peter Rabbitson (rewrite of SQLA::Test, misc. fixes &amp; tests)
    Oliver Charles (support for &quot;RETURNING&quot; after &quot;INSERT&quot;)
</pre>
<p>Thanks!</p> <h2>SEE ALSO</h2>
<p>DBIx::Class, DBIx::Abstract, CGI::FormBuilder, HTML::QuickTable.</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001-2007 Nathan Wiger &lt;nwiger@cpan.org&gt;. All Rights Reserved.</p>
<p>This module is actively maintained by Matt Trout &lt;mst@shadowcatsystems.co.uk&gt;</p>
<p>For support, your best bet is to try the &quot;DBIx::Class&quot; users mailing list. While not an official support venue, &quot;DBIx::Class&quot; makes heavy use of &quot;SQL::Abstract&quot;, and as such list members there are very familiar with how to create queries.</p> <h2>LICENSE</h2>
<p>This module is free software; you may copy this under the same terms as perl itself (either the GNU General Public License or the Artistic License)</p>
