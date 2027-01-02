---
title: "MongoDB::Examples(3)"
name: "mongodb-examples"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-examples/"
description: "MongoDB::Examples – Some examples of MongoDB syntax"
---

<p>MongoDB::Examples – Some examples of MongoDB syntax</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>MAPPING SQL TO MONGODB</h2>
<p>For developers familiar with SQL, the following chart should help you see how many common SQL queries could be expressed in MongoDB.</p>
<p>These are Perl-specific examples of translating SQL queries to MongoDB's query language. To see the mappings for JavaScript (or another language), see &lt;http://docs.mongodb.org/manual/reference/sql-comparison/&gt;.</p>
<p>In the following examples, $db is a MongoDB::Database object which was retrieved by using &quot;get_database&quot;. See MongoDB::MongoClient, MongoDB::Database and MongoDB::Collection for more on the methods you see below.</p>
<dl> 
<dt>&quot;CREATE TABLE USERS (a Number, b Number)&quot;</dt> 
<dd> <pre>    Implicit, can be done explicitly.
    </pre> </dd> 
<dt>&quot;INSERT INTO USERS VALUES(1,1)&quot;</dt> 
<dd> <pre>    $db-&gt;get_collection( 'users' )-&gt;insert_one( { a =&gt; 1, b =&gt; 1 } );
    </pre> </dd> 
<dt>&quot;SELECT a,b FROM users&quot;</dt> 
<dd> <pre>    $db-&gt;get_collection( 'users')-&gt;find( { } )-&gt;fields( { a =&gt; 1, b =&gt; 1 });
    </pre> </dd> 
<dt>&quot;SELECT * FROM users&quot;</dt> 
<dd> <pre>    $db-&gt;get_collection( 'users' )-&gt;find;
    </pre> </dd> 
<dt>&quot;SELECT * FROM users WHERE age=33&quot;</dt> 
<dd> <pre>    $db-&gt;get_collection( 'users' )-&gt;find( { age =&gt; 33 } )
    </pre> </dd> 
<dt>&quot;SELECT a,b FROM users WHERE age=33&quot;</dt> 
<dd> <pre>    $db-&gt;get_collection( 'users' )-&gt;find( { age =&gt; 33 } )-&gt;fields( { a =&gt; 1, b =&gt; 1 });
    </pre> </dd> 
<dt>&quot;SELECT * FROM users WHERE age=33 ORDER BY name&quot;</dt> 
<dd> <pre>    $db-&gt;get_collection( 'users' )-&gt;find( { age =&gt; 33 } )-&gt;sort( { name =&gt; 1 } );
    </pre> </dd> 
<dt>&quot;SELECT * FROM users WHERE age&gt;33&quot;</dt> 
<dd> <pre>    $db-&gt;get_collection( 'users' )-&gt;find( { age =&gt; { '$gt' =&gt; 33 } } );
    </pre> </dd> 
<dt>&quot;SELECT * FROM users WHERE age&lt;33&quot;</dt> 
<dd> <pre>    $db-&gt;get_collection( 'users' )-&gt;find( { age =&gt; { '$lt' =&gt; 33 } } );
    </pre> </dd> 
<dt>&quot;SELECT * FROM users WHERE name LIKE &quot;%Joe%&quot;&quot;</dt> 
<dd> <pre>    $db-&gt;get_collection( 'users' )-&gt;find( { name =&gt; qr/Joe/ } );
    </pre> </dd> 
<dt>&quot;SELECT * FROM users WHERE name LIKE &quot;Joe%&quot;&quot;</dt> 
<dd> <pre>    $db-&gt;get_collection( 'users' )-&gt;find( {name =&gt; qr/^Joe/ } );
    </pre> </dd> 
<dt>&quot;SELECT * FROM users WHERE age&gt;33 AND age&lt;=40&quot;</dt> 
<dd> <pre>    $db-&gt;get_collection( 'users' )-&gt;find( { age =&gt; { '$gt' =&gt; 33, '$lte' =&gt; 40 } } );
    </pre> </dd> 
<dt>&quot;SELECT * FROM users ORDER BY name DESC&quot;</dt> 
<dd> <pre>    $db-&gt;get_collection( 'users' )-&gt;find-&gt;sort( { name =&gt; -1 } );
    </pre> </dd> 
<dt>&quot;CREATE INDEX myindexname ON users(name)&quot;</dt> 
<dd> <pre>    my $indexes = $db-&gt;get_collection( 'users' )-&gt;indexes;
    $indexes-&gt;create_one( [ name =&gt; 1 ] );
    </pre> </dd> 
