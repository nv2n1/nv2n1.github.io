---
title: "t.select(1)"
name: "t-select"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-select/"
description: "t.select – Select maps from space time datasets by topological relationships to other space time datasets using temporal algebra."
---

<p><i></i><b>t.select</b> - Select maps from space time datasets by topological relationships to other space time datasets using temporal algebra.</p> <h2>KEYWORDS</h2>
<p>temporal, metadata, time</p> <h2>SYNOPSIS</h2>
<p>t.select t.select --help t.select [-sd] [type=name] expression=expression [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-s</b></dt> 
<dd>Check the spatial topology of temporally related maps and select only spatially related maps</dd> 
<dt><b>-d</b></dt> 
<dd>Perform a dry run, compute all dependencies and module calls but don’t run them</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>type</b>=<i>name</i></dt> 
<dd>Type of the input space time dataset <br/> Options: <i>strds, stvds, str3ds</i> <br/> Default: <i>strds</i></dd> 
<dt><b>expression</b>=<i>expression</i> <b>[required]</b></dt> 
<dd>The temporal mapcalc expression</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.select</i> performs selection of maps that are registered in space time datasets using temporal algebra.</p> <h3>PROGRAM USE</h3>
<p>The module expects an <b>expression</b> as input parameter in the following form:</p>
<p>&quot;result = expression&quot;</p>
<p>The statement structure is similar to r.mapcalc, see r.mapcalc. Where <b>result</b> represents the name of a space time dataset (STDS)that will contain the result of the calculation that is given as <b>expression</b> on the right side of the equality sign. These expression can be any valid or nested combination of temporal operations and functions that are provided by the temporal algebra. <br/> The temporal algebra works with space time datasets of any type (STRDS, STR3DS and STVDS). The algebra provides methods for map selection from STDS based on their temporal relations. It is also possible to temporally shift maps, to create temporal buffer and to snap time instances to create a valid temporal topology. Furthermore expressions can be nested and evaluated in conditional statements (if, else statements). Within if-statements the algebra provides temporal variables like start time, end time, day of year, time differences or number of maps per time interval to build up conditions. These operations can be assigned to space time datasets or to the results of operations between space time datasets.</p>
<p>The type of the input space time datasets must be defined with the input parameter <b>type</b>. Possible options are STRDS, STVDS or STR3DS. The default is set to space time raster datasets (STRDS).</p>
<p>As default, topological relationships between space time datasets will be evaluated only temporal. Use the <b>s</b> flag to activate the additionally spatial topology evaluation.</p>
<p>The expression option must be passed as <b>quoted</b> expression, for example: <br/>
</p>
<pre>t.select expression=&quot;C = A : B&quot;
</pre><p>Where <b>C</b> is the new space time raster dataset that will contain maps from <b>A</b> that are selected by equal temporal relationships to the existing dataset <b>B</b> in this case.</p><h2>TEMPORAL ALGEBRA</h2>
<p>The temporal algebra provides a wide range of temporal operators and functions that will be presented in the following section.</p> <h3>TEMPORAL RELATIONS</h3>
<p>Several temporal topology relations between registered maps of space time datasets are supported: <br/>
</p>
<pre>equals            A ------
                  B ------
during            A  ----
                  B ------
contains          A ------
                  B  ----
starts            A ----
                  B ------
started           A ------
                  B ----
finishes          A   ----
                  B ------
finished          A ------
                  B   ----
precedes          A ----
                  B     ----
follows           A     ----
                  B ----
overlapped        A   ------
                  B ------
overlaps          A ------
                  B   ------
over              booth overlaps and overlapped
</pre>
<p>The relations must be read as: A is related to B, like - A equals B - A is during B - A contains B</p>
<p>Topological relations must be specified in {} parentheses. <br/>
</p> <h3>TEMPORAL OPERATORS</h3>
<p>The temporal algebra defines temporal operators that can be combined with other operators to perform spatio-temporal operations. The temporal operators process the time instances and intervals of two temporal related maps and calculate the result temporal extent by five different possibilities. <br/>
</p>
<pre>LEFT REFERENCE     l       Use the time stamp of the left space time dataset
INTERSECTION       i       Intersection
DISJOINT UNION     d       Disjoint union
UNION              u       Union
RIGHT REFERENCE    r       Use the time stamp of the right space time dataset
</pre> <h3>TEMPORAL SELECTION</h3>
<p>The temporal selection simply selects parts of a space time dataset without processing raster or vector data. The algebra provides a selection operator <b>:</b> that selects parts of a space time dataset that are temporally equal to parts of a second one by default. The following expression <br/>
</p>
<pre>C = A : B
</pre>
<p>means: Select all parts of space time dataset A that are equal to B and store it in space time dataset C. The parts are time stamped maps.</p>
<p>In addition the inverse selection operator <b>!:</b> is defined as the complement of the selection operator, hence the following expression <br/>
</p>
<pre>C = A !: B
</pre><p>means: select all parts of space time time dataset A that are not equal to B and store it in space time dataset (STDS) C.</p><p>To select parts of a STDS by different topological relations to other STDS, the temporal topology selection operator can be used. The operator consists of the temporal selection operator, the topological relations, that must be separated by the logical OR operator <b>|</b> and the temporal extent operator. All three parts are separated by comma and surrounded by curly braces: <br/>
</p>
<pre>{&quot;temporal selection operator&quot;, &quot;topological relations&quot;, &quot;temporal operator&quot;}
</pre><p>Examples:
</p><pre>C = A {:, equals} B
C = A {!:, equals} B
</pre><p>We can now define arbitrary topological relations using the OR operator &quot;|&quot; to connect them:
</p><pre>C = A {:,equals|during|overlaps} B
</pre><p>Select all parts of A that are equal to B, during B or overlaps B.
<br/>
In addition we can define the temporal extent of the result STDS by adding the temporal operator.
</p><pre>C = A {:, during,r} B
</pre><p>Select all parts of A that are during B and use the temporal extents from B for C.
<br/>
The selection operator is implicitly contained in the temporal topology selection operator, so that the following statements are exactly the same:
</p><pre>C = A : B
C = A {:} B
C = A {:,equal} B
C = A {:,equal,l} B
</pre><p>Same for the complementary selection:
</p><pre>C = A !: B
C = A {!:} B
C = A {!:,equal} B
C = A {!:,equal,l} B
</pre> <h3>CONDITIONAL STATEMENTS</h3>
<p>Selection operations can be evaluated within conditional statements. <br/>
</p>
<pre>Note A and B can either be space time datasets or expressions. The temporal
relationship between the conditions and the conclusions can be defined at the
beginning of the if statement. The relationship between then and else conclusion
must be always equal.
if statement                           decision option                        temporal relations
  if(if, then, else)
  if(conditions, A)                    A if conditions are True;              temporal topological relation between if and then is equal.
  if(conditions, A, B)                 A if conditions are True, B otherwise; temporal topological relation between if, then and else is equal.
  if(topologies, conditions, A)        A if conditions are True;              temporal topological relation between if and then is explicit specified by topologies.
  if(topologies, conditions, A, B)     A if conditions are True, B otherwise; temporal topological relation between if, then and else is explicit specified by topologies.
</pre>
<p>The conditions are comparison expressions that are used to evaluate space time datasets. Specific values of temporal variables are compared by logical operators and evaluated for each map of the STDS. <br/> <b>Important:</b> The conditions are evaluated from left to right.</p> <h3>Logical operators</h3>
<pre>Symbol  description
  ==    equal
  !=    not equal
  &gt;     greater than
  &gt;=    greater than or equal
  &lt;     less than
  &lt;=    less than or equal
  &amp;&amp;    and
  ||    or
</pre> <h3>Temporal functions</h3>
<p>The following temporal function are evaluated only for the STDS that must be given in parenthesis. <br/>
</p>
<pre>td(A)                    Returns a list of time intervals of STDS A
start_time(A)            Start time as HH::MM:SS
start_date(A)            Start date as yyyy-mm-DD
start_datetime(A)        Start datetime as yyyy-mm-DD HH:MM:SS
end_time(A)              End time as HH:MM:SS
end_date(A)              End date as yyyy-mm-DD
end_datetime(A)          End datetime as  yyyy-mm-DD HH:MM
start_doy(A)             Day of year (doy) from the start time [1 - 366]
start_dow(A)             Day of week (dow) from the start time [1 - 7], the start of the week is Monday == 1
start_year(A)            The year of the start time [0 - 9999]
start_month(A)           The month of the start time [1 - 12]
start_week(A)            Week of year of the start time [1 - 54]
start_day(A)             Day of month from the start time [1 - 31]
start_hour(A)            The hour of the start time [0 - 23]
start_minute(A)          The minute of the start time [0 - 59]
start_second(A)          The second of the start time [0 - 59]
end_doy(A)               Day of year (doy) from the end time [1 - 366]
end_dow(A)               Day of week (dow) from the end time [1 - 7], the start of the week is Monday == 1
end_year(A)              The year of the end time [0 - 9999]
end_month(A)             The month of the end time [1 - 12]
end_week(A)              Week of year of the end time [1 - 54]
end_day(A)               Day of month from the start time [1 - 31]
end_hour(A)              The hour of the end time [0 - 23]
end_minute(A)            The minute of the end time [0 - 59]
end_second(A)            The second of the end time [0 - 59]
</pre> <h3>Comparison operator</h3>
<p>The conditions are comparison expressions that are used to evaluate space time datasets. Specific values of temporal variables are compared by logical operators and evaluated for each map of the STDS and the related maps. For complex relations the comparison operator can be used to combine conditions: <br/> The structure is similar to the select operator with the extension of an aggregation operator: {&quot;comparison operator&quot;, &quot;topological relations&quot;, aggregation operator, &quot;temporal operator&quot;} <br/> This aggregation operator (| or &amp;) define the behaviour if a map is related the more than one map, e.g for the topological relations ’contains’. Should all (&amp;) conditions for the related maps be true or is it sufficient to have any (|) condition that is true. The resulting boolean value is then compared to the first condition by the comparison operator (|| or &amp;&amp;). As default the aggregation operator is related to the comparison operator: <br/> Comparison operator -&gt; aggregation operator: <br/>
</p>
<pre>|| -&gt; | and &amp;&amp; -&gt; &amp;
</pre>
<p>Examples: <br/>
</p>
<pre>Condition 1 {||, equal, r} Condition 2
Condition 1 {&amp;&amp;, equal|during, l} Condition 2
Condition 1 {&amp;&amp;, equal|contains, |, l} Condition 2
Condition 1 {&amp;&amp;, equal|during, l} Condition 2 &amp;&amp; Condition 3
Condition 1 {&amp;&amp;, equal|during, l} Condition 2 {&amp;&amp;,contains, |, r} Condition 3
</pre> <h3>Hash operator</h3>
<p>Additionally the number of maps in intervals can be computed and used in conditional statements with the hash (#) operator. <br/>
</p>
<pre>A{#, contains}B
</pre>
<p>This expression computes the number of maps from space time dataset B which are during the time intervals of maps from space time dataset A. <br/> A list of integers (scalars) corresponding to the maps of A that contain maps from B will be returned.</p>

<pre>C = if({equal}, A {#, contains} B &gt; 2, A {:, contains} B)
</pre><p>This expression selects all maps from A that temporally contains at least 2 maps from B and stores them in space time dataset C. The leading equal statement in the if condition specifies the temporal relation between the if and then part of the if expression. This is very important, so we do not need to specify a global time reference (a space time dataset) for temporal processing.</p><p>Furthermore the temporal algebra allows temporal buffering, shifting and snapping with the functions buff_t(), tshift() and tsnap() respectively. <br/>
</p>
<pre>buff_t(A, size)         Buffer STDS A with granule (&quot;1 month&quot; or 5)
tshift(A, size)         Shift STDS A with granule (&quot;1 month&quot; or 5)
tsnap(A)                Snap time instances and intervals of STDS A
</pre><h3>Single map with temporal extent</h3>
<p>The temporal algebra can also handle single maps with time stamps in the map function. <br/>
</p>
<pre>tmap()
</pre>
<p>For example: <br/>
</p>
<pre> C = A {:,during} tmap(event)
</pre>
<p>This statement select all maps from space time data set A that are during the temporal extent of single map ’event’</p> <h2>EXAMPLES</h2>
<p>Select all maps from space time dataset A which have equal time stamps with space time dataset B and C and are earlier that Jan. 1. 2005 and store them in space time dataset D. <br/>
</p>
<pre>D = if(start_date(A) &lt; &quot;2005-01-01&quot;, A : B : C)
</pre>
<p>Select all maps from space time dataset A which contains more than three maps of space time dataset B, else select maps from C with time stamps that are not equal to A and store them in space time dataset D. <br/>
</p>
<pre>D = if(A {#, contains} B &gt; 3, A {:, contains} B, C)
</pre>
<p>Select all maps from space time dataset B which are during the temporal buffered space time dataset A with a map interval of three days, else select maps from C and store them in space time dataset D. <br/>
</p>
<pre>D = if(contains, td(buff_t(A, &quot;1 days&quot;)) == 3, B, C)
</pre> <h2>REFERENCES</h2>
<p>Gebbert, S., Leppelt, T., Pebesma, E., 2019. A topology based spatio-temporal map algebra for big data analysis. Data 4, 86. https://doi.org/10.3390/data4020086</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.mapcalc</i> <i></i></p> <h2>AUTHORS</h2>
<p>Thomas Leppelt, Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.select source code (history)</p>
<p>Latest change: Sunday Jul 20 18:06:47 2025 in commit: ad7f155d7ad744c74bde965cc51b9575862e08f4</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
