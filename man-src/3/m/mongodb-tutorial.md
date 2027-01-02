---
title: "MongoDB::Tutorial(3)"
name: "mongodb-tutorial"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-tutorial/"
description: "MongoDB::Tutorial – Getting started with MongoDB"
---

<p>MongoDB::Tutorial – Getting started with MongoDB</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>DESCRIPTION</h2>
<p>The tutorial runs through the basic functionality of the MongoDB package. This is a good starting point if you have never used MongoDB before.</p>
<p>The tutorial assumes that you are running a <b>standalone</b> MongoDB database server (i.e. not a replica set) locally on the default port. You can download MongoDB from &lt;http://www.mongodb.org&gt;.</p> <h2>TERMINOLOGY</h2>
<p>Document-oriented database terms and their relational equivalents:</p>
<dl> 
<dt>Database</dt> 
<dd>Database</dd> 
<dt>Collection</dt> 
<dd>Table</dd> 
<dt>Document</dt> 
<dd>Record or row</dd> 
<dt>BSON::OID</dt> 
<dd>Autoincrementing primary key</dd>
</dl> <h2>PREAMBLE</h2>
<p>To use MongoDB, you'll usually just start with:</p>

<pre>    use MongoDB;
</pre>
<p>The MongoDB module loads most of the modules you'll need to interact with MongoDB:</p>
<ul> <li>MongoDB::MongoClient</li> <li>MongoDB::Database</li> <li>MongoDB::Collection</li> <li>Query result classes like MongoDB::Cursor and MongoDB::QueryResult</li> <li>Write result classes like MongoDB::InsertOneResult and MongoDB::UpdateResult</li>
</ul> <h2>CONNECTING</h2>
<p>To get started, we have to connect to the database server. Because it's running locally on the default port, we need not pass any parameters to the connect method.</p>

<pre>    my $client = MongoDB-&gt;connect();
</pre>
<p>Now we we have a client connected to the MongoDB server. Next we need a database to work with, we'll call it &quot;tutorial&quot;. You need not do anything special to create the database, MongoDB will create it on the fly.</p>

<pre>    my $db = $client-&gt;get_database( 'tutorial' );
</pre>
<p>The last part of the preliminary setup is to choose a collection. We'll be using the &quot;users&quot; collection to start out.</p>

<pre>    my $users = $db-&gt;get_collection( 'users' );
</pre>
<p>Again, there is no need to create the collection in advance, it will be created as needed.</p>
<p>The ns method is a short cut to get a MongoDB::Collection object direct from the client.</p>

<pre>    my $users = $client-&gt;ns(&quot;tutorial.users&quot;);
</pre> <h2>CRUD</h2> <h3>Creating Documents</h3>
<p><i>Inserting</i></p>
<p>To add a document to the collection, we use the insert_one function. It takes a hash reference which is saved to the collection.</p>

<pre>    $users-&gt;insert_one( {
        &quot;name&quot; =&gt; &quot;Joe&quot;,
        &quot;age&quot; =&gt; 52,
        &quot;likes&quot; =&gt; [qw/skiing math ponies/]
    });
</pre>
<p>Now there is a user in the collection.</p>
<p><i>BSON::OIDs</i></p>
<p>When a document is inserted, it is given a &quot;_id&quot; field if one does not already exist. By default, this field is a BSON::OID, 12 bytes that are guaranteed to be unique. The &quot;_id&quot; field of the inserted document is returned in a MongoDB::InsertOneResult object by the &quot;insert_one&quot; method.</p>

<pre>    my $result = $users-&gt;insert_one({&quot;name&quot; =&gt; &quot;Bill&quot;});
    my $id     = $result-&gt;inserted_id;
</pre>
<p>An efficient way to insert documents is to send many at a time to the database by using insert_many, which returns a MongoDB::InsertManyResult describing the documents inserted.</p>

<pre>    my $result = $users-&gt;insert_many(\@many_users);
</pre> <h3>Retrieving Documents</h3>
<p><i>Queries</i></p>
<p>To retrieve documents that were saved to a collection, we can use the find method.</p>

<pre>    my $all_users = $users-&gt;find;
</pre>
<p>To query for certain criteria, say, all users named Joe, pass the query a hash with the key/value pair you wish to match:</p>

<pre>    my $some_users = $users-&gt;find({&quot;name&quot; =&gt; &quot;Joe&quot;});
</pre>
<p>You can match array elements in your queries; for example, to find all users who like math:</p>

<pre>    my $geeks = $users-&gt;find({&quot;likes&quot; =&gt; &quot;math&quot;});
</pre>
<p>This being Perl, it is important to mention that you can also use regular expressions to search for strings. If you wanted to find all users with the name John and all variations of said name, you could do:</p>

