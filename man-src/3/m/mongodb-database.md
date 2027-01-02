---
title: "MongoDB::Database(3)"
name: "mongodb-database"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-database/"
description: "MongoDB::Database – A MongoDB Database"
---

<p>MongoDB::Database – A MongoDB Database</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>SYNOPSIS</h2>
<pre><code>    # get a Database object via MongoDB::MongoClient
    my $db   = $client-&gt;get_database("foo");
    # get a Collection via the Database object
    my $coll = $db-&gt;get_collection("people");
    # run a command on a database
    my $res = $db-&gt;run_command([ismaster =&gt; 1]);</code></pre><h2>DESCRIPTION</h2>
<p>This class models a MongoDB database. Use it to construct MongoDB::Collection objects. It also provides the &quot;run_command&quot; method and some convenience methods that use it.</p>
<p>Generally, you never construct one of these directly with &quot;new&quot;. Instead, you call &quot;get_database&quot; on a MongoDB::MongoClient object.</p> <h2>USAGE</h2> <h3>Error handling</h3>
<p>Unless otherwise explicitly documented, all methods throw exceptions if an error occurs. The error types are documented in MongoDB::Error.</p>
<p>To catch and handle errors, the Try::Tiny and Safe::Isa modules are recommended:</p>

<pre>    use Try::Tiny;
    use Safe::Isa; # provides $_isa
    try {
        $db-&gt;run_command( @command )
    }
    catch {
        if ( $_-&gt;$_isa(&quot;MongoDB::DuplicateKeyError&quot; ) {
            ...
        }
        else {
            ...
        }
    };
</pre>
<p>To retry failures automatically, consider using Try::Tiny::Retry.</p> <h2>ATTRIBUTES</h2> <h3>name</h3>
<p>The name of the database.</p> <h3>read_preference</h3>
<p>A MongoDB::ReadPreference object. It may be initialized with a string corresponding to one of the valid read preference modes or a hash reference that will be coerced into a new MongoDB::ReadPreference object. By default it will be inherited from a MongoDB::MongoClient object.</p> <h3>write_concern</h3>
<p>A MongoDB::WriteConcern object. It may be initialized with a hash reference that will be coerced into a new MongoDB::WriteConcern object. By default it will be inherited from a MongoDB::MongoClient object.</p> <h3>read_concern</h3>
<p>A MongoDB::ReadConcern object. May be initialized with a hash reference or a string that will be coerced into the level of read concern.</p>
<p>By default it will be inherited from a MongoDB::MongoClient object.</p> <h3>max_time_ms</h3>
<p>Specifies the maximum amount of time in milliseconds that the server should use for working on a query.</p>
<p><b>Note</b>: this will only be used for server versions 2.6 or greater, as that was when the $maxTimeMS meta-operator was introduced.</p> <h3>bson_codec</h3>
<p>An object that provides the &quot;encode_one&quot; and &quot;decode_one&quot; methods, such as from BSON. It may be initialized with a hash reference that will be coerced into a new BSON object. By default it will be inherited from a MongoDB::MongoClient object.</p> <h2>METHODS</h2> <h3>client</h3>
<pre>    $client = $db-&gt;client;
</pre>
<p>Returns the MongoDB::MongoClient object associated with this object.</p> <h3>list_collections</h3>
<pre>    $result = $coll-&gt;list_collections( $filter );
    $result = $coll-&gt;list_collections( $filter, $options );
</pre>
<p>Returns a MongoDB::QueryResult object to iterate over collection description documents. These will contain &quot;name&quot; and &quot;options&quot; keys like so:</p>

<pre>    use boolean;
    {
        name =&gt; &quot;my_capped_collection&quot;,
        options =&gt; {
            capped =&gt; true,
            size =&gt; 10485760,
        }
    },
</pre>
<p>An optional filter document may be provided, which cause only collection description documents matching a filter expression to be returned. See the listCollections command documentation &lt;http://docs.mongodb.org/manual/reference/command/listCollections/&gt; for more details on filtering for specific collections.</p>
<p>A hash reference of options may be provided. Valid keys include:</p>
<ul> <li>&quot;batchSize&quot; – the number of documents to return per batch.</li> <li>&quot;maxTimeMS&quot; – the maximum amount of time in milliseconds to allow the command to run. (Note, this will be ignored for servers before version 2.6.)</li> <li>&quot;nameOnly&quot; - query and return names of the collections only. Defaults to false. (Note, this will be ignored for servers before version 4.0)</li> <li>&quot;session&quot; - the session to use for these operations. If not supplied, will use an implicit session. For more information see MongoDB::ClientSession</li>
</ul>
<p><b>NOTE</b>: When using &quot;nameOnly&quot;, the filter query must be empty or must only query the &quot;name&quot; field or else no documents will be found.</p> <h3>collection_names</h3>
<pre>    my @collections = $database-&gt;collection_names;
    my @collections = $database-&gt;collection_names( $filter );
    my @collections = $database-&gt;collection_names( $filter, $options );
</pre>
<p>Returns the list of collections in this database.</p>
<p>An optional filter document may be provided, which cause only collection description documents matching a filter expression to be returned. See the listCollections command documentation &lt;http://docs.mongodb.org/manual/reference/command/listCollections/&gt; for more details on filtering for specific collections.</p>
<p>A hashref of options may also be provided.</p>
<p>Valid options include:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;session&quot; - the session to use for these operations. If not supplied, will use an implicit session. For more information see MongoDB::ClientSession</dd>
</dl>
<p><b>Warning:</b> if the number of collections is very large, this may return a very large result. Either pass an appropriate filter, or use &quot;list_collections&quot; to iterate over collections instead.</p> <h3>get_collection, coll</h3>
<pre>    my $collection = $database-&gt;get_collection('foo');
    my $collection = $database-&gt;get_collection('foo', $options);
    my $collection = $database-&gt;coll('foo', $options);
</pre>
<p>Returns a MongoDB::Collection for the given collection name within this database.</p>
<p>It takes an optional hash reference of options that are passed to the MongoDB::Collection constructor.</p>
<p>The &quot;coll&quot; method is an alias for &quot;get_collection&quot;.</p> <h3>get_gridfsbucket, gfs</h3>
<pre>    my $grid = $database-&gt;get_gridfsbucket;
    my $grid = $database-&gt;get_gridfsbucket($options);
    my $grid = $database-&gt;gfs($options);
</pre>
<p>This method returns a MongoDB::GridFSBucket object for storing and retrieving files from the database.</p>
<p>It takes an optional hash reference of options that are passed to the MongoDB::GridFSBucket constructor.</p>
<p>See MongoDB::GridFSBucket for more information.</p>
<p>The &quot;gfs&quot; method is an alias for &quot;get_gridfsbucket&quot;.</p> <h3>drop</h3>
<pre>    $database-&gt;drop;
</pre>
<p>Deletes the database.</p>
<p>A hashref of options may also be provided.</p>
<p>Valid options include:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;session&quot; - the session to use for these operations. If not supplied, will use an implicit session. For more information see MongoDB::ClientSession</dd>
</dl> <h3>run_command</h3>
<pre>    my $output = $database-&gt;run_command([ some_command =&gt; 1 ]);
    my $output = $database-&gt;run_command(
        [ some_command =&gt; 1 ],
        { mode =&gt; 'secondaryPreferred' }
    );
    my $output = $database-&gt;run_command(
        [ some_command =&gt; 1 ],
        $read_preference,
        $options
    );
</pre>
<p>This method runs a database command. The first argument must be a document with the command and its arguments. It should be given as an array reference of key-value pairs or a Tie::IxHash object with the command name as the first key. An error will be thrown if the command is not an ordered document.</p>
<p>By default, commands are run with a read preference of 'primary'. An optional second argument may specify an alternative read preference. If given, it must be a MongoDB::ReadPreference object or a hash reference that can be used to construct one.</p>
<p>A hashref of options may also be provided.</p>
<p>Valid options include:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;session&quot; - the session to use for these operations. If not supplied, will use an implicit session. For more information see MongoDB::ClientSession</dd>
</dl>
<p>It returns the output of the command (a hash reference) on success or throws a MongoDB::DatabaseError exception if the command fails.</p>
<p>For a list of possible database commands, run:</p>

<pre>    my $commands = $db-&gt;run_command([listCommands =&gt; 1]);
</pre>
<p>There are a few examples of database commands in the &quot;DATABASE COMMANDS&quot; in MongoDB::Examples section. See also core documentation on database commands: &lt;http://dochub.mongodb.org/core/commands&gt;.</p> <h3>aggregate</h3>
<p>Runs a query using the MongoDB 3.6+ aggregation framework and returns a MongoDB::QueryResult object.</p>
<p>The first argument must be an array-ref of aggregation pipeline &lt;http://docs.mongodb.org/manual/core/aggregation-pipeline/&gt; documents. Each pipeline document must be a hash reference.</p>
<p>The server supports several collection-less aggregation source stages like $currentOp and $listLocalSessions.</p>

<pre>    $result = $database-&gt;aggregate( [
        {
            &quot;\$currentOp&quot; =&gt; {
                allUsers =&gt; true,
            },
        },
    ] );
</pre>
<p>See Aggregation &lt;http://docs.mongodb.org/manual/aggregation/&gt; in the MongoDB manual for more information on how to construct aggregation queries.</p> <h3>watch</h3>
<p>Watches for changes on this database.</p>
<p>Perform an aggregation with an implicit initial $changeStream stage and returns a MongoDB::ChangeStream result which can be used to iterate over the changes in the database. This functionality is available since MongoDB 4.0.</p>

<pre>    my $stream = $db-&gt;watch();
    my $stream = $db-&gt;watch( \@pipeline );
    my $stream = $db-&gt;watch( \@pipeline, \%options );
    while (1) {
        # This inner loop will only run until no more changes are
        # available.
        while (my $change = $stream-&gt;next) {
            # process $change
        }
    }
</pre>
<p>The returned stream will not block forever waiting for changes. If you want to respond to changes over a longer time use &quot;maxAwaitTimeMS&quot; and regularly call &quot;next&quot; in a loop.</p>
<p>See &quot;watch&quot; in MongoDB::Collection for details on usage and available options.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
