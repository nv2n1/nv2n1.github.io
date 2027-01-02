---
title: "DBIx::Simple(3)"
name: "dbix-simple"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-simple/"
description: "DBIx::Simple – Very complete easy-to-use OO interface to DBI"
---

<p>DBIx::Simple – Very complete easy-to-use OO interface to DBI</p> <h2>SYNOPSIS</h2>
<h3>DBIx::Simple</h3><pre><code>    $db = DBIx::Simple-&gt;connect(...)  # or -&gt;new
    $db-&gt;keep_statements = 16
    $db-&gt;lc_columns = 1
    $db-&gt;result_class = 'DBIx::Simple::Result';
    $db-&gt;begin_work         $db-&gt;commit
    $db-&gt;rollback           $db-&gt;disconnect
    $db-&gt;func(...)          $db-&gt;last_insert_id
    $result = $db-&gt;query(...)</code></pre><h3>DBIx::SImple + SQL::Interp</h3><pre><code>    $result = $db-&gt;iquery(...)</code></pre><h3>DBIx::Simple + SQL::Abstract</h3><pre><code>    $db-&gt;abstract = SQL::Abstract-&gt;new(...)
    $result = $db-&gt;select(...)
    $result = $db-&gt;insert(...)
    $result = $db-&gt;update(...)
    $result = $db-&gt;delete(...)</code></pre><h3>DBIx::Simple::Result</h3><pre><code>    @columns = $result-&gt;columns
    $result-&gt;into($foo, $bar, $baz)
    $row = $result-&gt;fetch
    @row = $result-&gt;list      @rows = $result-&gt;flat
    $row = $result-&gt;array     @rows = $result-&gt;arrays
    $row = $result-&gt;hash      @rows = $result-&gt;hashes
    @row = $result-&gt;kv_list   @rows = $result-&gt;kv_flat
    $row = $result-&gt;kv_array  @rows = $result-&gt;kv_arrays
    $obj = $result-&gt;object    @objs = $result-&gt;objects
    %map = $result-&gt;map              %grouped = $result-&gt;group
    %map = $result-&gt;map_hashes(...)  %grouped = $result-&gt;group_hashes(...)
    %map = $result-&gt;map_arrays(...)  %grouped = $result-&gt;group_arrays(...)
    $rows = $result-&gt;rows
    $dump = $result-&gt;text
    $result-&gt;finish</code></pre><h3>DBIx::Simple::Result + DBIx::XHTML_Table</h3><pre><code>    $html = $result-&gt;html(...)
    $table_object = $result-&gt;xto(...)</code></pre><h3>Examples</h3><p>Please read DBIx::Simple::Examples for code examples.</p><h2>DESCRIPTION</h2>
<p>DBIx::Simple provides a simplified interface to DBI, Perl's powerful database module.</p>
<p>This module is aimed at rapid development and easy maintenance. Query preparation and execution are combined in a single method, the result object (which is a wrapper around the statement handle) provides easy row-by-row and slurping methods.</p>
<p>The &quot;query&quot; method returns either a result object, or a dummy object. The dummy object returns undef (or an empty list) for all methods and when used in boolean context, is false. The dummy object lets you postpone (or skip) error checking, but it also makes immediate error checking simply &quot;$db-&gt;query(...) or die $db-&gt;error&quot;.</p> <h3>DBIx::Simple methods</h3>
<p><i>Class methods</i></p>
<dl> 
<dt>&quot;connect($dbh)&quot;, &quot;connect($dsn, $user, $pass, \%options)&quot;</dt> 
 