<pre>    my $john = $users-&gt;find({&quot;name&quot; =&gt; qr/joh?n/i});
</pre>
<p>See &quot;Regular Expressions&quot; in MongoDB::DataTypes for more information.</p>
<p><i>Ranges</i></p>
<p>As queries are hashes, they use a special syntax to express comparisons, such as &quot;x &lt; 4&quot;. To make the query a valid hash, MongoDB uses $-prefixed terms. For example, &quot;x &lt; 4&quot; could be expressed by:</p>

<pre>    my $doc321 = $collection-&gt;find({'x' =&gt; { '$lt' =&gt; 4 }});
</pre>
<p>Comparison operators can be combined to get a range:</p>

<pre>    my $doc32 = $collection-&gt;find({'x' =&gt; { '$gte' =&gt; 2, '$lt' =&gt; 4 }});
</pre>
<p><i>Cursors</i></p>
<p>&quot;find&quot; returns a MongoDB::Cursor, which can be iterated over. It lazily loads results from the database. The following prints all of the users' names:</p>

<pre>    while (my $doc = $all_users-&gt;next) {
        print $doc-&gt;{'name'}.&quot;\n&quot;;
    }
</pre>
<p>A cursor can also be converted into an array of hash references. For example, to print the &quot;name&quot; field of the first result:</p>

<pre>    my @arr = $geeks-&gt;all;
    print $arr[0]-&gt;{'name'}.&quot;\n&quot;;
</pre> <h3>Updating Documents</h3>
<p><i>&quot;$&quot;</i><i>-operators</i></p>
<p>To change a document after it has been saved to the database, you must pass update_one (or update_many to change many documents at once) two arguments. The first is a query argument, identical to the previous section, to identify the document you want to change. The second is an argument that describes the change that you wish to make.</p>
<p>The change is described by $-prefixed descriptors. For example, to increment a field, we would write:</p>

<pre>    $users-&gt;update_one({&quot;_id&quot; =&gt; $id}, {'$inc' =&gt; {'age' =&gt; 1}});
</pre>
<p>To add an element to an array, we can use $push. So, to add an element to the &quot;likes&quot; array, we write:</p>

<pre>    $users-&gt;update_one({&quot;_id&quot; =&gt; $id}, {'$push' =&gt; {'likes' =&gt; 'reading'}});
</pre>
<p>To add a new field or change the type or value of an existing field, we use $set. For example, to change the &quot;name&quot; field to a username, we would say:</p>

<pre>    $users-&gt;update_one({&quot;_id&quot; =&gt; $id}, {'$set' =&gt; {'name' =&gt; 'joe_schmoe'}});
</pre>
<p><i>Options</i></p>
<p>&quot;update_one&quot; and &quot;update_many&quot; do nothing if no document matches the query.</p>
<p>Sometimes we may want update to create an element if it does not already exist. This is called an 'upsert' (a combination of an update and an insert). For example, the same code could be used for creating and updating a log document:</p>

<pre>    $pageviews-&gt;update_one(
        {&quot;url&quot; =&gt; &quot;www.example.com&quot;},
        {'$inc' =&gt; {&quot;views&quot; =&gt; 1}},
        {'upsert' =&gt; 1}
    );
</pre>
<p>If the pageview counter for www.example.com did not exist yet, it would be created and the &quot;views&quot; field would be set to 1. If it did exist, the &quot;views&quot; field would be incremented.</p> <h3>Deleting Documents</h3>
<p>To delete documents, we use the delete_one or delete_many methods. They take the same type of hash queries do:</p>

<pre>    $users-&gt;delete_many({&quot;name&quot; =&gt; &quot;Joe&quot;});
</pre>
<p>It does not delete the collection, though (in that it will still appear if the user lists collections in the database and the indexes will still exist). To remove a collection entirely, call &quot;drop&quot;:</p>

<pre>    $users-&gt;drop;
</pre>
<p>&quot;drop&quot; can also be used for whole databases:</p>

<pre>    $db-&gt;drop;
</pre> <h2>MONGODB BASICS</h2> <h3>Database Commands</h3>
<p>There is a large number of useful database commands that can be called directly on $db with the run_command method.</p>
<p>For example, you can use a database command to create a capped collection like so:</p>

<pre>    use boolean; # imports 'true' and 'false'
    my $cmd = [
        create =&gt; &quot;posts&quot;,
        capped =&gt; true,
        size   =&gt; 10240,
        max    =&gt; 100
    ];
    $db-&gt;run_command($cmd);
</pre>
<p>This will create a capped collection called &quot;posts&quot; in the current database. It has a maximum size of 10240 bytes and can contain up to 100 documents. The boolean module must be used whenever the database expects an actual boolean argument (i.e. not &quot;1&quot; or &quot;0&quot;).</p>
<p>MongoDB expects commands to have key/value pairs in a certain order, so you must give arguments in an array reference (or Tie::IxHash object).</p> <h2>NEXT STEPS</h2>
<p>Now that you know the basic syntax used by the Perl driver, you should be able to translate the JavaScript examples in the main MongoDB documentation (&lt;http://www.mongodb.org&gt;) into Perl.</p>
<p>Check out MongoDB::Examples for more examples.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
