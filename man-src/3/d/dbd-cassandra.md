---
title: "DBD::Cassandra(3)"
name: "dbd-cassandra"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-cassandra/"
description: "DBD::Cassandra – DBI database backend for Cassandra"
---

<p>DBD::Cassandra – DBI database backend for Cassandra</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>DESCRIPTION</h2>
<p><b>DBD::Cassandra</b> is a Perl5 Database Interface driver for Cassandra, using the CQL3 query language.</p> <h2>EXAMPLE</h2>
<pre>    use DBI;
    my $dbh = DBI-&gt;connect(&quot;dbi:Cassandra:host=localhost;keyspace=test&quot;, $user, $password, { RaiseError =&gt; 1 });
    my $rows = $dbh-&gt;selectall_arrayref(&quot;SELECT id, field_one, field_two FROM some_table&quot;);
    for my $row (@$rows) {
        # Do something with your row
    }
    $dbh-&gt;do(&quot;INSERT INTO some_table (id, field_one, field_two) VALUES (?, ?, ?)&quot;,
        { Consistency =&gt; &quot;quorum&quot; },
        1, &quot;String value&quot;, 38962986
    );
    $dbh-&gt;disconnect;
</pre> <h3>Configuration</h3>
<dl> 
<dt>Database handles</dt> 
<dd> <pre>    use DBI;
    $dsn = &quot;dbi:Cassandra:database=$database&quot;;
    $dsn = &quot;dbi:Cassandra:keyspace=$keyspace;host=$hostname;port=$port&quot;;
    $dsn = &quot;dbi:Cassandra:keyspace=$keyspace;consistency=local_quorum&quot;;
    my $dbh = DBI-&gt;connect($dsn, $username, $password);
    </pre> </dd>
</dl> <dl> 
<dt>keyspace</dt> 
 
<dt>database</dt> 
 
<dt>db</dt> 
<dd>Optionally, a keyspace to use by default. If this is not specified, all queries must include the keyspace name.</dd> 
<dt>hostname</dt> 
 
<dt>hosts</dt> 
<dd>Hostname to initially connect to. Defaults to &quot;localhost&quot;. Can be comma-separated to specify multiple hosts.</dd> 
<dt>port</dt> 
<dd>Port number to connect to. Defaults to 9042</dd> 
<dt>compression</dt> 
<dd>The compression method we should use for the connection. Currently Cassandra allows &quot;lz4&quot; and &quot;snappy&quot;. Defaults to the algorithm with the best compression ratio, if the server supports it. Compression can be disabled by setting &quot;compression=none&quot;. <p>Only used for data frames longer than 512 bytes, smaller frames get sent uncompressed.</p> </dd> 
<dt>cql_version</dt> 
<dd>There are several versions of the CQL language and this option lets you pick one. Defaults to the highest available version. Consult your Cassandra manual to see which versions your database supports.</dd> 
<dt>consistency</dt> 
<dd>See the chapter on consistency levels</dd> 
<dt>request_timeout</dt> 
<dd>Maximum amount of time (in seconds) to wait for a Cassandra network operation to finish.</dd> 
<dt>read_timeout</dt> 
 
<dt>write_timeout</dt> 
<dd><b>Deprecated</b>. These two are summed and used as &quot;request_timeout&quot;.</dd> 
<dt>tls</dt> 
<dd>Boolean (1|0); whether to use TLS. Defaults to off.</dd>
</dl> 
<dl> 
<dt>Statement handles</dt> 
<dd> <pre>    my $sth= $dbh-&gt;prepare('SELECT &quot;id&quot;, &quot;field1&quot;, &quot;field2&quot; FROM table_name WHERE id=?', { Consistency =&gt; 'one' });
    </pre> </dd>
</dl> <dl> 
<dt>async</dt> 
<dd>See &quot;asynchronous queries&quot;.</dd> 
<dt>consistency</dt> 
<dd>See &quot;consistency levels&quot;.</dd> 
<dt>per_page</dt> 
<dd>Cassandra supports pagination through result sets, to avoid having the entire result set in memory.  <pre>    my $sth = $dbh-&gt;prepare('SELECT id FROM tablename', { PerPage =&gt; 1000 });
    $sth-&gt;execute;
    while (my $row = $sth-&gt;fetchrow_arrayref()) {
        print &quot;$row-&gt;[0]\n&quot;;
    }
    </pre> <p>It is important to keep in mind that this mode can cause errors while fetching rows, as extra queries may be executed by the driver internally.</p> </dd>
</dl>  <h2>COLLECTION TYPES</h2>
<p>Cassandra supports collection types natively, eg. &quot;list&quot; and &quot;map&quot;. <b>DBD::Cassandra</b> translates them to native Perl types, eg. hashes and arrays.</p>
<p>When doing queries, placeholders can be substituted by these collections. For example, inserting a map into a table is done by passing a Perl hash.</p>

<pre>    my $sth= $dbh-&gt;prepare('INSERT INTO some_table (id, value) VALUES (?,?);');
    $sth-&gt;execute(5, { days =&gt; 15 });
</pre>
<p>This will also work for &quot;IN&quot; queries, which accept an array.</p>

<pre>    my $sth= $dbh-&gt;prepare('SELECT id, value FROM some_table WHERE id IN ?');
    $sth-&gt;execute([1, 2, 3]);
    my $rows= $sth-&gt;fetchall_arrayref();
