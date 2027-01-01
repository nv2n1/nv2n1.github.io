---
title: "Catmandu::Fix::lookup_in_store(3)"
name: "catmandu-fix-lookup_in_store"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-lookup_in_store/"
description: "Catmandu::Fix::lookup_in_store – change the value of a HASH key or ARRAY index by looking up its value in a store"
---

<p>Catmandu::Fix::lookup_in_store – change the value of a HASH key or ARRAY index by looking up its value in a store</p> <h2>SYNOPSIS</h2>
<pre><code>   # Lookup in an SQLLite database
   lookup_in_store(foo.bar, DBI, data_source: "dbi:SQLite:path/data.sqlite")
   # Lookup in a MongoDB database
   lookup_in_store(foo.bar, MongoDB, database_name: lookups, bag: mydata)
   # Lookup in a MongoDB database, using the default bag and a default value when nothing found
   lookup_in_store(foo.bar, MongoDB, database_name: lookups, default: 'default value')
   # Lookup in a MongoDB database, using the default bag and delete the foo.bar field when nothing found
   lookup_in_store(foo.bar, MongoDB, database_name: lookups, delete: 1)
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
   #      database_name: lookups
   lookup_in_store(foo.bar, mydbi)
   lookup_in_store(foo.bar, mymongo, bag: mydata)
   lookup_in_store(foo.bar, mymongo, default: 'default value')
   lookup_in_store(foo.bar, mymongo, delete: 1)</code></pre><h2>DESCRIPTION</h2> <h3>lookup_in_store(PATH,STORE[,store_param: store_val, ...][,bag: bag_name][,delete:1][,default:value])</h3>
<p>Use the lookup_in_store fix to match a field in a record to the &quot;_id&quot; field in a Catmandu::Store of choice. For instance, if a Catmandu::Store contains these records:</p>

<pre>    ---
    _id: water
    fr: l'eau
    de: wasser
    en: water
    nl: water
    ---
    _id: tree
    fr: arbre
    de: baum
    en: tree
    nl: boom
</pre>
<p>And you data contains these fields:</p>

<pre>    ---
    _id: 001
    tag: tree
    ---
    _id: 002
    tag: water
</pre>
<p>Then, the fix below will lookup a tag in the Catmandu::Store and replace it with the database value:</p>

<pre>    lookup_in_store(tag, DBI, data_source: &quot;dbi:SQLite:path/data.sqlite&quot;)
</pre>
<p>The resulting data will contain:</p>

<pre>    ---
    _id: 001
    tag:
      _id: tree
      fr: arbre
      de: baum
      en: tree
      nl: boom
    ---
    _id: 002
    tag:
      _id: water
      fr: l'eau
      de: wasser
      en: water
      nl: water
</pre> <h2>DATABASE CONNECTIONS</h2>
<p>For every call to a &quot;lookup_in_store&quot; a new database connection is created. It is much more effient to used named stores in a &quot;catmandu.yml&quot; file. This file needs to contain all the connection parameters to the database. E.g.</p>

<pre>    store:
       mystore:
         package: MongoDB
         options:
            database_name: mydata
</pre>
<p>The &quot;catmandu.yml&quot; file should be available in the same directory as where the &quot;catmandu&quot; command is executed. Or, this directory can be set with the &quot;-L&quot; option:</p>

<pre>    $ catmandu -L /tmp/path convert ...
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Fix, Catmandu::Store , Catmandu::Fix::add_to_store</p>
