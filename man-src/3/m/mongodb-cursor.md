---
title: "MongoDB::Cursor(3)"
name: "mongodb-cursor"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-cursor/"
description: "MongoDB::Cursor – A lazy cursor for Mongo query results"
---

<p>MongoDB::Cursor – A lazy cursor for Mongo query results</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>SYNOPSIS</h2>
<pre><code>    while (my $object = $cursor-&gt;next) {
        ...
    }
    my @objects = $cursor-&gt;all;</code></pre><h2>USAGE</h2> <h3>Multithreading</h3>
<p><b>NOTE</b>: Per threads documentation, use of Perl threads is discouraged by the maintainers of Perl and the MongoDB Perl driver does not test or provide support for use with threads.</p>
<p>Cursors are cloned in threads, but not reset. Iterating the same cursor from multiple threads will give unpredictable results. Only iterate from a single thread.</p> <h2>ATTRIBUTES</h2> <h3>started_iterating</h3>
<p>A boolean indicating if this cursor has queried the database yet. Methods modifying the query will complain if they are called after the database is queried.</p> <h2>QUERY MODIFIERS</h2>
<p>These methods modify the query to be run. An exception will be thrown if they are called after results are iterated.</p> <h3>immortal</h3>
<pre>    $cursor-&gt;immortal(1);
</pre>
<p>Ordinarily, a cursor &quot;dies&quot; on the database server after a certain length of time (approximately 10 minutes), to prevent inactive cursors from hogging resources. This option indicates that a cursor should not die until all of its results have been fetched or it goes out of scope in Perl.</p>
<p>Boolean value, defaults to 0.</p>
<p>Note: &quot;immortal&quot; only affects the server-side timeout. If you are getting client-side timeouts you will need to change your client configuration. See &quot;max_time_ms&quot; in MongoDB::MongoClient and &quot;socket_timeout_ms&quot; in MongoDB::MongoClient.</p>
<p>Returns this cursor for chaining operations.</p> <h3>fields</h3>
<pre>    $coll-&gt;insert({name =&gt; &quot;Fred&quot;, age =&gt; 20});
    my $cursor = $coll-&gt;find-&gt;fields({ name =&gt; 1 });
    my $obj = $cursor-&gt;next;
    $obj-&gt;{name}; &quot;Fred&quot;
    $obj-&gt;{age}; # undef
</pre>
<p>Selects which fields are returned. The default is all fields. When fields are specified, _id is returned by default, but this can be disabled by explicitly setting it to &quot;0&quot;. E.g. &quot;_id =&gt; 0&quot;. Argument must be either a hash reference or a Tie::IxHash object.</p>
<p>See Limit fields to return &lt;http://docs.mongodb.org/manual/tutorial/project-fields-from-query-results/&gt; in the MongoDB documentation for details.</p>
<p>Returns this cursor for chaining operations.</p> <h3>sort</h3>
<pre>    # sort by name, descending
    $cursor-&gt;sort([name =&gt; -1]);
</pre>
<p>Adds a sort to the query. Argument is either a hash reference or a Tie::IxHash or an array reference of key/value pairs. Because hash references are not ordered, do not use them for more than one key.</p>
<p>Returns this cursor for chaining operations.</p> <h3>limit</h3>
<pre>    $cursor-&gt;limit(20);
</pre>
<p>Sets cursor to return a maximum of N results.</p>
<p>Returns this cursor for chaining operations.</p> <h3>max_await_time_ms</h3>
<pre>    $cursor-&gt;max_await_time_ms( 500 );
</pre>
<p>The maximum amount of time in milliseconds for the server to wait on new documents to satisfy a tailable cursor query. This only applies to a cursor of type 'tailble_await'. This is ignored if the cursor is not a 'tailable_await' cursor or the server version is less than version 3.2.</p>
<p>Returns this cursor for chaining operations.</p> <h3>max_time_ms</h3>
<pre>    $cursor-&gt;max_time_ms( 500 );
</pre>
<p>Causes the server to abort the operation if the specified time in milliseconds is exceeded.</p>
<p>Returns this cursor for chaining operations.</p> <h3>tailable</h3>
<pre>    $cursor-&gt;tailable(1);
</pre>
<p>If a cursor should be tailable. Tailable cursors can only be used on capped collections and are similar to the &quot;tail -f&quot; command: they never die and keep returning new results as more is added to a collection.</p>
<p>They are often used for getting log messages.</p>
<p>Boolean value, defaults to 0.</p>
<p>If you want the tailable cursor to block for a few seconds, use &quot;tailable_await&quot; instead. <b>Note</b> calling this with a false value disables tailing, even if &quot;tailable_await&quot; was previously called.</p>
<p>Returns this cursor for chaining operations.</p> <h3>tailable_await</h3>
<pre>    $cursor-&gt;tailable_await(1);
</pre>
<p>Sets a cursor to be tailable and block for a few seconds if no data is immediately available.</p>
<p>Boolean value, defaults to 0.</p>
<p>If you want the tailable cursor without blocking, use &quot;tailable&quot; instead. <b>Note</b> calling this with a false value disables tailing, even if &quot;tailable&quot; was previously called.</p> <h3>skip</h3>
<pre>    $cursor-&gt;skip( 50 );
</pre>
<p>Skips the first N results.</p>
<p>Returns this cursor for chaining operations.</p> <h3>hint</h3>
<p>Hint the query to use a specific index by name:</p>