</pre> <h2>ASYNCHRONOUS QUERIES</h2>
<pre>    my $sth= $dbh-&gt;prepare(&quot;SELECT id FROM some_table WHERE x=?&quot;,
        { async =&gt; 1 });
    $sth-&gt;execute(5);
    some_other_function();
    while (my $row = $sth-&gt;fetchrow_arrayref()) {
        print &quot;$row-&gt;[0]\n&quot;;
    }
</pre>
<p><b>DBD::Cassandra</b> supports asynchronous queries in an easy to use form. When &quot;async =&quot; 1&gt; is passed to &quot;prepare()&quot;, any subsequent executes on the handle are not read back immediately. Instead, these are delayed until the result is actually needed.</p>
<p>For inserts and other writes, a convenience method &quot;x_finish_async&quot; is provided, which returns an approximation to what &quot;execute()&quot; would have returned in an non-asynchronous context. This method also raises errors, if needed.</p>

<pre>    my $sth= $dbh-&gt;prepare(&quot;INSERT INTO table (a, b) VALUES (?, ?)&quot;,
        { async =&gt; 1 });
    $sth-&gt;execute(5, 6);
    some_other_function_that_takes_a_while();
    $sth-&gt;x_finish_async;
</pre> <h3>Performance considerations</h3>
<p>When using asynchronous queries, some previously premature optimizations become relevant. For example, it is very helpful to re-use statement handles in large volumes of inserts :</p>

<pre>    my @dataset_to_insert= ([1, 2, 3, 4], [5, 6, 7, 8]);
    my (@pending, @reusable);
    while (my $row= shift @dataset_to_insert) {
        my $sth= (shift @reusable) || $dbh-&gt;prepare(
            &quot;INSERT INTO some_table (a, b, c, d) VALUES (?, ?, ?, ?)&quot;
        );
        $sth-&gt;execute(@$row);
        push @pending, $sth;
        if (@pending &gt; 500) { # Tune this number!
            my $pending_sth= shift @pending;
            $pending_sth-&gt;x_finish_async;
            push @reusable, $pending_sth;
        }
    }
    $_-&gt;x_finish_async for @pending;
</pre> <h2>CONSISTENCY LEVELS</h2>
<pre>    $dbh-&gt;do(&quot;INSERT INTO some_table (id, field_name) VALUES (?, ?)&quot;,
        { Consistency =&gt; &quot;quorum&quot; },
        @values
    );
</pre>
<p><b>DBD::Cassandra</b> accepts a <i>Consistency</i> attribute for statements. Supported consistency levels are &quot;any&quot;, &quot;one&quot;, &quot;two&quot;, &quot;three&quot;, &quot;quorum&quot;, &quot;all&quot;, &quot;local_quorum&quot;, &quot;each_quorum&quot;, &quot;serial&quot;, &quot;local_serial&quot; and &quot;local_one&quot;.</p>
<p>This attribute is ignored on statements that do not support it, such as &quot;CREATE&quot;.</p>
<p>A global consistency level can be defined as part of the DSN.</p> <h2>CAVEATS, BUGS, TODO</h2>
<ul> <li>There is currently no support for transactions. &quot;begin_work&quot; will die if you try to use it.</li> <li>Thread support is untested. Use at your own risk.</li> <li>The &quot;timestamp&quot; format is implemented naively by returning milliseconds since the UNIX epoch. In Perl you get this number through &quot;time() * 1000&quot;. Trying to save times as &quot;DateTime&quot; objects or strings will not work, and will likely result in warnings and unexpected behavior.</li> <li>When using asynchronous queries, more functions than just <b>execute()</b> may throw errors. It is recommended that you enable RaiseError. If this is not possible, it should also suffice to call &quot;$sth-&quot;x_finish_async&gt; and check its return value before reading any data from the handle.</li> <li>Cassandra/CQL3 is strict about the queries you write. When switching from other databases, such as MySQL, this may come as a surprise. This module supports &quot;quote(..)&quot;, but try to use prepared statements instead. They will save you a lot of trouble.</li>
</ul> <h2>UPGRADING</h2> <h3>From versions 0.25 and lower</h3>
<p>As of &quot;DBD::Cassandra&quot; 0.51, this module uses &quot;Cassandra::Client&quot; internally. The unit tests from the previous release all still pass, but there are subtle changes :</p>
<dl> 
<dt>read_timeout/write_timeout are deprecated, use request_timeout instead</dt> 
 
<dt>the driver now manages a pool of connections internally</dt> 
<dd>Instead of only connecting to the one specified host, multiple hosts can be passed as seed-hosts. These are then used to bootstrap the actual internal pool of connections.</dd>
</dl> <h3>From versions 0.24 and lower</h3>
<p>Prior to version 0.25 there was a bug corrupting float and double values as they were stored in the database. The endianness on these values was wrong, which only shows when reading stored data back in an application written using a different driver.</p>
<p>If you were writing float or double values using a DBD::Cassandra prior to 0.25, please be careful with this upgrade. A way to rewrite your values between the two formats is :</p>

<pre>    my $good_float = unpack('f&gt;', pack('f', $bad_float));
    my $good_double= unpack('d&gt;', pack('d', $bad_double));
</pre>
<p>If you never used a DBD::Cassandra version prior to 0.25, or do not use floats or doubles, this bug does not affect you and upgrading to 0.25 is safe.</p> <h2>AUTHOR</h2>
<p>Tom van der Woerdt &lt;tvdw@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Tom van der Woerdt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
