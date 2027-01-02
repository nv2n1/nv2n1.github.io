---
title: "DBIx::Simple::Examples(3)"
name: "dbix-simple-examples"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-simple-examples/"
description: "DBIx::Simple::Examples – Examples of how to use DBIx::Simple"
---

<p>DBIx::Simple::Examples – Examples of how to use DBIx::Simple</p> <h2>DESCRIPTION</h2>
<p>DBIx::Simple provides a simplified interface to DBI, Perl's powerful database module.</p> <h2>EXAMPLES</h2> <h3>General</h3>
<pre>    #!/usr/bin/perl -w
    use strict;
    use DBIx::Simple;
    # Instant database with DBD::SQLite
    my $db = DBIx::Simple-&gt;connect('dbi:SQLite:dbname=file.dat')
        or die DBIx::Simple-&gt;error;
    # Connecting to a MySQL database
    my $db = DBIx::Simple-&gt;connect(
        'DBI:mysql:database=test',     # DBI source specification
        'test', 'test',                # Username and password
        { RaiseError =&gt; 1 }            # Additional options
    );
    # Using an existing database handle
    my $db = DBIx::Simple-&gt;connect($dbh);
    # Abstracted example: $db-&gt;query($query, @variables)-&gt;what_you_want;
    $db-&gt;commit or die $db-&gt;error;
</pre> <h3>Simple Queries</h3>
<pre>    $db-&gt;query('DELETE FROM foo WHERE id = ?', $id) or die $db-&gt;error;
    for (1..100) {
        $db-&gt;query(
            'INSERT INTO randomvalues VALUES (?, ?)',
            int rand(10),
            int rand(10)
        ) or die $db-&gt;error;
    }
    $db-&gt;query(
        'INSERT INTO sometable VALUES (??)',
        $first, $second, $third, $fourth, $fifth, $sixth
    );
    # (??) is expanded to (?, ?, ?, ?, ?, ?) automatically
</pre> <h3>Single row queries</h3>
<pre>    my ($two)          = $db-&gt;query('SELECT 1 + 1')-&gt;list;
    my ($three, $four) = $db-&gt;query('SELECT 3, 2 + 2')-&gt;list;
    my ($name, $email) = $db-&gt;query(
        'SELECT name, email FROM people WHERE email = ? LIMIT 1',
        $mail
    )-&gt;list;
</pre>
<p>Or, more efficiently:</p>

<pre>    $db-&gt;query('SELECT 1 + 1')-&gt;into(my $two);
    $db-&gt;query('SELECT 3, 2 + 2')-&gt;into(my ($three, $four));
    $db-&gt;query(
        'SELECT name, email FROM people WHERE email = ? LIMIT 1',
        $mail
    )-&gt;into(my ($name, $email));
</pre> <h3>Fetching all rows in one go</h3>
<p><i>One big flattened list (primarily for single column queries)</i></p>

<pre>    my @names = $db-&gt;query('SELECT name FROM people WHERE id &gt; 5')-&gt;flat;
</pre>
<p><i>Rows as array references</i></p>

<pre>    for my $row ($db-&gt;query('SELECT name, email FROM people')-&gt;arrays) {
        print &quot;Name: $row-&gt;[0], Email: $row-&gt;[1]\n&quot;;
    }
</pre>
<p><i>Rows as hash references</i></p>

<pre>    for my $row ($db-&gt;query('SELECT name, email FROM people')-&gt;hashes) {
        print &quot;Name: $row-&gt;{name}, Email: $row-&gt;{email}\n&quot;;
    }
</pre> <h3>Fetching one row at a time</h3>
<p><i>Rows into separate variables</i></p>

<pre>    {
        my $result = $db-&gt;query('SELECT name, email FROM people');
        $result-&gt;bind(my ($name, $email));
        while ($result-&gt;fetch) {
            print &quot;Name: $name, Email: $email\n&quot;;
        }
    }
</pre>
<p>or:</p>

<pre>    {
        my $result = $db-&gt;query('SELECT name, email FROM people');
        while ($result-&gt;into(my ($name, $email))) {
            print &quot;Name: $name, Email: $email\n&quot;;
        }
    }
</pre>
<p><i>Rows as lists</i></p>

<pre>    {
        my $result = $db-&gt;query('SELECT name, email FROM people');
        while (my @row = $result-&gt;list) {
            print &quot;Name: $row[0], Email: $row[1]\n&quot;;
        }
    }
</pre>
<p><i>Rows as array references</i></p>

<pre>    {
        my $result = $db-&gt;query('SELECT name, email FROM people');
        while (my $row = $result-&gt;array) {
            print &quot;Name: $row-&gt;[0], Email: $row-&gt;[1]\n&quot;;
        }
    }
</pre>
<p><i>Rows as hash references</i></p>

<pre>    {
        my $result = $db-&gt;query('SELECT name, email FROM people');
        while (my $row = $result-&gt;hash) {
            print &quot;Name: $row-&gt;{name}, Email: $row-&gt;{email}\n&quot;;
        }
    }
