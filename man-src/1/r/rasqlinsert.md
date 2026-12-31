---

title: "rasqlinsert(1)"
name: "rasqlinsert"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rasqlinsert/"
description: "rasqlinsert – write argus(8) data into mysql database tables."
---

<p><b>rasqlinsert</b> - write <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data into mysql database tables.</p> <h2>SYNOPSIS</h2>
<pre><code>rasqlinsert [raoptions] [-- filter-expression]</code></pre><h2>DESCRIPTION</h2>
<p><b>Rasqlinsert</b> writes <b>argus</b> data into a mysql database.</p>
<p>The principal function of <b>rasqlinsert</b> is to insert and update flow data attributes, into a MySQL database table. Using the same syntax and strategies for all other ra* programs, <b>rasqlinsert</b> creates databases and database tables, based on the print specification on the either the command-line or the .rarc file.</p>
<p>The concept is that where a ra* program would print fields to standard out in ascii, <b>rasqlinsert</b> will insert those fields into the database as attributes. The flow key, as defined by the &quot;-m fields&quot; option, provides the definition of any keys that would be used in the schema. A &quot;-m none&quot; option, will remove the use of any DBMS keys for inserted data, and is the method to use when inserting streaming, unprocessed, primitive argus data into a database table.</p>
<p>The schema is important for database utility and performance. You can use MySQL querys against the attributes that you insert into the tables, such searching and sorting on IP addresses, time, packet counts, etc.... While <b>rasqlinsert</b> does not limit you to the number of attributes (columns) per record you provide, the RDBMS performance will quide you as to how many fields are useful.</p>
<p><b>Rasqlinsert</b> by default, includes the actual binary argus 'record' in the schema, and inserts and updates the binary record when needed. This enables a large number of fucnctions that extend beyond simple RDBMS schema's that are useful. Adding the 'record' is expensive, and some will elect to not use this feature. This can be controlled using the option '-s -record' as a print field option in the standard <b>ra.1</b> command line. When the 'record' attribute is present, <b>rasql.1</b> can read the records directly from the database, to provide additional processing on the database table contents.</p>
<p>When keys are used, the database will enforce that any insertions meet the relaitional requirements, i.e. that the keys be unique. This requirement demands a sense of caching and key tracking, which <b>rasqlinsert</b> is specifically designed to provide.</p>
<p><b>Rasqlinsert</b> by default, will append data to existing tables, without checking the schema for consistency. If your schema has keys, and you attempt to append new records to an existing table, there is a high likelyhood for error, as <b>rasqlinsert</b> will attempt to insert a record that collides with an existing flow key. Use the &quot;-M cache&quot; option to cause <b>rasqlinsert</b> to reference the table contents prior to aggregation and insertion.</p>
<p>The binary data that <b>rasqlinsert</b> inserts by default is retrieved with <b><a href="/docs/linux/man/1-rasql/">rasql</a>(1)</b>.</p>
 <h2>RASQLINSERT SPECIFIC OPTIONS</h2>
<p><b>Rasqlinsert</b>, like all ra based clients, supports a number of <b>ra options</b> including filtering of input argus records through a terminating filter expression. <b><a href="/docs/linux/man/1-rasqlinsert/">Rasqlinsert</a>(1)</b> specific options are:</p>
<dl> 
<dt><b>-M cache</b></dt> 
<dd>This causes <b>rasqlinsert</b> to use the database table as its persistent cache store. This mechanism is used to control memory use when dealing with large amounts of data and flow keys.</dd> 
<dt><b>-M drop</b></dt> 
<dd>This causes <b>rasqlinsert</b> to drop any pre-existing database table that has the same name as the target table name, on startup.</dd> 
<dt><b>-M rewrite</b></dt> 
<dd>Update SQL tables with a freshly processed record field. This allows existing tables to be modified in place and is provided as a way to reduce the stored flow data. For example, when combined with the &quot;-M dsrs=&quot; mode it can be used to remove certain DSRs from the in-table flow record. <p>Some commandline parameters are ignored in rewrite mode and some others conflict. The cache and drop modes cannot be used with rewrite. No input files (-r) may be specified since the source of data is always the table to be rewritten. Lastly, the field specifier (-s) and flow model (-m) options will be ignored since these parameters are derived from the table being rewritten.</p> <p>See the INVOCATION section below for an example of the rewrite mode.</p>  </dd>
</dl> <h2>INVOCATION</h2>
<p>This invocation writes aggregated <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data from the <i>file</i> into a database table. The standard 5-tuple fields, 'saddr daddr proto sport dport' are used as keys for each entry. <b>rasqlinsert</b> will aggregate all the data prior to inserting the data into the database:</p>
<pre> 
   <b>rasqlinsert</b> -r file -w mysql://user@localhost/db/table
</pre>
<p>Because aggregation can require a lot of memory, <b>rasqlinsert</b> provides an option '-M cache' to have <b>rasqlinsert</b> use the database table as the persistent cache store for the aggregation. With this example, the standard 5-tuple fields, 'saddr daddr proto sport dport' are still used as keys for each entry, but <b>rasqlinsert</b> will aggregate data over short spans of time as it reads the data from the file, and then commit the data to the database. If additional data arrives that matches that unique flow, <b>rasqlinsert</b> will fetch the entry from the database, aggregate, and then update the data entry in the database.</p>
<pre>   <b>rasqlinsert</b> -M cache -r file -w mysql://user@localhost/db/table 
 </pre>
<p><b>rasqlinsert</b> can provide the same function for streaming data read directly from an argus data source. This allows <b>rasqlinsert</b> to reassemble all status records for an individual flow, such that the resulting table has only a single entry for each communciation relationship seen.</p>
<pre>  
   <b>rasqlinsert</b> -M cache -S argus -w mysql://user@localhost/db/table
  </pre>
<p>This invocation writes <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data from the <i>file</i> into a database table, without aggregation, by specifying no relational key in the data.</p>
<pre>  
   <b>rasqlinsert</b> -m none -r file -w mysql://user@localhost/db/table
  </pre>
<p>This invocation writes <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data from the <i>stream</i> into a database table, without modification.</p>
<pre> 
   <b>rasqlinsert</b> -m none -S argus -w mysql://user@localhost/db/table
</pre>
<p>This invocation writes <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data from the <i>stream</i> into a daily database table, without modification. <b>rasqlinsert</b> will generate table names based on time and insert its data relative to the timestamps found in the flow records it processes. In this specific example, &quot;-M time 1d&quot; specifies daily tables.</p>
<pre>   <b>rasqlinsert</b> -m none -S argus -w mysql://user@localhost/db/table_%Y_%m_%d -M time 1d</pre>
<p>Update tables by removing the source and destination user buffer DSRs from the binary flow record column for the month of February, 2018.</p>

<pre>   <b>rasqlinsert</b> -M rewrite time 1d dsrs=-suser,-duser \
               -t 2018/02 \
               -w mysql://user@localhost/db/table_%Y_%m_%d</pre>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2024 QoSient. All rights reserved.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rasql/">rasql</a>(1),</b> <b><a href="/docs/linux/man/1-ra/">ra</a>(1),</b> <b><a href="/docs/linux/man/5-rarc/">rarc</a>(5),</b> <b><a href="/docs/linux/man/8-argus/">argus</a>(8),</b></p>
 <h2>AUTHORS</h2>
<pre>Carter Bullard (carter@qosient.com).</pre>