<dt>&quot;new($dbh)&quot;, &quot;new($dsn, $user, $pass, \%options)&quot;</dt> 
<dd>The &quot;connect&quot; or &quot;new&quot; class method takes either an existing DBI object ($dbh), or a list of arguments to pass to &quot;DBI-&gt;connect&quot;. See DBI for a detailed description. <p>You cannot use this method to clone a DBIx::Simple object: the $dbh passed should be a DBI::db object, not a DBIx::Simple object.</p> <p>For new connections, PrintError is disabled by default. If you enable it, beware that it will report line numbers in DBIx/Simple.pm.</p> <p>For new connections, <b>RaiseError is enabled by default</b> unless the environment variable &quot;PERL_DBIX_SIMPLE_NO_RAISEERROR&quot; is set to a non-empty non-0 value.</p> <p>This method is the constructor and returns a DBIx::Simple object on success. On failure, it returns undef.</p> </dd>
</dl>
<p><i>Object methods</i></p>
<dl> 
<dt>&quot;query($query, @values)&quot;</dt> 
<dd>Prepares and executes the query and returns a result object. <p>If the string &quot;(??)&quot; is present in the query, it is replaced with a list of as many question marks as @values.</p> <p>The database drivers substitute placeholders (question marks that do not appear in quoted literals) in the query with the given @values, after them escaping them. You should always use placeholders, and never use raw user input in database queries.</p> <p>On success, returns a DBIx::Simple::Result object. On failure, returns a DBIx::Simple::Dummy object.</p> </dd> 
<dt>&quot;iquery(...)&quot;</dt> 
<dd>Uses SQL::Interp to interpolate values into a query, and uses the resulting generated query and bind arguments with &quot;query&quot;. See SQL::Interp's documentation for usage information. <p>Requires Mark Stosberg's SQL::Interp, which is available from CPAN. SQL::Interp is a fork from David Manura's SQL::Interpolate.</p> </dd> 
<dt>&quot;select&quot;, &quot;insert&quot;, &quot;update&quot;, &quot;delete&quot;</dt> 
<dd>Calls the respective method on &quot;abstract&quot;, and uses the resulting generated query and bind arguments with &quot;query&quot;. See SQL::Abstract's documentation for usage information. You can override the object by assigning to the &quot;abstract&quot; property. <p>Requires Nathan Wiger's SQL::Abstract, which is available from CPAN.</p> </dd> 
<dt>&quot;begin_work&quot;, &quot;begin&quot;, &quot;commit&quot;, &quot;rollback&quot;</dt> 
<dd>These transaction related methods call the DBI respective methods and Do What You Mean. See DBI for details. <p>&quot;begin&quot; is an alias for &quot;begin_work&quot;.</p> </dd> 
<dt>&quot;func(...)&quot;</dt> 
<dd>Calls the &quot;func&quot; method of DBI. See DBI for details.</dd> 
<dt>&quot;last_insert_id(...)&quot;</dt> 
<dd>Calls the &quot;last_insert_id&quot; method of DBI. See DBI for details. Note that this feature requires DBI 1.38 or newer.</dd> 
<dt>&quot;disconnect&quot;</dt> 
<dd>Destroys (finishes) active statements and disconnects. Whenever the database object is destroyed, this happens automatically if DBIx::Simple handled the connection (i.e. you didn't use an existing DBI handle). After disconnecting, you can no longer use the database object or any of its result objects.</dd>
</dl>
<p><i>Object properties</i></p>
<dl> 
<dt>&quot;dbh&quot;</dt> 
<dd>Exposes the internal database handle. Use this only if you know what you are doing. Keeping a reference or doing queries can interfere with DBIx::Simple's garbage collection and error reporting.</dd> 
<dt>&quot;lc_columns = $bool&quot;</dt> 
<dd>When true at time of query execution, makes several result object methods use lower cased column names. &quot;lc_columns&quot; is true by default.</dd> 
<dt>&quot;keep_statements = $integer&quot;</dt> 
<dd>Sets the number of statement objects that DBIx::Simple can keep for reuse. This can dramatically speed up repeated queries (like when used in a loop). &quot;keep_statements&quot; is 16 by default. <p>A query is only reused if it equals a previously used one literally. This means that to benefit from this caching mechanism, you must use placeholders and never interpolate variables yourself.</p>  <pre>    # Wrong:
    $db-&gt;query(&quot;INSERT INTO foo VALUES ('$foo', '$bar', '$baz')&quot;);
    $db-&gt;query(&quot;SELECT FROM foo WHERE foo = '$foo' OR bar = '$bar'&quot;);
    # Right:
    $db-&gt;query('INSERT INTO foo VALUES (??)', $foo, $bar, $baz);
    $db-&gt;query('SELECT FROM foo WHERE foo = ? OR bar = ?', $foo, $baz);
    </pre> <p>Of course, automatic value escaping is a much better reason for using placeholders.</p> </dd> 
<dt>&quot;result_class = $string&quot;</dt> 
<dd>Class to use for result objects. Defaults to DBIx::Simple::Result. A constructor is not used.</dd> 
<dt>&quot;error&quot;</dt> 
<dd>Returns the error string of the last DBI method. See the discussion of &quot;&quot;err&quot;&quot; and &quot;&quot;errstr&quot;&quot; in DBI.</dd> 
<dt>&quot;abstract = SQL::Abstract-&gt;new(...)&quot;</dt> 
<dd>Sets the object to use with the &quot;select&quot;, &quot;insert&quot;, &quot;update&quot; and &quot;delete&quot; methods. On first access, will create one with SQL::Abstract's default options. <p>Requires Nathan Wiger's SQL::Abstract, which is available from CPAN.</p> <p>In theory, you can assign any object to this property, as long as that object has these four methods, and they return a list suitable for use with the &quot;query&quot; method.</p> </dd>
</dl> <h3>DBIx::Simple::Dummy</h3>
<p>The &quot;query&quot; method of DBIx::Simple returns a dummy object on failure. Its methods all return an empty list or undef, depending on context. When used in boolean context, a dummy object evaluates to false.</p> <h3>DBIx::Simple::Result methods</h3>
<p>Methods documented to return &quot;a list&quot; return a reference to an array of the same in scalar context, unless something else is explicitly mentioned.</p>
<dl> 
<dt>&quot;columns&quot;</dt> 
<dd>Returns a list of column names. Affected by &quot;lc_columns&quot;.</dd> 
<dt>&quot;bind(LIST)&quot;</dt> 
<dd>Binds the given LIST of variables to the columns. Unlike with DBI's &quot;bind_columns&quot;, passing references is not needed. <p>Bound variables are very efficient. Binding a tied variable doesn't work.</p> </dd> 
<dt>&quot;attr(...)&quot;</dt> 
<dd>Returns a copy of an sth attribute (property). See &quot;Statement Handle Attributes&quot; in DBI for details.</dd> 
<dt>&quot;func(...)&quot;</dt> 
<dd>This calls the &quot;func&quot; method on the sth of DBI. See DBI for details.</dd> 
<dt>&quot;rows&quot;</dt> 
<dd>Returns the number of rows affected by the last row affecting command, or -1 if the number of rows is not known or not available. <p>For SELECT statements, it is generally not possible to know how many rows are returned. MySQL does provide this information. See DBI for a detailed explanation.</p> </dd> 
<dt>&quot;finish&quot;</dt> 
<dd>Finishes the statement. After finishing a statement, it can no longer be used. When the result object is destroyed, its statement handle is automatically finished and destroyed. There should be no reason to call this method explicitly; just let the result object go out of scope.</dd>
</dl>
<p><i>Fetching a single row at a time</i></p>
<dl> 
<dt>&quot;fetch&quot;</dt> 
<dd>Returns a reference to the array that holds the values. This is the same array every time. <p>Subsequent fetches (using any method) may change the values in the variables passed and the returned reference's array.</p> </dd> 
<dt>&quot;into(LIST)&quot;</dt> 
<dd>Combines &quot;bind&quot; with &quot;fetch&quot;. Returns what &quot;fetch&quot; returns.</dd> 
<dt>&quot;list&quot;</dt> 
<dd>Returns a list of values, or (in scalar context), only the last value.</dd> 
<dt>&quot;array&quot;</dt> 
<dd>Returns a reference to an array.</dd> 
<dt>&quot;hash&quot;</dt> 
<dd>Returns a reference to a hash, keyed by column name. Affected by &quot;lc_columns&quot;.</dd> 
<dt>&quot;kv_list&quot;</dt> 
<dd>Returns an ordered list of interleaved keys and values. Affected by &quot;lc_columns&quot;.</dd> 
<dt>&quot;kv_array&quot;</dt> 
<dd>Returns a reference to an array of interleaved column names and values. Like kv, but returns an array reference even in list context. Affected by &quot;lc_columns&quot;.</dd> 
<dt>&quot;object($class, ...)&quot;</dt> 
<dd>Returns an instance of $class. See &quot;Object construction&quot;. Possibly affected by &quot;lc_columns&quot;.</dd>
</dl>
<p><i>Fetching all remaining rows</i></p>
<dl> 
<dt>&quot;flat&quot;</dt> 
<dd>Returns a flattened list.</dd> 
<dt>&quot;arrays&quot;</dt> 
<dd>Returns a list of references to arrays</dd> 
<dt>&quot;hashes&quot;</dt> 
<dd>Returns a list of references to hashes, keyed by column name. Affected by &quot;lc_columns&quot;.</dd> 
<dt>&quot;kv_flat&quot;</dt> 
<dd>Returns an flattened list of interleaved column names and values. Affected by &quot;lc_columns&quot;.</dd> 
<dt>&quot;kv_arrays&quot;</dt> 
<dd>Returns a list of references to arrays of interleaved column names and values. Affected by &quot;lc_columns&quot;.</dd> 
<dt>&quot;objects($class, ...)&quot;</dt> 
<dd>Returns a list of instances of $class. See &quot;Object construction&quot;. Possibly affected by &quot;lc_columns&quot;.</dd> 
<dt>&quot;map&quot;</dt> 
 
<dt>&quot;group&quot;</dt> 
<dd>Constructs a simple hash, using the two columns as key/value pairs. Should only be used with queries that return two columns. Returns a list of interleaved keys and values, or (in scalar context), a reference to a hash. <p>With unique keys, use &quot;map&quot;. With non-unique keys, use &quot;group&quot;, which gives an array of values per key.</p> </dd> 
<dt>&quot;map_hashes($column_name)&quot;</dt> 
 
<dt>&quot;group_arrays($column_number)&quot;</dt> 
<dd>Constructs a hash keyed by the values in the chosen column, and returns a list of interleaved keys and values, or (in scalar context), a reference to a hash. Affected by &quot;lc_columns&quot;. <p>With unique keys, use &quot;map_hashes&quot;, which gives a single hash per key. With non-unique keys, use &quot;group_hashes&quot;, which gives an array of hashes per key.</p> </dd> 
<dt>&quot;map_arrays($column_number)&quot;</dt> 
 
<dt>&quot;group_arrays($column_number)&quot;</dt> 
<dd>Constructs a hash keyed by the values in the chosen column, and returns a list of interleaved keys and values, or (in scalar context), a reference to a hash. <p>With unique keys, use &quot;map_arrays&quot;, which gives a single array per key. With non-unique keys, use &quot;group_arrays&quot;, which gives an array of arrays per key.</p> </dd> 
<dt>&quot;xto(%attr)&quot;</dt> 
<dd>Returns a DBIx::XHTML_Table object, passing the constructor a reference to %attr. <p>Requires Jeffrey Hayes Anderson's DBIx::XHTML_Table, which is available from CPAN.</p> <p>In general, using the &quot;html&quot; method (described below) is much easier. &quot;xto&quot; is available in case you need more flexibility. Not affected by &quot;lc_columns&quot;.</p> </dd> 
<dt>&quot;html(%attr)&quot;</dt> 
<dd>Returns an (X)HTML formatted table, using the DBIx::XHTML_Table module. Passes a reference to %attr to both the constructor and the &quot;output&quot; method. <p>Requires Jeffrey Hayes Anderson's DBIx::XHTML_Table, which is available from CPAN.</p> <p>This method is a shortcut method. That means that</p>  <pre>    $result-&gt;html
    $result-&gt;html(
        tr =&gt; { bgcolor =&gt; [ 'silver', 'white' ] },
        no_ucfirst =&gt; 1
    )
    </pre> <p>do the same as:</p>  <pre>    $result-&gt;xto-&gt;output
    $result-&gt;xto(
        tr =&gt; { bgcolor =&gt; [ 'silver', 'white' ] }
    )-&gt;output(
        no_ucfirst =&gt; 1
    );
    </pre> </dd> 
<dt>&quot;text($type)&quot;</dt> 
<dd>Returns a string with a simple text representation of the data. $type can be any of: &quot;neat&quot;, &quot;table&quot;, &quot;box&quot;. It defaults to &quot;table&quot; if Text::Table is installed, to &quot;neat&quot; if it isn't. <p>&quot;table&quot; and &quot;box&quot; require Anno Siegel's Text::Table, which is available from CPAN.</p> </dd>
</dl> <h3>Object construction</h3>
<p>DBIx::Simple has basic support for returning results as objects. The actual construction method has to be provided by the chosen class, making this functionality rather advanced and perhaps unsuited for beginning programmers.</p>
<p>When the &quot;object&quot; or &quot;objects&quot; method is called on the result object returned by one of the query methods, two approaches are tried. In either case, pass the name of a class as the first argument. A prefix of a single colon can be used as an alias for &quot;DBIx::Simple::Result::&quot;, e.g. &quot;:Example&quot; is short for &quot;DBIx::Simple::Result::Example&quot;. Modules are loaded on demand.</p>
<p>The default class when no class is given, is &quot;:RowObject&quot;. It requires Jos Boumans' Object::Accessor, which is available from CPAN.</p>
<p><i>Simple object construction</i></p>
<p>When &quot;object&quot; is given a class that provides a &quot;new&quot; method, but not a &quot;new_from_dbix_simple&quot; method, &quot;new&quot; is called with a list of interleaved column names and values, like a flattened hash, but ordered. &quot;objects&quot; causes &quot;new&quot; to be called multiple times, once for each remaining row.</p>
<p>Example:</p>

<pre>    {
        package DBIx::Simple::Result::ObjectExample;
        sub new {
            my ($class, %args) = @_;
            return bless $class, \%args;
        }
        sub foo { ... }
        sub bar { ... }
    }
    $db-&gt;query('SELECT foo, bar FROM baz')-&gt;object(':ObjectExample')-&gt;foo();
</pre>
<p><i>Advanced object construction</i></p>
<p>When &quot;object&quot; or &quot;objects&quot; is given a class that provides a &quot;new_from_dbix_simple&quot; method, any &quot;new&quot; is ignored, and &quot;new_from_dbix_simple&quot; is called with a list of the DBIx::Simple::Result object and any arguments passed to &quot;object&quot; or &quot;objects&quot;.</p>
<p>&quot;new_from_dbix_simple&quot; is called in scalar context for &quot;object&quot;, and in list context for &quot;objects&quot;. In scalar context, it should fetch <i>exactly one row</i>, and in list context, it should fetch <i>all remaining rows</i>.</p>
<p>Example:</p>

<pre>    {
        package DBIx::Simple::Result::ObjectExample;
        sub new_from_dbix_simple {
            my ($class, $result, @args) = @_;
            return map { bless $class, $_ } $result-&gt;hashes if wantarray;
            return       bless $class, $result-&gt;hash;
        }
        sub foo { ... }
        sub bar { ... }
    }
    $db-&gt;query('SELECT foo, bar FROM baz')-&gt;object(':ObjectExample')-&gt;foo();
</pre> <h2>MISCELLANEOUS</h2>
<p>The mapping methods do not check whether the keys are unique. Rows that are fetched later overwrite earlier ones.</p> <h2>LICENSE</h2>
<p>Pick your favourite OSI approved license :)</p>
<p>http://www.opensource.org/licenses/alphabetical</p> <h2>AUTHOR</h2>
<p>Juerd Waalboer &lt;#####@juerd.nl&gt; &lt;http://juerd.nl/&gt;</p> <h2>SEE ALSO</h2>
<p>perl, perlref</p>
<p>DBI, DBIx::Simple::Examples, SQL::Abstract, DBIx::XHTML_Table</p>