</pre> <h3>Building maps (also fetching all rows in one go)</h3>
<p><i>map</i></p>
<p>A hash of hashes</p>

<pre>    my $customers =
        $db
        -&gt; query('SELECT id, name, location FROM people')
        -&gt; map_hashes('id');
    # $customers = { $id =&gt; { name =&gt; $name, location =&gt; $location }, ... }
</pre>
<p>A hash of arrays</p>

<pre>    my $customers =
        $db
        -&gt; query('SELECT id, name, location FROM people')
        -&gt; map_arrays(0);
    # $customers = { $id =&gt; [ $name, $location ], ... }
</pre>
<p>A hash of values (two-column queries)</p>

<pre>    my $names =
        $db
        -&gt; query('SELECT id, name FROM people')
        -&gt; map;
    # $names = { $id =&gt; $name, ... }
</pre>
<p><i>group</i></p>
<p>A hash of arrays of hashes</p>

<pre>    my $customers =
        $db
        -&gt; query('SELECT id, name, location FROM people')
        -&gt; group_hashes('location');
    # $customers = { $location =&gt; [ { id =&gt; $id, name =&gt; $name }, ... ], ... }
</pre>
<p>A hash of arrays of arrays</p>

<pre>    my $customers =
        $db
        -&gt; query('SELECT id, name, location FROM people')
        -&gt; group_arrays(2);
    # $customers = { $location =&gt; [ [ $id, $name ], ... ], ... }
</pre>
<p>A hash of arrays of values (two-column queries)</p>

<pre>    my $names =
        $db
        -&gt; query('SELECT location, name FROM people')
        -&gt; group;
    # $names = { $location =&gt; [ $name, $name, ... ], ... }
</pre> <h2>EXAMPLES WITH SQL::Interp</h2>
<p>If you have SQL::Interp installed, you can use the semi-abstracting method &quot;iquery&quot;. This works just like &quot;query&quot;, but with parts of the query interleaved with the bind arguments, passed as references.</p>
<p>You should read SQL::Interp. These examples are not enough to fully understand all the possibilities.</p>
<p>The following examples are based on the documentation of SQL::Interp.</p>

<pre>    my $result = $db-&gt;iquery('INSERT INTO table', \%item);
    my $result = $db-&gt;iquery('UPDATE table SET', \%item, 'WHERE y &lt;&gt; ', \2);
    my $result = $db-&gt;iquery('DELETE FROM table WHERE y = ', \2);
    # These two select syntax produce the same result
    my $result = $db-&gt;iquery('SELECT * FROM table WHERE x = ', \$s, 'AND y IN', \@v);
    my $result = $db-&gt;iquery('SELECT * FROM table WHERE', {x =&gt; $s, y =&gt; \@v});
    for ($result-&gt;hashes) { ... }
</pre>
<p>Use a syntax highlighting editor for good visual distinction.</p>
<p>If you need the helper functions &quot;sql&quot; and &quot;sql_type&quot;, you can import them with &quot;use SQL::Interp;&quot;</p> <h2>EXAMPLES WITH SQL::Abstract</h2>
<p>If you have SQL::Abstract installed, you can use the abstracting methods &quot;select&quot;, &quot;insert&quot;, &quot;update&quot;, &quot;delete&quot;. These work like &quot;query&quot;, but instead of a query and bind arguments, use abstracted arguments.</p>
<p>You should read SQL::Abstract. These examples are not enough to fully understand all the possibilities.</p>
<p>The SQL::Abstract object is available (writable) through the &quot;abstract&quot; property.</p>
<p>The following examples are based on the documentation of SQL::Abstract.</p> <h3>Overview</h3>
<p>If you don't like the defaults, just assign a new object:</p>

<pre>    $db-&gt;abstract = SQL::Abstract-&gt;new(
        case    =&gt; 'lower',
        cmp     =&gt; 'like', 
        logic   =&gt; 'and', 
        convert =&gt; 'upper'
    );
</pre>
<p>If you don't assign any object, one will be created automatically using the default options. The SQL::Abstract module is loaded on demand.</p>

<pre>    my $result = $db-&gt;select($table, \@fields, \%where, \@order);
    my $result = $db-&gt;insert($table, \%fieldvals || \@values);
    my $result = $db-&gt;update($table, \%fieldvals, \%where);
    my $result = $db-&gt;delete($table, \%where);
    for ($result-&gt;hashes) { ... }
</pre> <h3>Complete examples</h3>
<p><i>select</i></p>

<pre>    my @tickets = $db-&gt;select(
        'tickets', '*', {
            requestor =&gt; 'inna',
            worker    =&gt; ['nwiger', 'rcwe', 'sfz'],
            status    =&gt; { '!=', 'completed' }
        }
    )-&gt;hashes;