<dt>&quot;CREATE INDEX myindexname ON users(name,ts DESC)&quot;</dt> 
<dd> <pre>    my $indexes = $db-&gt;get_collection( 'users' )-&gt;indexes;
    $indexes-&gt;create_one( [ name =&gt; 1, ts =&gt; -1 ] );
    </pre> </dd> 
<dt>&quot;SELECT * FROM users WHERE a=1 and b='q'&quot;</dt> 
<dd> <pre>    $db-&gt;get_collection( 'users' )-&gt;find( {a =&gt; 1, b =&gt; &quot;q&quot; } );
    </pre> </dd> 
<dt>&quot;SELECT * FROM users LIMIT 10 SKIP 20&quot;</dt> 
<dd> <pre>    $db-&gt;get_collection( 'users' )-&gt;find-&gt;limit(10)-&gt;skip(20);
    </pre> </dd> 
<dt>&quot;SELECT * FROM users WHERE a=1 or b=2&quot;</dt> 
<dd> <pre>    $db-&gt;get_collection( 'users' )-&gt;find( { '$or' =&gt; [ {a =&gt; 1 }, { b =&gt; 2 } ] } );
    </pre> </dd> 
<dt>&quot;SELECT * FROM users LIMIT 1&quot;</dt> 
<dd> <pre>    $db-&gt;get_collection( 'users' )-&gt;find-&gt;limit(1);
    </pre> </dd> 
<dt>&quot;EXPLAIN SELECT * FROM users WHERE z=3&quot;</dt> 
<dd> <pre>    $db-&gt;get_collection( 'users' )-&gt;find( { z =&gt; 3 } )-&gt;explain;
    </pre> </dd> 
<dt>&quot;SELECT DISTINCT last_name FROM users&quot;</dt> 
<dd> <pre>    $db-&gt;get_collection( 'users' )-&gt;distinct( 'last_name' );
    </pre> </dd> 
<dt>&quot;SELECT COUNT(*y) FROM users&quot;</dt> 
<dd> <pre>    $db-&gt;get_collection( 'users' )-&gt;count_documents;
    </pre> </dd> 
<dt>&quot;SELECT COUNT(*y) FROM users where age &gt; 30&quot;</dt> 
<dd> <pre>    $db-&gt;get_collection( 'users' )-&gt;count_documents( { &quot;age&quot; =&gt; { '$gt' =&gt; 30 } } );
    </pre> </dd> 
<dt>&quot;SELECT COUNT(age) from users&quot;</dt> 
<dd> <pre>    $db-&gt;get_collection( 'users' )-&gt;count_documents( { age =&gt; { '$exists' =&gt; 1 } } );
    </pre> </dd> 
<dt>&quot;UPDATE users SET a=1 WHERE b='q'&quot;</dt> 
<dd> <pre>    $db-&gt;get_collection( 'users' )-&gt;update_many( { b =&gt; &quot;q&quot; }, { '$set' =&gt; { a =&gt; 1 } } );
    </pre> </dd> 
<dt>&quot;UPDATE users SET a=a+2 WHERE b='q'&quot;</dt> 
<dd> <pre>    $db-&gt;get_collection( 'users' )-&gt;update_many( { b =&gt; &quot;q&quot; }, { '$inc' =&gt; { a =&gt; 2 } } );
    </pre> </dd> 
<dt>&quot;DELETE FROM users WHERE z=&quot;abc&quot;&quot;</dt> 
<dd> <pre>    $db-&gt;get_database( 'users' )-&gt;delete_many( { z =&gt; &quot;abc&quot; } );
    </pre> </dd>
</dl> <h2>DATABASE COMMANDS</h2>
<p>If you do something in the MongoDB shell and you would like to translate it to Perl, the best way is to run the function in the shell without parentheses, which will print the source. You can then generally translate the source into Perl fairly easily.</p>
<p>For example, suppose we want to use &quot;db.foo.validate&quot; in Perl. We could run:</p>

<pre>    &gt; db.foo.validate
    function (full) {
        var cmd = {validate:this.getName()};
        if (typeof full == &quot;object&quot;) {
            Object.extend(cmd, full);
        } else {
            cmd.full = full;
        }
        var res = this._db.runCommand(cmd);
        if (typeof res.valid == &quot;undefined&quot;) {
            res.valid = false;
            var raw = res.result || res.raw;
            if (raw) {
                var str = &quot;-&quot; + tojson(raw);
                res.valid = !(str.match(/exception/) || str.match(/corrupt/));
                var p = /lastExtentSize:(\d+)/;
                var r = p.exec(str);
                if (r) {
                    res.lastExtentSize = Number(r[1]);
                }
            }
        }
        return res;
    }
