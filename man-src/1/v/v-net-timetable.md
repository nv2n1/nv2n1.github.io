---
title: "v.net.timetable(1)"
name: "v-net-timetable"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-net-timetable/"
description: "v.net.timetable – Finds shortest path using timetables."
---

<p><i></i><b>v.net.timetable</b> - Finds shortest path using timetables.</p> <h2>KEYWORDS</h2>
<p>vector, network, shortest path</p> <h2>SYNOPSIS</h2>
<p>v.net.timetable v.net.timetable --help v.net.timetable input=name [layer=string] output=name [arc_layer=string] [node_layer=string] [arc_column=string] [arc_backward_column=string] [node_column=string] [walk_layer=string] route_id=name stop_time=name to_stop=name walk_length=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>arc_layer</b>=<i>string</i></dt> 
<dd>Arc layer <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>node_layer</b>=<i>string</i></dt> 
<dd>Node layer <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>2</i></dd> 
<dt><b>arc_column</b>=<i>string</i></dt> 
<dd>Arc forward/both direction(s) cost column (number)</dd> 
<dt><b>arc_backward_column</b>=<i>string</i></dt> 
<dd>Arc backward direction cost column (number)</dd> 
<dt><b>node_column</b>=<i>string</i></dt> 
<dd>Node cost column (number)</dd> 
<dt><b>walk_layer</b>=<i>string</i></dt> 
<dd>Layer number or name with walking connections or -1 <br/> A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name. <br/> Default: <i>-1</i></dd> 
<dt><b>route_id</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of column with route ids <br/> Default: <i>route_id</i></dd> 
<dt><b>stop_time</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of column with stop timestamps <br/> Default: <i>stop_time</i></dd> 
<dt><b>to_stop</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of column with stop ids <br/> Default: <i>to_stop</i></dd> 
<dt><b>walk_length</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of column with walk lengths <br/> Default: <i>length</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.net.timetable</i> finds the shortest path between two points using timetables. <i>v.net.timetable</i> reads input, one query per line, from the standard input and writes output to the standard output as well as to the <b>output</b> map and to tables linked to layers 1 and 2. Each line of input must follow one of the following formats: <br/>
</p>
<pre>PATH_ID FROM_X FROM_Y TO_X TO_Y START_TIME MIN_CHANGE MAX_CHANGES WALK_CHANGE
PATH_ID FROM_STOP TO_STOP START_TIME MIN_CHANGE MAX_CHANGES WALK_CHANGE
</pre>
<p>where PATH_ID is the identifier of a query that is used in the output map to differentiate between queries. Search begins at START_TIME. MIN_CHANGE gives the minimum number of time (inclusively) for a change from one route to another. MAX_CHANGES denotes the maximum number of changes allowed or -1 if infinity. WALK_CHANGE is 1 or 0 depending whether walking from a stop to another stop is considered a change or not. Finally, the path is found from FROM_STOP to TO_STOP in latter case and from the stop closest to (FROM_X, FROM_Y) coordinates to the stop closest to (TO_X, TO_Y) coordinates in former case. <br/> For each input query, module outputs a description of the shortest path to the standard output. For example, using the tables given below, for the following input: <br/>
</p>
<pre>47 130 300 0 1 5 0
</pre>
<p>the following output is produced: <br/>
</p>
<pre>Route 15, from 130 leaving at 15 arriving to 250 at 22
Walk from 250 leaving at 22 arriving to 300 at 24
</pre>
<p>Moreover, the module writes the path to the <b>output</b> map and stores all the information necessary to reconstruct the path to the tables. Table corresponding to stops/points is linked to layer 1 and looks, after the query, as follows: <br/>
</p>
<pre>cat|path_id|stop_id|index|arr_time|dep_time
1|47|130|1|0|15
2|47|250|2|22|22
3|47|300|3|24|24
</pre>
<p>where CAT is the category of a point in the map, PATH_ID is the path identifier, STOP_ID is the identifier of the stop as used in the input map, INDEX is the index of the stop on the path (i.e, index=1 is the first stop visited, ...) and ARR_TIME and DEP_TIME denote the arrival time and departure time respectively. Arrival time for the first stop on the path is always equal to START_TIME and departure time for the last stop is always equal to the arrival time. <br/> The table linked to the second layer corresponds to subroutes taken between stops. The following table is obtained for the above query: <br/>
</p>
<pre>cat|path_id|from_id|to_id|route_id|index|from_time|to_time
1|47|130|250|15|1|15|22
2|47|250|300|-1|2|22|24
</pre>
<p>where CAT is the category of lines of subroute between stops FROM_ID to TO_ID, ROUTE_ID is the identifier of the route taken or -1 if walking, INDEX and PATH_ID are as above and FROM_TIME and TO_TIME denote the times between which the route is taken. <br/> The <b>output</b> map contains the points on the positions of used stops. If a subroute is taken between two stops then a line segment is added between two corresponding points. Finally, instead of straight line segment, the actual paths of routes can be given in <b></b> <b>paths</b> layer. If this parameter is used then each line in the input map must contain identifiers as category numbers of all routes passing through the line. The module then finds the path between two stops and writes this path instead. In case of walking from one stop to another, straight line between the stops is used.</p> <h2>NOTES</h2>
<p>Timetables are stored in a table linked to the given <b>layer</b> of the <b>input</b> map. Timetable consists of routes and each route is just a sequence of stops with specified arrival times. If two sequences of stops differ only in times then they still correspond to two routes. For example, if there is a bus line that leaves every 20 minutes and follow exactly the same path every time then there still needs to be a separate route for every time. For each stop (given by the category number of the point) the table storing information about the routes must contain the list of all routes stopping at the stop(given by route identifiers) together with arrival times. That is, the table must contain three columns: stop - which is the key of the table, <b>route_id</b> and <b>stop_time</b> where each triple corresponds to a route arriving to a stop and a certain time. For example, a valid table might look as follows: <br/>
</p>
<pre>cat|route_id|stop_time
100|5|0
130|5|10
150|5|20
250|5|30
300|5|40
260|15|5
130|15|15
250|15|22
150|35|17
250|35|27
300|35|37
100|35|50
</pre>
<p>Note that <b>stop_time</b> is an integer and so you can use any units and offset to specify arrival times. <br/> Also, walking connections between stops can be given by a table linked to <b></b> <b>walking</b> layer of the <b>input</b> map. If this parameter is -1 then walking between stops is not allowed. The table must contain three columns: stop - which is the key of the table, <b>to_stop</b> and <b>length</b>. A record in the table says that it takes <b>length</b> <b></b> units of time to walk from stop to <b>to_stop</b>. The following is a valid table: <br/>
</p>
<pre>cat|length|to_stop
250|2|300
</pre>
<p>Beware that this only means that it is possible to walk from stop 250 to stop 300 but not the other way round.</p> <h2>EXAMPLES</h2>
<p>To find a path from stop with identifier 130 to stop with category 300, starting at time 0, with one time unit for change, maximum of 5 changes and with walking not considered a change of route, we use the following command: <br/>
</p>
<pre>echo &quot;47 130 300 0 1 5 0&quot; | v.net.timetable \
     input=buses output=path layer=5 walking=6 path=7
</pre>
<p>If, on the other hand, we know the coordinates of the places then the following command might be used: <br/>
</p>
<pre>echo &quot;47 10.31 54.31 90.21 28.21 0 1 5 0&quot; | v.net.timetable \
     input=buses output=path layer=5 walking=6 path=7
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.net,</i> <i>v.net.path,</i> <i>v.net.distance</i> <i></i></p> <h2>AUTHORS</h2>
<p>Daniel Bundala, Google Summer of Code 2009, Student <br/> Wolf Bergenheim, Mentor</p> <h2>SOURCE CODE</h2>
<p>Available at: v.net.timetable source code (history)</p>
<p>Latest change: Friday May 09 14:33:40 2025 in commit: b356c7e108fcbeca77474c8e83ebec8f1e7b3e4a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