</pre>
<p><i>insert</i></p>
<p>If you already have your data as a hash, inserting becomes much easier:</p>

<pre>    $db-&gt;insert('people', \%data);
</pre>
<p>Instead of:</p>

<pre>    $db-&gt;query(
        q[
            INSERT 
            INTO people (name, phone, address, ...)
            VALUES (??)
        ],
        @data{'name', 'phone', 'address', ... }
    );
</pre>
<p><i>update, delete</i></p>

<pre>    $db-&gt;update(
        'tickets', {
            worker    =&gt; 'juerd',
            status    =&gt; 'completed'
        },
        { id =&gt; $id }
    )
    $db-&gt;delete('tickets', { id =&gt; $id });
</pre>
<p><i>where</i></p>
<p>The &quot;where&quot; method is not wrapped directly, because it doesn't generate a query and thus doesn't really have anything to do with the database module.</p>
<p>But using the &quot;abstract&quot; property, you can still easily access it:</p>

<pre>    my $where = $db-&gt;abstract-&gt;where({ foo =&gt; $foo });
</pre> <h2>EXAMPLES WITH DBIx::XHTML_Table</h2>
<p>If you have DBIx::XHTML_Table installed, you can use the result methods &quot;xto&quot; and &quot;html&quot;.</p>
<p>You should read DBIx::XHTML_Table. These examples are not enough to fully understand what is going on. When reading that documentation, note that you don't have to pass hash references to DBIx::Simple's methods. It is supported, though.</p>
<p>DBIx::XHTML_Table is loaded on demand.</p> <h3>Overview</h3>
<p>To print a simple table, all you have to do is:</p>

<pre>    print $db-&gt;query('SELECT * FROM foo')-&gt;html;
</pre>
<p>Of course, anything that produces a result object can be used. The same thing using the abstraction method &quot;select&quot; would be:</p>

<pre>    print $db-&gt;select('foo', '*')-&gt;html;
</pre>
<p>A DBIx::XHTML_Table object can be generated with the &quot;xto&quot; (<b>X</b>HTML_<b>T</b>able <b>O</b>bject) method:</p>

<pre>    my $table = $db-&gt;query($query)-&gt;xto;
</pre> <h3>Passing attributes</h3>
<p>DBIx::Simple sends the attributes you pass to &quot;html&quot; both to the constructor and the output method. This allows you to specify both HTML attributes (like &quot;bgcolor&quot;) and options for XHTML_Table (like &quot;no_ucfirst&quot; and &quot;no_indent&quot;) all at once:</p>

<pre>    print $result-&gt;html(
        tr         =&gt; { bgcolor =&gt; [ qw/silver white/ ] },
        no_ucfirst =&gt; 1
    );
</pre> <h3>Using an XHTML_Table object</h3>
<p>Not everything can be controlled by passing attributes. For full flexibility, the XHTML_Table object can be used directly:</p>

<pre>    my $table = $db-&gt;query($query)-&gt;xto(
        tr =&gt; { bgcolor =&gt; [ qw/silver white/ ] }
    );
    $table-&gt;set_group('client', 1);
    $table-&gt;calc_totals('credit', '%.2f');
    print $table-&gt;output({ no_ucfirst =&gt; 1 });  # note the {}!
</pre> <h2>EXAMPLES WITH Text::Table</h2>
<dl> 
<dt>&quot;$result-&gt;text(&quot;neat&quot;)&quot;</dt> 
<dd>Neither neat nor pretty, but useful for debugging. Uses DBI's &quot;neat_list&quot; method. Doesn't display column names.  <pre>    '1', 'Camel', 'mammal'
    '2', 'Llama', 'mammal'
    '3', 'Owl', 'bird'
    '4', 'Juerd', undef
    </pre> </dd> 
<dt>&quot;$result-&gt;text(&quot;table&quot;)&quot;</dt> 
<dd>Displays a simple table using ASCII lines.  <pre>    id | animal |  type
    ---+--------+-------
     1 |  Camel | mammal
     2 |  Llama | mammal
     3 |  Owl   | bird
     4 |  Juerd |
    </pre> </dd> 
<dt>&quot;$result-&gt;text(&quot;box&quot;)&quot;</dt> 
<dd>Displays a simple table using ASCII lines, with an outside border.  <pre>    +----+--------+--------+
    | id | animal |  type  |
    +----+--------+--------+
    |  1 |  Camel | mammal |
    |  2 |  Llama | mammal |
    |  3 |  Owl   | bird   |
    |  4 |  Juerd |        |
    +----+--------+--------+
    </pre> </dd>
</dl>
<p>For &quot;table&quot; and &quot;box&quot;, you need Anno Siegel's Text::Table module installed.</p> <h2>AUTHOR</h2>
<p>Juerd Waalboer &lt;juerd@cpan.org&gt; &lt;http://juerd.nl/&gt;</p> <h2>SEE ALSO</h2>
<p>DBIx::Simple, SQL::Abstract</p>
