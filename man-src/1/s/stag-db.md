---
title: "stag-db(1)"
name: "stag-db"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stag-db/"
description: "stag-db – persistent storage and retrieval for stag data (xml, sxpr, itext)"
---

<p>stag-db – persistent storage and retrieval for stag data (xml, sxpr, itext)</p> <h2>SYNOPSIS</h2>
<pre><code>  stag-db -r person -k social_security_no -i ./person-idx myrecords.xml
  stag-db -i ./person-idx -q 999-9999-9999 -q 888-8888-8888</code></pre><h2>DESCRIPTION</h2>
<p>Builds a simple file-based database for persistent storage and retrieval of nodes from a stag compatible document.</p>
<p>Imagine you have a very large file of data, in a stag compatible format such as XML. You want to index all the elements of type <b>person</b>; each person can be uniquely identified by <b>social_security_no</b>, which is a direct subnode of <b>person</b></p>
<p>The first thing to do is to build an index file, which will be stored in your current directory:</p>

<pre>  stag-db -r person -k social_security_no -i ./person-idx myrecords.xml
</pre>
<p>You can then use the index &quot;person-idx&quot; to retrieve <b>person</b> nodes by their social security number</p>

<pre>  stag-db -i ./person-idx -q 999-9999-9999 &gt; some-person.xml
</pre>
<p>You can export using different stag formats</p>

<pre>  stag-db -i ./person-idx -q 999-9999-9999 -w sxpr &gt; some-person.xml
</pre>
<p>You can retrieve multiple nodes (although these need to be rooted to make a valid file)</p>

<pre>  stag-db -i ./person-idx -q 999-9999-9999 -q 888-8888-8888 -top personset
</pre>
<p>Or you can use a list of IDs from a file (newline delimited)</p>

<pre>  stag-db -i ./person-idx -qf my_ss_nmbrs.txt -top personset
</pre> <h3>ARGUMENTS</h3>
<p><i>-i INDEXFILE</i></p>
<p>This file will be used as the persistent index for storage/retrieval</p>
<p><i>-r RELATION-NAME</i></p>
<p>This is the name of the stag node (XML element) that will be stored in the index; for example, with the XML below you may want to use the node name <b>person</b> and the unique key <b>id</b></p>

<pre>  &lt;person_set&gt;
    &lt;person&gt;
      &lt;id&gt;...&lt;/id&gt;
    &lt;/person&gt;
    &lt;person&gt;
      &lt;id&gt;...&lt;/id&gt;
    &lt;/person&gt;
    ...
  &lt;/person_set&gt;
</pre>
<p>This flag should only be used when you want to store data</p>
<p><i>-k UNIQUE-KEY</i></p>
<p>This node will be used as the unique/primary key for the data</p>
<p>This node should be nested directly below the node that is being stored in the index - if it is more that one below, specify a path</p>
<p>This flag should only be used when you want to store data</p>
<p><i>-u UNIQUE-KEY</i></p>
<p>Synonym for <b>-k</b></p>
<p><i>-p PARSER</i></p>
<p>This can be the name of a stag supported format (xml, sxpr, itext) - XML is assumed by default</p>
<p>It can also be a module name - this module is used to parse the input file into a stag stream; see Data::Stag::BaseGenerator for details on writing your own parsers/event generators</p>
<p>This flag should only be used when you want to store data</p>
<p><i>-q QUERY-ID</i></p>
<p>Fetches the relation/node with unique key value equal to query-id</p>
<p>Multiple arguments can be passed by specifying -q multple times</p>
<p>This flag should only be used when you want to query data</p>
<p><i>-top NODE-NAME</i></p>
<p>If this is specified in conjunction with <b>-q</b> or <b>-qf</b> then all the query result nodes will be nested inside a node with this name (ie this provides a root for the resulting document tree)</p>
<p><i>-qf QUERY-FILE</i></p>
<p>This is a file of newline-seperated IDs; this is useful for querying the index in batch</p>
<p><i>-keys</i></p>
<p>This will write a list of all primary keys in the index</p>
<p><i>-w WRITER</i></p>
<p>This format will be used to write the data; can be any stag format (xml, sxpr, itext) - default XML.</p>
<p>Can also be a module that catches the incoming stag event stream and does something with it (for example, this could be a module you write yourself that transforms the stag events into HTML)</p> <h2>SEE ALSO</h2>
<p>Data::Stag</p>
<p>For more complex stag to database mapping, see DBIx::DBStag and the scripts</p>
<p>stag-storenode</p>
<p>selectall_xml</p>
