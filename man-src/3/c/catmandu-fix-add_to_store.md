---
title: "Catmandu::Fix::add_to_store(3)"
name: "catmandu-fix-add_to_store"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-add_to_store/"
description: "Catmandu::Fix::add_to_store – add matching values to a store as a side effect"
---

<p>Catmandu::Fix::add_to_store – add matching values to a store as a side effect</p> <h2>SYNOPSIS</h2>
<pre><code>   # Add the current record to an SQLite database.
   add_to_store(., DBI, data_source: "dbi:SQLite:path/data.sqlite")
   # Add the journal field to a MongoDB database.
   add_to_store(journal, MongoDB, database_name: catalog)
   # Add all author values to a MongoDB database.
   add_to_store(authors.*, MongoDB, database_name: catalog, bag: authors)
   # Or, a much faster option: use a named store in a catmandu.yml file
   #
   # store:
   #  mydbi:
   #    package: DBI
   #    options:
   #      data_source: "dbi:SQLite:path/data.sqlite"
   #  mymongo:
   #    package: MongoDB
   #    options:
   #      database_name: catalog
   add_to_store(., mydbi)
   add_to_store(journal, mymongo)
   add_to_store(authors.*, mymongo, bag: authors)</code></pre><h2>DESCRIPTION</h2> <h3>add_to_store(PATH,STORE[,store_param: store_val, ...][,bag: bag_name])</h3>
<p>Store a record or parts of a record in a Catmandu::Store. The values at the PATH will be stored as-is in the database but should be hashes. If the value contains an '_id' field, then it will used as record identifier in the database. If not, then a new '_id' field will be generated and added to the database and original field (for later reference).</p>
<p>For instance this YAML input:</p>

<pre>    ---
    _id: 001
    title: test
    name: foo
    ---
    _id: 002
    title: test2
    name: bar
</pre>
<p>with the fix:</p>

<pre>    add_to_store(., DBI, data_source: &quot;dbi:SQLite:path/data.sqlite&quot;)
</pre>
<p>will create a path/data.sqlite SQLite database with two records. Each records contains the _id from the input file and all the record fields.</p>
<p>For instance this YAML input:</p>

<pre>    ---
    title: test
    name: foo
    ---
    title: test2
    name: bar
</pre>
<p>with the fix:</p>

<pre>    add_to_store(., DBI, data_source: &quot;dbi:SQLite:path/data.sqlite&quot;)
</pre>
<p>will create a path/data.sqlite SQLite database with two records. Each records contains the a generated _id and all the record fields. The current input stream will be updated to contain the generated _id.</p>
<p>Use Catmandu::Fix::lookup_in_store to lookup records in a Catmandu::Store based on an '_id' key.</p> <h2>DATABASE CONNECTIONS</h2>
<p>For every call to a &quot;add_to_store&quot; a new database connection is created. It is much more effient to used named stores in a &quot;catmandu.yml&quot; file. This file needs to contain all the connection parameters to the database. E.g.</p>

<pre>    store:
       mystore:
         package: MongoDB
         options:
            database_name: mydata
</pre>
<p>The &quot;catmandu.yml&quot; file should be available in the same directory as where the &quot;catmandu&quot; command is executed. Or, this directory can be set with the &quot;-L&quot; option:</p>

<pre>    $ catmandu -L /tmp/path convert ...
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Fix , Catmandu::Fix::lookup_in_store</p>
