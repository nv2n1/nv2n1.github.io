---
title: "stag-storenode(1)"
name: "stag-storenode"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stag-storenode/"
description: "stag-storenode.pl – script is for storing data in database"
---

<p>stag-storenode.pl – script is for storing data in database</p> <h2>SYNOPSIS</h2>
<pre><code>  stag-storenode.pl -d "dbi:Pg:dbname=mydb;host=localhost" myfile.xml</code></pre><h2>DESCRIPTION</h2>
<p>This script is for storing data (specified in a nested file format such as XML or S-Expressions) in a database. It assumes a database schema corresponding to the tags in the input data already exists.</p> <h3>ARGUMENTS</h3>
<p><i>-d </i><b><i>DBNAME</i></b><i></i></p>
<p>This is either a DBI locator or the logical name of a database in the DBSTAG_DBIMAP_FILE config file</p>
<p><i>-user </i><b><i>USER</i></b><i></i></p>
<p>db user name</p>
<p><i>-password </i><b><i>PASSWORD</i></b><i></i></p>
<p>db user password</p>
<p><i>-u </i><b><i>UNIT</i></b><i></i></p>
<p>This is the node/element name on which to load; a database loading event will be fired every time one of these elements is parsed; this also constitutes a whole transaction</p>
<p><i>-c </i><b><i>STAGMAPFILE</i></b><i></i></p>
<p>This is a stag mapping file, indicating which elements are aliases</p>
<p><i>-p </i><b><i>PARSER</i></b><i></i></p>
<p>Default is xml; can be any stag compatible parser, OR a perl module which will parse the input file and fire stag events (see Data::Stag::BaseGenerator)</p>
<p><i>-t </i><b><i>TRANSFORMER</i></b><i></i></p>
<p>This is the name of a perl module that will perform a transformation on the stag events/XML. See also stag-handle.pl</p>
<p><i>-noupdate </i><b><i>NODELIST</i></b><i></i></p>
<p>A comma-seperated (no spaces) list of nodes/elements on which no update should be performed if a unique key is found to be present in the DB</p>
<p><i>-trust_ids</i></p>
<p>If this flag is present, the values for primary key values are trusted; otherwise they are assumed to be surrogate internal IDs that should not be used. In this case they will be remapped.</p>
<p><i>-tracenode </i><b><i>TABLE/COLUMN</i></b><i></i></p>
<p>E.g.</p>

<pre>  -tracenode person/name
</pre>
<p>Writes out a line on STDERR for every new person inserted/updated</p>
<p><i>-cache </i><b><i>TABLE</i></b><i>=</i><b><i>MODE</i></b><i></i></p>
<p>Can be specified multiple times</p>
<p>Example:</p>

<pre>  -cache 
                   0: off (default)
                   1: memory-caching ON
                   2: memory-caching OFF, bulkload ON
                   3: memory-caching ON, bulkload ON