<pre>    $cursor-&gt;hint(&quot;index_name&quot;);
</pre>
<p>Hint the query to use index based on individual keys and direction:</p>

<pre>    $cursor-&gt;hint([field_1 =&gt; 1, field_2 =&gt; -1, field_3 =&gt; 1]);
</pre>
<p>Use of a hash reference should be avoided except for single key indexes.</p>
<p>The hint must be a string or ordered document.</p>
<p>Returns this cursor for chaining operations.</p> <h3>partial</h3>
<pre>    $cursor-&gt;partial(1);
</pre>
<p>If a shard is down, mongos will return an error when it tries to query that shard. If this is set, mongos will just skip that shard, instead.</p>
<p>Boolean value, defaults to 0.</p>
<p>Returns this cursor for chaining operations.</p> <h3>read_preference</h3>
<pre>    $cursor-&gt;read_preference($read_preference_object);
    $cursor-&gt;read_preference('secondary', [{foo =&gt; 'bar'}]);
</pre>
<p>Sets read preference for the cursor's connection.</p>
<p>If given a single argument that is a MongoDB::ReadPreference object, the read preference is set to that object. Otherwise, it takes positional arguments: the read preference mode and a tag set list, which must be a valid mode and tag set list as described in the MongoDB::ReadPreference documentation.</p>
<p>Returns this cursor for chaining operations.</p> <h2>QUERY INTROSPECTION AND RESET</h2>
<p>These methods run introspection methods on the query conditions and modifiers stored within the cursor object.</p> <h3>explain</h3>
<pre>    my $explanation = $cursor-&gt;explain;
</pre>
<p>This will tell you the type of cursor used, the number of records the DB had to examine as part of this query, the number of records returned by the query, and the time in milliseconds the query took to execute.</p>
<p>See also core documentation on explain: &lt;http://dochub.mongodb.org/core/explain&gt;.</p> <h2>QUERY ITERATION</h2>
<p>These methods allow you to iterate over results.</p> <h3>result</h3>
<pre>    my $result = $cursor-&gt;result;
</pre>
<p>This method will execute the query and return a MongoDB::QueryResult object with the results.</p>
<p>The &quot;has_next&quot;, &quot;next&quot;, and &quot;all&quot; methods call &quot;result&quot; internally, which executes the query &quot;on demand&quot;.</p>
<p>Iterating with a MongoDB::QueryResult object directly instead of a MongoDB::Cursor will be slightly faster, since the MongoDB::Cursor methods below just internally call the corresponding method on the result object.</p> <h3>has_next</h3>
<pre>    while ($cursor-&gt;has_next) {
        ...
    }
</pre>
<p>Checks if there is another result to fetch. Will automatically fetch more data from the server if necessary.</p> <h3>next</h3>
<pre>    while (my $object = $cursor-&gt;next) {
        ...
    }
</pre>
<p>Returns the next object in the cursor. Will automatically fetch more data from the server if necessary. Returns undef if no more data is available.</p> <h3>batch</h3>
<pre>    while (my @batch = $cursor-&gt;batch) {
        ...
    }
</pre>
<p>Returns the next batch of data from the cursor. Will automatically fetch more data from the server if necessary. Returns an empty list if no more data is available.</p> <h3>all</h3>
<pre>    my @objects = $cursor-&gt;all;
</pre>
<p>Returns a list of all objects in the result.</p> <h3>reset</h3>
<p>Resets the cursor. After being reset, pre-query methods can be called on the cursor (sort, limit, etc.) and subsequent calls to result, next, has_next, or all will re-query the database.</p> <h3>info</h3>
<p>Returns a hash of information about this cursor. This is intended for debugging purposes and users should not rely on the contents of this method for production use. Currently the fields are:</p>
<ul> <li>&quot;cursor_id&quot; -- the server-side id for this cursor. See below for details.</li> <li>&quot;num&quot; -- the number of results received from the server so far</li> <li>&quot;at&quot; -- the (zero-based) index of the document that will be returned next from &quot;next&quot;</li> <li>&quot;flag&quot; -- if the database could not find the cursor or another error occurred, &quot;flag&quot; may contain a hash reference of flags set in the response (depending on the error). See &lt;http://www.mongodb.org/display/DOCS/Mongo+Wire+Protocol#MongoWireProtocol-OPREPLY&gt; for a full list of flag values.</li> <li>&quot;start&quot; -- the index of the result that the current batch of results starts at.</li>
</ul>
<p>If the cursor has not yet executed, only the &quot;num&quot; field will be returned with a value of 0.</p>
<p>The &quot;cursor_id&quot; could appear in one of three forms:</p>
<ul> <li>MongoDB::CursorID object (a blessed reference to an 8-byte string)</li> <li>A perl scalar (an integer)</li> <li>A Math::BigInt object (64 bit integer on 32-bit perl)</li>
</ul>
<p>When the &quot;cursor_id&quot; is zero, there are no more results to fetch.</p> <h2>SEE ALSO</h2>
<p>Core documentation on cursors: &lt;http://dochub.mongodb.org/core/cursors&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
