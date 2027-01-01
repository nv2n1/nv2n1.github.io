---
title: "Catmandu::Fix::Bind::hashmap(3)"
name: "catmandu-fix-bind-hashmap"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-bind-hashmap/"
description: "Catmandu::Fix::Bind::hashmap – a binder to add key/value pairs to an internal hashmap"
---

<p>Catmandu::Fix::Bind::hashmap – a binder to add key/value pairs to an internal hashmap</p> <h2>SYNOPSIS</h2>
<pre><code> # Find non unique ISBN numbers in the record stream
 do hashmap(join: ',')
    copy_field(isbn,key)
    copy_field(_id,value)
 end
 # will export to the JSON exporter a hash map containing all isbn occurrences in the stream
 { "_id": "9781565920422" , "value": "rec0001,rec0329,rec1032" }
 { "_id": "9780596004927" , "value": "rec0718" }
 # Ignore the values. Count the number of ISBN occurrences in a stream
 # File: count.fix:
 do hashmap(count: 1)
    copy_field(isbn,key)
 end
 # Use the Null exporter to suppress the normal output
 $ cat /tmp/data.json | catmandu convert JSON --fix count.fix to Null</code></pre><h2>DESCRIPTION</h2>
<p>The hashmap binder will insert all key/value pairs given to a internal hashmap that can be exported using an Catmandu::Exporter.</p>
<p>The 'key' fields in the internal hashmap will be exported as '_id' field.</p>
<p>If the key in the hashmap Bind is an ARRAY, then multiple key/value pairs will be inserted into the hashmap.</p>
<p>By default all the values will be added as an array to the hashmap. Every key will have one or more values. Use the 'join' parameter to create a string out of this array.</p> <h2>CONFIGURATION</h2> <h3>exporter: EXPORTER</h3>
<p>The name of an exporter to send the results to. Default: JSON Extra parameters can be added:</p>

<pre>    do hashmap(exporter: JSON, file:/tmp/data.json, count: 1)
      ...
    end
</pre> <h3>store: STORE</h3>
<p>Send the output to a store instead of an exporter. Extra parameters can be added:</p>

<pre>    do hashmap(store: MongoDB, database_name: test, bag: data, count: 1)
      ...
    end
</pre> <h3>uniq: 0|1</h3>
<p>When set to 1, then all values in the key 'value' will be made unique</p> <h3>join: CHAR</h3>
<p>Join all the values of a key using a delimiter.</p> <h3>count: 0|1</h3>
<p>Don't store the values only count the number of key occurrences.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::Bind</p>
