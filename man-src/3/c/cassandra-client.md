---
title: "Cassandra::Client(3)"
name: "cassandra-client"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cassandra-client/"
description: "Cassandra::Client – Perl library for accessing Cassandra using its binary network protocol"
---

<p>Cassandra::Client – Perl library for accessing Cassandra using its binary network protocol</p> <h2>VERSION</h2>
<p>version 0.21</p> <h2>DESCRIPTION</h2>
<p>&quot;Cassandra::Client&quot; is a Perl library giving its users access to the Cassandra database, through the native protocol. Both synchronous and asynchronous querying is supported, through various common calling styles.</p> <h2>EXAMPLE</h2>
<pre>    use Cassandra::Client;
    my $client= Cassandra::Client-&gt;new(
        contact_points =&gt; [ '127.0.0.1', '192.168.0.1' ],
        username =&gt; &quot;my_user&quot;,
        password =&gt; &quot;my_password&quot;,
        keyspace =&gt; &quot;my_keyspace&quot;,
    );
    $client-&gt;connect;
    $client-&gt;each_page(&quot;SELECT id, column FROM my_table WHERE id=?&quot;, [ 5 ], undef, sub {
        for my $row (@{shift-&gt;rows}) {
            my ($id, $column)= @$row;
            say &quot;$id: $column&quot;;
        }
    });
</pre> <h2>METHODS</h2>
<dl> 
<dt>Cassandra::Client-&gt;new(%options)</dt> 
<dd>Create a new &quot;Cassandra::Client&quot; instance, with the given options.</dd>
</dl> <dl> 
<dt>contact_points</dt> 
<dd><b>Required.</b> Arrayref of seed hosts to use when connecting. Specify more than one for increased reliability. This array is shuffled before use, so that random hosts are picked from the array.</dd> 
<dt>keyspace</dt> 
<dd>Default keyspace to use on all underlying connections. Can be overridden by querying for specific keyspaces, eg &quot;SELECT * FROM system.peers&quot;.</dd> 
<dt>anyevent</dt> 
<dd>Should our internal event loop be based on AnyEvent, or should we just use our own? A true value means enable AnyEvent. Needed for promises to work.</dd> 
<dt>port</dt> 
<dd>Port number to use. Defaults to 9042.</dd> 
<dt>cql_version</dt> 
<dd>CQL version to use. Defaults to the version the server is running. Override only if your client has specific CQL requirements.</dd> 
<dt>compression</dt> 
<dd>Compression method to use. Defaults to the best available version, based on server and client support. Possible values are &quot;snappy&quot;, &quot;lz4&quot;, and &quot;none&quot;.</dd> 
<dt>default_consistency</dt> 
<dd>Default consistency level to use. Defaults to &quot;one&quot;. Can be overridden on a query basis as well, by passing a &quot;consistency&quot; attribute.</dd> 
<dt>default_idempotency</dt> 
<dd>Default value of the &quot;idempotent&quot; query attribute that indicates if a write query may be retried without harm. It defaults to false.</dd> 
<dt>max_page_size</dt> 
<dd>Default max page size to pass to the server. This defaults to 5000. Note that large values can cause trouble on Cassandra. Can be overridden by passing &quot;page_size&quot; in query attributes.</dd> 
<dt>max_connections</dt> 
<dd>Maximum amount of connections to keep open in the Cassandra connection pool. Defaults to 2 for historical reasons, raise this if appropriate.</dd> 
<dt>timer_granularity</dt> 
<dd>Timer granularity used for timeouts. Defaults to 0.1 (100ms). Change this if you're setting timeouts to values lower than a second.</dd> 
<dt>request_timeout</dt> 
<dd>Maximum time to wait for a query, in seconds. Defaults to 11.</dd> 
<dt>warmup</dt> 
<dd>Whether to connect to the full cluster in connect(), or delay that until queries come in.</dd> 
<dt>protocol_version</dt> 
<dd>Cassandra protocol version to use. Currently defaults to 4, can also be set to 3 for compatibility with older versions of Cassandra.</dd>
</dl> 
<dl> 
<dt>$client-&gt;batch($queries[, $attributes])</dt> 
<dd>Run one or more queries, in a batch, on Cassandra. Queries must be specified as an arrayref of &quot;[$query, \@bind]&quot; pairs. <p>Defaults to a <i>logged</i> batch, which can be overridden by passing &quot;logged&quot;, &quot;unlogged&quot; or &quot;counter&quot; as the &quot;batch_type&quot; attribute.</p>  <pre>    $client-&gt;batch([
        [ &quot;INSERT INTO my_table (a, b) VALUES (?, ?)&quot;, [ $row1_a, $row1_b ] ],
        [ &quot;INSERT INTO my_table (a, b) VALUES (?, ?)&quot;, [ $row2_a, $row2_b ] ],
    ], { batch_type =&gt; &quot;unlogged&quot; });
    </pre> </dd> 
<dt>$client-&gt;execute($query[, $bound_parameters[, $attributes]])</dt> 
<dd>Executes a single query on Cassandra, and fetch the results (if any). <p>For queries that have large amounts of result rows and end up spanning multiple pages, &quot;each_page&quot; is the function you need. &quot;execute&quot; does not handle pagination, and may end up missing rows unless pagination is implemented by its user through the &quot;page&quot; attribute.</p>  <pre>    $client-&gt;execute(
        &quot;UPDATE my_table SET column=:new_column WHERE id=:id&quot;,
        { new_column =&gt; 2, id =&gt; 5 },
        { consistency =&gt; &quot;quorum&quot; },
    );
    </pre> <p>The &quot;idempotent&quot; attribute indicates that the query is idempotent and may be retried without harm.</p> </dd> 
