---
title: "deltadb_query(1)"
name: "deltadb_query"
section: "1"
letter: "d"
url: "/docs/linux/man/1-deltadb_query/"
description: "deltadb_query – query historical data stored by the catalog server."
---

<p><b>deltadb_query</b> - query historical data stored by the catalog server.</p>
 <h2>SYNOPSIS</h2>
<pre><code>deltadb_query --db [source_directory] --from [starttime] --to [endtime] [--filter [expr]] [--where [expr]] [--output [expr]]</code></pre><h2>DESCRIPTION</h2>
<p><b>deltadb_query</b> is a tool that examines and displays historical data of the catalog server. (If given the -H option, the catalog server will record historical data in a format known as DeltaDB, hence the name of this tool.) The results can be displayed as a stream of time-ordered updates or as summaries of properties across all records over time. This is useful for reporting, for example, the total resources and clients served by a large collection of servers over the course of a year.</p>
<p>A paper entitled DeltaDB describes the operation of the tools in detail (see reference below).</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><b> ----db=<i>&lt;path&gt;</i></b></dt> 
<dd>Query this database directory.</dd> 
<dt><b> ----file=<i>&lt;path&gt;</i></b></dt> 
<dd>Query the data stream in this file.</dd> 
<dt><b> ----from=<i>&lt;time&gt;</i></b></dt> 
<dd>(required) The starting date and time of the query in an absolute time like &quot;YYYY-MM-DD HH:MM:SS&quot; or &quot;YYYY-MM-DD&quot; or a relative time like 5s, 5m, 5h, 5d to indicate five seconds, minutes, hours, or days ago, respectively.</dd> 
<dt><b> ----to=<i>&lt;time&gt;</i></b></dt> 
<dd>The ending time of the query, in the same format as the --from option. If omitted, the current time is assumed.</dd> 
<dt><b> ----every=<i>&lt;interval&gt;</i></b></dt> 
<dd>The intervals at which output should be produced, like 5s, 5m, 5h, 5d to indicate five seconds, minutes, hours, or days ago, respectively.</dd> 
<dt><b> ----epoch</b></dt> 
<dd>, Causes the output to be expressed in integer Unix epoch time, instead of a formatted time.</dd> 
<dt><b> ----filter=<i>&lt;expr&gt;</i></b></dt> 
<dd>(multiple) If given, only records matching this expression will be processed. Use --filter to apply expressions that do not change over time, such as the name or type of a record.</dd> 
<dt><b> ----where=<i>&lt;expr&gt;</i></b></dt> 
<dd>(multiple) If given, only records matching this expression will be displayed. Use --where to apply expressions that may change over time, such as load average or storage space consumed.</dd> 
<dt><b> ----output=<i>&lt;expr&gt;</i></b></dt> 
<dd>(multiple) Display this expression on the output.   </dd>
</dl> <h2>JX EXPRESSION LANGUAGE</h2>
<p>The --filter, --where, and --output options all make use of the JX expression language, which is described here (<b>http://cctools.readthedocs.io/jx</b>).</p>
<p>In addition, the --output clauses may contain one of the following reduction functions:</p>

<ul> <li>COUNT Give the count of items in the set.</li> <li>SUM Give the sum of the values in the set.</li> <li>FIRST Give the first value encountered in the set.</li> <li>LAST Give the last value encountered in the set.</li> <li>MIN Give the minimum value in the set.</li> <li>MAX Give the maximum value in the set.</li> <li>AVERAGE Give the average value of the set.</li> <li>UNIQUE Give a list of unique values in the set.  <p>(The UNIQUE function can be applied to any record type, while the other reduction functions assume numeric values.)</p> <p>By default, reductions are computed spatially. This means the reduction is computed across the set of records available at each periodic time step. For example, MAX(count) gives the (single) maximum value of count seen across all records. A single value MAX(count) will be displayed at each output step.</p> <p>If the prefix TIME_ is added to a reduction, then the reduction is computed over time for each record. For example, TIME_MAX(count) computes the maximum value of count over each time interval, for each record. TIME_MAX(count) will be given for each record at each output step.</p> <p>Finally, if the prefix GLOBAL is added to a reduction, then it will be computed for all records across all time intervals. For example, GLOBAL_MAX(count) will display the maximum value of count seen for any record at any time. A single value GLOBAL_MAX(count) will be display at each output step.</p> <p>For example, this:</p>  </li>
</ul>
<dl> 
 
<dd> <pre>--output 'UNIQUE(name)' --every 7d</pre> </dd>
</dl>
<p>will display all of the names in the database, at seven day intervals. However, it will not display records that are created and deleted between those seven day intervals. In comparison, this:</p>

<dl> 
 
<dd> <pre>--output 'GLOBAL_UNIQUE(name)' --every 7d</pre> </dd>
</dl>
<p>will display all of the names encountered over the last seven days, at seven day intervals.</p>
 <h2>EXAMPLES</h2>
<p>To show 1 week worth of history starting on 15 April 2013:</p>

<dl> 
 
<dd> <pre>% deltadb_query --db /data/catalog.history --from 2013-04-15 --to 2015-04-22</pre> </dd>
</dl>
<p>To show all history after 1 March 2013:</p>

<dl> 
 
<dd> <pre>% deltadb_query --db /data/catalog.history --from 2013-03-01</pre> </dd>
</dl>
<p>To show the names of fred's chirp servers where load5 exceeds 2.0:</p>

<dl> 
 
<dd> <pre>% deltadb_query --db /data/catalog.history --from 2013-03-01 --filter 'owner==&quot;fred&quot; &amp;&amp; type==&quot;chirp&quot;' --where 'load5&gt;2.0' --output name --output load5</pre> </dd>
</dl>
<p>To show the average load of all servers owned by fred at one hour intervals:</p>

<dl> 
 
<dd> <pre>% deltadb_query --db /data/catalog.history --from 2013-03-01 --filter 'owner==&quot;fred&quot; &amp;&amp; type==&quot;chirp&quot;' --output 'AVERAGE(load5)' --every 1h</pre> </dd>
</dl>
<p>To show the project names of all Work Queue applications running at a given time:</p>

<dl> 
 
<dd> <pre>% deltadb_query --db /data/catalog.history --at 2020-12-01 --filter 'type==&quot;wq_master&quot;' --output 'UNIQUE(project)'</pre> </dd>
</dl>
<p>To show the number of managers, tasks, and cores in use for all Work Queue applications:</p>

<dl> 
 
<dd> <pre>% deltadb_query --db /data/catalog.history --from 2020-01-01 --to 2021-01-01 --filter 'type==&quot;wq_master&quot;' --output 'COUNT(name)' --output 'SUM(tasks_running)' -- output 'SUM(cores_inuse)'</pre> </dd>
</dl>
<p>The raw event output of a query can be saved to a file, and then queried using the --file option, which can accelerate operations on reduced data. For example:</p>

<dl> 
 
<dd> <pre>% deltadb_query --db /data/catalog.history --from 2020-01-01 --to 2021-01-01 --filter 'type==&quot;wq_master&quot;' &gt; wq.data
% deltadb_query --file wq.data --output 'COUNT(name)' --output 'SUM(tasks_running)' -- output 'SUM(cores_inuse)'</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>
<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>catalog_server(1)</b> <b>catalog_update(1)</b> <b>catalog_query(1)</b> <b>chirp_status(1)</b> <b>work_queue_status(1)</b> <b>deltadb_query(1)</b>    </li>
</ul>