</pre>
<p>Next, we can translate the important parts into Perl:</p>

<pre>    $db-&gt;run_command( [ validate =&gt; &quot;foo&quot; ] );
</pre> <h3>Find-one-and-modify</h3>
<p>The find-one-and-modify commands in MongoDB::Collection are similar to update (or remove), but will return the modified document. They can be useful for implementing queues or locks.</p>
<p>For example, suppose we had a list of things to do, and we wanted to remove the highest-priority item for processing. We could do a find and then a delete_one, but that wouldn't be atomic (a write could occur between the query and the remove). Instead, we could use find_one_and_delete:</p>

<pre>    my $coll = $db-&gt;get_collection('todo');
    my $next_task = $todo-&gt;find_one_and_delete(
        {}, # empty filter means any document
        { sort =&gt; {priority =&gt; -1} },
    );
</pre>
<p>This will atomically find and pop the next-highest-priority task.</p>
<p>See &lt;http://www.mongodb.org/display/DOCS/findAndModify+Command&gt; for more details on find-and-modify.</p> <h2>AGGREGATION</h2>
<p>The aggregation framework is MongoDB's analogy for SQL GROUP BY queries, but more generic and more powerful. An invocation of the aggregation framework specifies a series of stages in a pipeline to be executed in order by the server. Each stage of the pipeline is drawn from one of the following so-called &quot;pipeline operators&quot;: $project, $match, $limit, $skip, $unwind, $group, $sort, and $geoNear.</p>
<p>The aggregation framework is the preferred way of performing most aggregation tasks. New in version 2.2, it has largely obviated mapReduce &lt;http://docs.mongodb.org/manual/reference/command/mapReduce/#dbcmd.mapReduce&gt;, and group &lt;http://docs.mongodb.org/manual/reference/command/group/#dbcmd.group&gt;.</p>
<p>See the MongoDB aggregation framework documentation for more information (&lt;http://docs.mongodb.org/manual/aggregation/&gt;).</p> <h3>$match and $group</h3>
<p>The $group pipeline operator is used like GROUP BY in SQL. For example, suppose we have a number of local businesses stored in a &quot;business&quot; collection. If we wanted to find the number of coffeeshops in each neighborhood, we could do:</p>

<pre>    my $out = $db-&gt;get_collection('business')-&gt;aggregate(
        [
            {'$match' =&gt; {'type' =&gt; 'coffeeshop'}},
            {'$group' =&gt; {'_id' =&gt; '$neighborhood', 'num_coffeshops' =&gt; {'$sum' =&gt; 1}}}
        ]
    );
</pre>
<p>The SQL equivalent is &quot;SELECT neighborhood, COUNT(*) FROM business GROUP BY neighborhood WHERE type = 'coffeeshop'&quot;. After executing the above aggregation query, $out will contain a MongoDB::QueryResult, allowing us to iterate through result documents such as the following:</p>

<pre>    (
         {
             '_id' =&gt; 'Soho',
             'num_coffeshops' =&gt; 23
         },
         {
             '_id' =&gt; 'Chinatown',
             'num_coffeshops' =&gt; 14 
         },
         {
             '_id' =&gt; 'Upper East Side',
             'num_coffeshops' =&gt; 10
         },
         {
             '_id' =&gt; 'East Village',
             'num_coffeshops' =&gt; 87
         }
    )
</pre>
<p>Note that aggregate takes an array reference as an argument. Each element of the array is document which specifies a stage in the aggregation pipeline. Here our aggregation query consists of a $match phase followed by a $group phase. Use $match to filter the documents in the collection prior to aggregation. The &quot;_id&quot; field in the $group stage specifies the key to group by; the &quot;$&quot; in '$neighborhood' indicates that we are referencing the name of a key. Finally, we use the $sum operator to add one for every document in a particular neighborhood. There are other operators, such as $avg, $max, $min, $push, and $addToSet, which can be used in the $group phase and work much like $sum.</p> <h3>$project and $unwind</h3>
<p>Now let's look at a more complex example of the aggregation framework that makes use of the $project and $unwind pipeline operators. Suppose we have a collection called 'courses' which contains information on college courses. An example document in the collection looks like this:</p>

<pre>    {
        '_id' =&gt; 'CSCI0170',
        'name' =&gt; 'Computer Science 17',
        'description' =&gt; 'An Integrated Introduction to Computer Science',
        'instructor_id' =&gt; 29823498,
        'instructor_name' =&gt; 'A. Greenwald',
        'students' =&gt; [
            { 'student_id' =&gt; 91736114, 'student_name' =&gt; 'D. Storch' },
            { 'student_id' =&gt; 89100891, 'student_name' =&gt; 'J. Rassi' }
        ]
    }
</pre>
<p>We wish to generate a report containing one document per student that indicates the courses in which each student is enrolled. The following call to &quot;aggregate&quot; will do the trick:</p>

<pre>    my $out = $db-&gt;get_collection('courses')-&gt;aggregate([
        {'$unwind' =&gt; '$students'},
        {'$project' =&gt; {
                '_id' =&gt; 0,
                'course' =&gt; '$_id',
                'student_id' =&gt; '$students.student_id',
            }
        },
        {'$group' =&gt; {
                '_id' =&gt; '$student_id',
                'courses' =&gt; {'$addToSet' =&gt; '$course'}
            }
        }
    ]);
</pre>
<p>The output documents will each have a student ID number and an array of the courses in which that student is enrolled:</p>

<pre>    (
        {
            '_id' =&gt; 91736114,
            'courses' =&gt; ['CSCI0170', 'CSCI0220', 'APMA1650', 'HIST1230']
        },
        {
            '_id' =&gt; 89100891,
            'courses' =&gt; ['CSCI0170', 'CSCI1670', 'CSCI1690']
        }
    )
</pre>
<p>The $unwind stage of the aggregation query &quot;peels off&quot; elements of the courses array one-by-one and places them in their own documents. After this phase completes, there is a separate document for each (course, student) pair. The $project stage then throws out unnecessary fields and keeps the ones we are interested in. It also pulls the student ID field out of its subdocument and creates a top-level field with the key &quot;student_id&quot;. Last, we group by student ID, using $addToSet in order to add the unique courses for each student to the &quot;courses&quot; array.</p> <h3>$sort, $skip, and $limit</h3>
<p>The $sort, $skip, and $limit pipeline operators work much like their companion methods in MongoDB::Cursor. Returning to the previous students and courses example, suppose that we were particularly interested in the student with the ID that is numerically third-to-highest. We could retrieve the course list for that student by adding $sort, $skip, and $limit phases to the pipeline:</p>

<pre>    my $out = $db-&gt;get_collection('courses')-&gt;aggregate([
        {'$unwind' =&gt; '$students'},
        {'$project' =&gt; {
                '_id' =&gt; 0,
                'course' =&gt; '$_id',
                'student_id' =&gt; '$students.student_id',
            }
        },
        {'$group' =&gt; {
                '_id' =&gt; '$student_id',
                'courses' =&gt; {'$addToSet' =&gt; '$course'}
            }
        },
        {'$sort' =&gt; {'_id' =&gt; -1}},
        {'$skip' =&gt; 2},
        {'$limit' =&gt; 1}
    ]);
</pre> <h2>QUERYING</h2> <h3>Nested Fields</h3>
<p>MongoDB allows you to store deeply nested structures and then query for fields within them using <i>dot-notation</i>. For example, suppose we have a users collection with documents that look like:</p>

<pre>    {
        &quot;userId&quot; =&gt; 12345,
        &quot;address&quot; =&gt; {
            &quot;street&quot; =&gt; &quot;123 Main St&quot;,
            &quot;city&quot; =&gt; &quot;Springfield&quot;,
            &quot;state&quot; =&gt; &quot;MN&quot;,
            &quot;zip&quot; =&gt; &quot;43213&quot;
        }
    }
</pre>
<p>If we want to query for all users from Springfield, we can do:</p>

<pre>    my $cursor = $users-&gt;find({&quot;address.city&quot; =&gt; &quot;Springfield&quot;});
</pre>
<p>This will search documents for an &quot;address&quot; field that is a subdocument and a &quot;city&quot; field within the subdocument.</p> <h2>UPDATING</h2> <h3>Positional Operator</h3>
<p>In MongoDB 1.3.4 and later, you can use positional operator, &quot;$&quot;, to update elements of an array. For instance, suppose you have an array of user information and you want to update a user's name.</p>
<p>A sample document in JavaScript:</p>

<pre>    {
        &quot;users&quot; : [
            {
                &quot;name&quot; : &quot;bill&quot;,
                &quot;age&quot; : 60
            },
            {
                &quot;name&quot; : &quot;fred&quot;,
                &quot;age&quot; : 29
            },
        ]
    }
</pre>
<p>The update:</p>

<pre>    $coll-&gt;update_one({&quot;users.name&quot; =&gt; &quot;fred&quot;}, {'users.$.name' =&gt; &quot;george&quot;});
</pre>
<p>This will update the array so that the element containing &quot;name&quot; =&gt; &quot;fred&quot; now has &quot;name&quot; =&gt; &quot;george&quot;.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