<dt>$client-&gt;each_page($query, $bound_parameters, $attributes, $page_callback)</dt> 
<dd>Executes a query and invokes $page_callback with each page of the results, represented as Cassandra::Client::ResultSet objects.  <pre>    # Downloads the entire table from the database, even if it's terabytes in size
    $client-&gt;each_page( &quot;SELECT id, column FROM my_table&quot;, undef, undef, sub {
        my $page= shift;
        for my $row (@{$page-&gt;rows}) {
            say $row-&gt;[0];
        }
    });
    </pre> </dd> 
<dt>$client-&gt;prepare($query)</dt> 
<dd>Prepares a query on the server. &quot;execute&quot; and &quot;each_page&quot; already do this internally, so this method is only useful for preloading purposes (and to check whether queries even compile, I guess).</dd> 
<dt>$client-&gt;<b>shutdown()</b></dt> 
<dd>Disconnect all connections and abort all current queries. After this, the &quot;Cassandra::Client&quot; object considers itself shut down and must be reconstructed with new().</dd> 
<dt>$client-&gt;<b>wait_for_schema_agreement()</b></dt> 
<dd>Wait until all nodes agree on the schema version. Useful after changing table or keyspace definitions.</dd>
</dl> <h2>(A?)SYNCHRONOUS</h2>
<p>It's up to the user to choose which calling style to use: synchronous, asynchronous with promises, or through returned coderefs.</p> <h3>Synchronous</h3>
<p>All &quot;Cassandra::Client&quot; methods are available as synchronous methods by using their normal names. For example, &quot;$client-&gt;connect();&quot; will block until the client has connected. Similarly, &quot;$client-&gt;execute($query)&quot; will wait for the query response. These are arguably not the fastest variants (there's no parallelism in queries) but certainly the most convenient.</p>

<pre>    my $client= Cassandra::Client-&gt;new( ... );
    $client-&gt;connect;
    $client-&gt;execute(&quot;INSERT INTO my_table (id, value) VALUES (?, ?) USING TTL ?&quot;,
        [ 1, &quot;test&quot;, 86400 ],
        { consistency =&gt; &quot;quorum&quot; });
</pre> <h3>Promises</h3>
<p>&quot;Cassandra::Client&quot; methods are also available as promises (see perldoc AnyEvent::XSPromises). This integrates well with other libraries that deal with promises or asynchronous callbacks. Note that for promises to work, &quot;AnyEvent&quot; is required, and needs to be enabled by passing &quot;anyevent =&gt; 1&quot; to &quot;Cassandra::Client-&gt;new()&quot;.</p>
<p>Promise variants are available by prefixing method names with &quot;async_&quot;, eg. &quot;async_connect&quot;, &quot;async_execute&quot;, etc. The usual result of the method is passed to the promise's success handler, or to the failure handler if there was an error.</p>

<pre>    # Asynchronously pages through the result set, processing data as it comes in.
    my $promise= $client-&gt;async_each_page(&quot;SELECT id, column FROM my_table WHERE id=?&quot;, [ 5 ], undef, sub {
        for my $row (@{shift-&gt;rows}) {
            my ($id, $column)= @$row;
            say &quot;Row: $id $column&quot;;
        }
    })-&gt;then(sub {
        say &quot;We finished paging through all the rows&quot;;
    }, sub {
        my $error= shift;
    });
</pre>
<p>Promises normally get resolved from event loops, so for this to work you need one. Normally you would deal with that by collecting all your promises and then waiting for that :</p>

<pre>    use AnyEvent::XSPromises qw/collect/;
    use AnyEvent;
    my @promises= ( ... ); # See other examples
    my $condvar= AnyEvent-&gt;condvar;
    collect(@promises)-&gt;then(sub {
        $condvar-&gt;send;
    }, sub {
        my $error= shift;
        warn &quot;Unhandled error! $error&quot;;
        $condvar-&gt;send;
    });
    $condvar-&gt;recv; # Wait for the promsie to resolve or fail
</pre>
<p>How you integrate this into your infrastructure is of course up to you, and beyond the scope of the &quot;Cassandra::Client&quot; documentation.</p> <h3>Coderefs</h3>
<p>These are the simplest form of asynchronous querying in &quot;Cassandra::Client&quot;. Instead of dealing with complex callback resolution, the client simply returns a coderef that, once invoked, returns what the original method would have retruned.</p>
<p>The variants are available by prefixing method names with &quot;future_&quot;, eg. &quot;future_connect&quot;, &quot;future_execute&quot;, etc. These methods return a coderef.</p>

<pre>    my $coderef= $client-&gt;future_execute(&quot;INSERT INTO table (id, value) VALUES (?, ?), [ $id, $value ]);
    # Do other things
    ...
    # Wait for the query to finish
    $coderef-&gt;();
</pre>
<p>Upon errors, the coderef will die, just like the synchronous methods would. Because of this, invoking the coderef immediately after getting it is equal to using the synchronous methods :</p>

<pre>    # This :
    $client-&gt;connect;
    # Is the same as :
    $client-&gt;future_connect-&gt;();
</pre>
<p>When used properly, coderefs can give a modest performance boost, but their real value is in the ease of use compared to promises.</p> <h2>CAVEATS, BUGS, TODO</h2>
<ul> <li>Thread support is untested. Use at your own risk.</li> <li>The &quot;timestamp&quot; format is implemented naively by returning milliseconds since the UNIX epoch. In Perl you get this number through &quot;time() * 1000&quot;. Trying to save times as &quot;DateTime&quot; objects or strings will not work, and will likely result in warnings and unexpected behavior.</li>
</ul> <h2>AUTHOR</h2>
<p>Tom van der Woerdt &lt;tvdw@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Tom van der Woerdt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
