---
title: "stag-ir(1)"
name: "stag-ir"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stag-ir/"
description: "stag-ir.pl – information retrieval using a simple relational index"
---

<p>stag-ir.pl – information retrieval using a simple relational index</p> <h2>SYNOPSIS</h2>
<pre><code>  stag-ir.pl -r person -k social_security_no -d Pg:mydb myrecords.xml
  stag-ir.pl -d Pg:mydb -q 999-9999-9999 -q 888-8888-8888</code></pre><h2>DESCRIPTION</h2>
<p>Indexes stag nodes (XML Elements) in a simple relational db structure - keyed by ID with an XML Blob as a value</p>
<p>Imagine you have a very large file of data, in a stag compatible format such as XML. You want to index all the elements of type <b>person</b>; each person can be uniquely identified by <b>social_security_no</b>, which is a direct subnode of <b>person</b></p>
<p>The first thing to do is to build the index file, which will be stored in the database mydb</p>

<pre>  stag-ir.pl -r person -k social_security_no -d Pg:mydb myrecords.xml
</pre>
<p>You can then use the index &quot;person-idx&quot; to retrieve <b>person</b> nodes by their social security number</p>

<pre>  stag-ir.pl -d Pg:mydb -q 999-9999-9999 &gt; some-person.xml
</pre>
<p>You can export using different stag formats</p>

<pre>  stag-ir.pl -d Pg:mydb -q 999-9999-9999 -w sxpr &gt; some-person.xml
</pre>
<p>You can retrieve multiple nodes (although these need to be rooted to make a valid file)</p>

<pre>  stag-ir.pl -d Pg:mydb -q 999-9999-9999 -q 888-8888-8888 -top personset
</pre>
<p>Or you can use a list of IDs from a file (newline delimited)</p>

<pre>  stag-ir.pl -d Pg:mydb -qf my_ss_nmbrs.txt -top personset
</pre> <h3>ARGUMENTS</h3>
<p><i>-d DB_NAME</i></p>
<p>This database will be used for storing the stag nodes</p>
<p>The name can be a logical name or DBI locator or DBStag shorthand - see DBIx::DBStag</p>
<p>The database must already exist</p>
<p><i>-clear</i></p>
<p>Deletes all data from the relation type (specified with <b>-r</b>) before loading</p>
<p><i>-insertonly</i></p>
<p>Does not check if the ID in the file exists in the db - will always attempt an INSERT (and will fail if ID already exists)</p>
<p>This is the fastest way to load data (only one SQL operation per node rather than two) but is only safe if there is no existing data</p>
<p>(Default is clobber mode - existing data with same ID will be replaced)</p>
<p><i>-newonly</i></p>
<p>If there is already data in the specified relation in the db, and the XML being loaded specifies an ID that is already in the db, then this node will be ignored</p>
<p>(Default is clobber mode - existing data with same ID will be replaced)</p>
<p><i>-transaction_size</i></p>
<p>A commit will be performed every n UPDATEs/COMMITs (and at the end)</p>
<p>Default is autocommit</p>
<p>note that if you are using -insertonly, and you are using transactions, and the input file contains an ID already in the database, then the transaction will fail because this script will try and insert a duplicate ID</p>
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
<p><i>-create</i></p>
<p>If specified, this will create a table for the relation name specified below; you should use this the first time you index a relation</p>
<p><i>-idtype TYPE</i></p>
<p>(optional)</p>
<p>This is the SQL datatype for the unique key; it defaults to VARCHAR(255)</p>
<p>If you know that your id is an integer, you can specify INTEGER here</p>
<p>If your id is always a 8-character field you can do this</p>

<pre>  -idtype 'CHAR(8)'
</pre>
<p>This option only makes sense when combined with the <b>-c</b> option</p>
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
<p>This will write a list of all primary keys in the index</p> <h2>SEE ALSO</h2>
<p>Data::Stag</p>
<p>For more complex stag to database mapping, see DBIx::DBStag and the scripts</p>
<p>stag-db.pl use file DBM indexes</p>
<p>stag-storenode.pl is for storing fully normalised stag trees</p>
<p>selectall_xml</p>