</pre>
<p>IN-MEMORY CACHING</p>
<p>By default no in-memory caching is used. If this is set to 1, then an in-memory cache is used for any particular element. No cache management is used, so you should be sure not to cache elements that will cause memory overloads.</p>
<p>Setting this will not affect the final result, it is purely an efficiency measure for use with <b>storenode()</b>.</p>
<p>The cache is indexed by all unique keys for that particular element/table, wherever those unique keys are set</p>
<p>BULKLOAD</p>
<p>If bulkload is used without memory-caching (set to 2), then only INSERTs will be performed for this element. Note that this could potentially cause a unique key violation, if the same element is present twice</p>
<p>If bulkload is used with memory-caching (set to 3) then only INSERTs will be performed; the unique serial/autoincrement identifiers for those inserts will be cached and used. This means you can have the same element twice. However, the load must take place in one session, otherwise the contents of memory will be lost</p> <h2>XML TO DB MAPPING</h2>
<p>See DBIx::DBStag for details of the actual mapping. Two styles of mapping are allowed: stag-dbxml and XORT-style XML. You do not have to specify which, they are sufficiently similar that the loader can accept either.</p> <h2>MAKING DATABASE FROM XML FILES</h2>
<p>It is possible to automatically generate a database schema and populate it directly from XML files (or from Stag objects or other Stag compatible files). Of course, this is no substitute for proper relational design, but often it can be necessary to quickly generate databases from heterogeneous XML data sources, for the purposes of data mining.</p>
<p>There are 3 steps involved:</p>
<p>1. Prepare the input XML (for instance, modifying db reserved words). 2. Autogenerate the CREATE TABLE statements, and make a db from these. 3. Store the XML data in the database.</p> <h3>Step 1: Prepare input file</h3>
<p>You may need to make modifications to your XML before it can be used to make a schema. If your XML elements contain any words that are reserved by your DB you should change these.</p>
<p>Any XML processing tool (eg XSLT) can be used. Alternatively you can use the script 'stag-mogrify'</p>
<p>e.g. to get rid of '-' characters (this is how Stag treates attributes) and to change the element with postgresql reserved word 'date', do this:</p>

<pre>  stag-mogrify.pl -xml -r 's/^date$/moddate/' -r 's/\-//g' data.xml &gt; data.mog.xml
</pre>
<p>You may also need to explicitly make elements where you will need linking tables. For instance, if the relationship between 'movie' and 'star' is many-to-many, and your input data looks like this:</p>

<pre>  (movie
   (name &quot;star wars&quot;)
   (star
    (name &quot;mark hamill&quot;)))
</pre>
<p>You will need to *interpose* an element between these two, like this:</p>

<pre>  (movie
   (name &quot;star wars&quot;)
   (movie2star
    (star
     (name &quot;mark hamill&quot;))))
</pre>
<p>you can do this with the -i switch:</p>

<pre>  stag-mogrify.pl -xml -i movie,star,movie2star data.xml &gt; data.mog.xml
</pre>
<p>or if you simply do:</p>

<pre>  stag-mogrify.pl -xml -i star data.xml &gt; data.mog.xml
</pre>
<p>the mogrifier will simply interpose an element above every time it sees 'star'; the naming rule is to use the two elements with an underscore between (in this case, 'movie_star').</p> <h3>Step 2: Generating CREATE TABLE statements</h3>
<p>Use the stag-autoddl.pl script;</p>

<pre>  stag-autoddl.pl data.mog.xml &gt; table.sql
</pre>
<p>The default rule is to create foreign keys from the nested element to the outer element; you will want linking tables tobe treated differently (a linking table will point to parent and child elements).</p>

<pre>  stag-autoddl.pl -l movie2star -l star2character data.mog.xml &gt; table.sql
</pre>
<p>Once you have done this, load the statements into your db; eg for postgresql (for other databases, use SQL::Translator)</p>

<pre>  psql -a mydb &lt; table.sql
</pre>
<p>If something goes wrong, go back to step 1 and sort it out!</p>
<p>Note that certain rules are followed: ever table generated gets a surrogate primary key of type 'serial'; this is used to generate foreign key relationships. The rule used is primary and foreign key names are the name of the table with the '_id' suffix.</p>
<p>Feel free to modify the autogenerated schema at this stage (eg add uniqueness constraints)</p> <h3>Step 3: Store the data in the db</h3>
<pre>  stag-storenode.pl -u movie -d 'dbi:Pg:mydb' data.mog.xml
</pre>
<p>You generally don't need extra metadata here; everything can be infered by introspecting the database.</p>
<p>The -u|unit switch controls when transactions are committed</p>
<p>You can omit the -u switch, and every node directly under the top node will be stored. This will also be the transaction unit.</p>
<p>If this works, you should now be able to retrieve XML from the database, eg</p>

<pre>  stag-selectall_xml -d 'dbi:Pg:mydb' 'SELECT * FROM x NATURAL JOIN y'
</pre>
