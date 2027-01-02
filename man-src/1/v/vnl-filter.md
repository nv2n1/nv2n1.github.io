---
title: "vnl-filter(1)"
name: "vnl-filter"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vnl-filter/"
description: "vnl-filter – filters vnlogs to select particular rows, fields"
---

<p>vnl-filter – filters vnlogs to select particular rows, fields</p> <h2>SYNOPSIS</h2>
<pre><code> $ cat run.vnl
 # time x   y   z   temperature
 3      1   2.3 4.8 30
 4      1.1 2.2 4.7 31
 6      1   2.0 4.0 35
 7      1   1.6 3.1 42
 $ &lt;run.vnl vnl-filter -p x,y,z | vnl-align
 # x  y   z
 1   2.3 4.8
 1.1 2.2 4.7
 1   2.0 4.0
 1   1.6 3.1
 $ &lt;run.vnl vnl-filter -p i=NR,time,'dist=sqrt(x*x + y*y + z*z)' | vnl-align
 # i time   dist
 1   3    5.41572
 2   4    5.30471
 3   6    4.58258
 4   7    3.62905
 $ &lt;run.vnl vnl-filter 'temperature &gt;= 35' | vnl-align
 # time x  y   z  temperature
 6      1 2.0 4.0 35
 7      1 1.6 3.1 42
 $ &lt;run.vnl vnl-filter --eval '{s += temperature} END { print "mean temp: " s/NR}'
 mean temp: 34.5
 $ &lt;run.vnl vnl-filter -p x,y | feedgnuplot --terminal 'dumb 80,30' --unset grid --domain --lines --exit
   2.3 +---------------------------------------------------------------------+
       |           +          +          ***************         +           |
       |                                                **************       |
       |                                                              *******|
   2.2 |-+                                                       ************|
       |                                                 ********            |
       |                                         ********                    |
   2.1 |-+                              *********                          +-|
       |                        ********                                     |
       |                ********                                             |
       |            ****                                                     |
     2 |-+         *                                                       +-|
       |           *                                                         |
       |           *                                                         |
       |           *                                                         |
   1.9 |-+         *                                                       +-|
       |           *                                                         |
       |           *                                                         |
       |           *                                                         |
   1.8 |-+         *                                                       +-|
       |           *                                                         |
       |           *                                                         |
   1.7 |-+         *                                                       +-|
       |           *                                                         |
       |           *                                                         |
       |           *          +           +           +          +           |
   1.6 +---------------------------------------------------------------------+
      0.98         1         1.02        1.04        1.06       1.08        1.1</code></pre><h2>DESCRIPTION</h2>
<p>This tool is largely a frontend for awk to operate on vnlog files. Vnlog is both an input and an output. This tool makes it very simple to select specific rows and columns for output and to manipulate the data in various ways.</p>
<p>This is a UNIX-style tool, so the input/output of this tool is strictly STDIN/STDOUT. Furthermore, in its usual form this tool is a filter, so the format of the output is <i>exactly</i> the same as the format of the input. The exception to this is when using &quot;--eval&quot;, in which the output is dependent on whatever expression we're evaluating.</p>
<p>This tool is convenient to process both stored data or live data; in the latter case, it's very useful to pipe the streaming output to &quot;feedgnuplot --stream&quot; to get a realtime visualization of the incoming data.</p>
<p>This tool reads enough of the input file to get a legend, at which point it constructs an awk program to do the main work, and execs to awk (it's possible to use perl as well, but this isn't as fast).</p> <h3>Input/output data format</h3>
<p>The input/output data is vnlog: a plain-text table of values. Any lines beginning with &quot;#&quot; are treated as comments, and are passed through. The first line that begins with &quot;#&quot; but not &quot;##&quot; or &quot;#!&quot; is a <i>legend</i> line. After the &quot;#&quot;, follow whitespace-separated field names. Each subsequent line is whitespace-separated values matching this legend. For instance, this is a valid vnlog file:</p>

<pre> #!/usr/bin/something
 ## more comments
 # x y z
 -0.016107 0.004362 0.005369
 -0.017449 0.006711 0.006711
 -0.018456 0.014093 0.006711
 -0.017449 0.018791 0.006376
</pre>
<p>&quot;vnl-filter&quot; uses this format for both the input and the output. The comments are preserved, but the legend is updated to reflect the fields in the output file.</p>
<p>A string &quot;-&quot; is used to indicate an undefined value, so this is also a valid vnlog file:</p>

<pre> # x y z
 1 2 3
 4 - 6
 - - 7
</pre> <h3>Filtering</h3>
<p>To select specific <i>columns</i>, pass their names to the &quot;-p&quot; option (short for &quot;--print&quot; or &quot;--pick&quot;, which are synonyms). In its simplest form, to grab only columns &quot;x&quot; and &quot;y&quot;, do</p>

<pre> vnl-filter -p x,y
</pre>
<p>See the detailed description of &quot;-p&quot; below for more detail.</p>
<p>To select specific <i>rows</i>, we use <i>matches</i> expressions. Anything on the &quot;vnl-filter&quot; commandline and not attached to any &quot;--xxx&quot; option is such an expression. For instance</p>

<pre> vnl-filter 'size &gt; 10'
</pre>
<p>would select only those rows whose &quot;size&quot; column contains a value &gt; 10. See the detailed description of matches expressions below for more detail.</p> <h3>Context lines</h3>
<p>&quot;vnl-filter&quot; supports the context output options (&quot;-A&quot;, &quot;-B&quot; and &quot;-C&quot;) exactly like the &quot;grep&quot; tool. I.e to print out all rows whose &quot;size&quot; column contains a value &gt; 10 <i>but also</i> include the 3 rows immediately before <i>and</i> after such matching rows, do this:</p>

<pre> vnl-filter -C3 'size &gt; 10'
</pre>
<p>&quot;-B&quot; reports the rows <i>before</i> matching ones and &quot;-A&quot; the rows <i>after</i> matching ones. &quot;-C&quot; reports both. Note that this applies <i>only</i> to <i>matches</i> expressions: records skipped because they fail &quot;--has&quot; or &quot;--skipempty&quot; are <i>not</i> included in contextual output.</p> <h3>Backend choice</h3>
<p>By default, the parsing of arguments and the legend happens in perl, which then constructs a simple awk script, and invokes &quot;mawk&quot; to actually read the data and to process it. This is done because awk is lighter weight and runs faster, which is important because our data sets could be quite large. We default to &quot;mawk&quot; specifically, since this is a simpler implementation than &quot;gawk&quot;, and runs much faster. If for whatever reason we want to do everything with perl, this can be requested with the &quot;--perl&quot; option.</p> <h3>Special functions</h3>
<p>For convenience we support several special functions in any expression passed on to awk or perl (named expressions, matches expressions, &quot;--eval&quot; strings). These generally maintain some internal state, and vnl-filter makes sure that this state is consistent. Note that these are evaluated <i>after</i> &quot;--skipcomments&quot; and &quot;--has&quot;. So any record skipped because of a &quot;--has&quot; expression, for instance, will <i>not</i> be considered in prev(), diff() and so on.</p>
<ul> <li>rel(x) returns value of &quot;x&quot; relative to the first value of &quot;x&quot;. For instance we might want to see the time or position relative to the start, not relative to some absolute beginning. Example:  <pre> $ cat tst.vnl
 # time x
 100    200
 101    212
 102    209
 $ &lt;tst.vnl vnl-filter -p 't=rel(time),x=rel(x)
 # t x
 0 0
 1 12
 2 9
    </pre> </li> <li>diff(x) returns the difference between the current value of &quot;x&quot; and the previous value of &quot;x&quot;. The first row will always be &quot;-&quot;. Example:  <pre> $ &lt;tst.vnl vnl-filter -p x,'d1=diff(x),d2=diff(diff(x))' | vnl-align
 # x d1 d2
   1  -  -
   8  7  7
  27 19 12
  64 37 18
 125 61 24
    </pre> </li> <li>sum(x) returns the cumulative sum of &quot;x&quot;. As diff(x) can be thought of as a derivative, sum(x) can be thought of as an integral. So &quot;diff(sum(x))&quot; would return the same value as &quot;x&quot; (except for the first row; diff() always returns &quot;-&quot; for the first row). <p>Example:</p>  <pre> $ &lt;tst.vnl vnl-filter -p 'x,s=sum(x),ds=diff(sum(x))' | vnl-align
 # x  s   ds
   1   1   -
   8   9   8
  27  36  27
  64 100  64
 125 225 125
    </pre> </li> <li>prev(x) returns the previous value of &quot;x&quot;. One could construct sum() and rel() using this, if they weren't already available.</li> <li>latestdefined(x) returns the most recent value of &quot;x&quot; that isn't &quot;-&quot;. If &quot;x&quot; isn't &quot;-&quot;, this simply returns &quot;x&quot;.</li>
</ul> <h2>ARGUMENTS</h2> <h3>Matches expressions</h3>
<p>Anything on the commandline not attached to any &quot;--xxx&quot; option is a <i>matches</i> expression. These are used to select particular records (rows) in a data file. For each row, we evaluate all the expressions. If <i>all</i> the expressions evaluate to true, that row is output. This expression is passed directly to the awk (or perl) backend.</p>
<p>Example: to select all rows that have valid data in column &quot;a&quot; <i>or</i> column &quot;b&quot; <i>or</i> column &quot;c&quot; you can</p>

<pre> vnl-filter 'a != &quot;-&quot; || b != &quot;-&quot; || c != &quot;-&quot;'
</pre>
<p>or</p>

<pre> vnl-filter --perl 'defined a || defined b || defined c'
</pre>
<p>As with the named expressions given to &quot;-p&quot; (described above), these are passed directly to awk, so anything that can be done with awk is supported here.</p> <h3>-p|--print|--pick expr</h3>
<p>These option provide the mechanism to select specific columns for output. For instance to pull out columns called &quot;lat&quot;, &quot;lon&quot;, and any column whose name contains the string &quot;feature_&quot;, do</p>

<pre> vnl-filter -p lat,lon,'feature_.*'
</pre>
<p>or, equivalently</p>

<pre> vnl-filter --print lat --print lon --print 'feature_.*'
</pre>
<p>We look for exact column name matches first, and if none are found, we try a regex. If there was no column called exactly &quot;feature_&quot;, then the above would be equivalent to</p>

<pre> vnl-filter -p lat,lon,feature_
</pre>
<p>This mechanism is much more powerful than just selecting columns. First off, we can rename chosen fields:</p>

<pre> vnl-filter -p w=feature_width
</pre>
<p>would pick the &quot;feature_width&quot; field, but the resulting column in the output would be named &quot;w&quot;. When renaming a column in this way regexen are <i>not</i> supported, and exact field names must be given. But the string to the right of the &quot;=&quot; is passed on directly to awk (after replacing field names with column indices), so any awk expression can be used here. For instance to compute the length of a vector in separate columns &quot;x&quot;, &quot;y&quot;, and &quot;z&quot; you can do:</p>

<pre> vnl-filter -p 'l=sqrt(x*x + y*y + z*z)'
</pre>
<p>A single column called &quot;l&quot; would be produced.</p>
<p>We can also <i>exclude</i> columns by preceding their name with &quot;!&quot;. This works like you expect. Rules:</p>
<ul> <li>The pick/exclude directives are processed in order given to produce the output picked-column list</li> <li>If the first &quot;-p&quot; item is an exclusion, we implicitly pick <i>all</i> the columns prior to processing the &quot;-p&quot;.</li> <li>The exclusion expressions match the <i>output</i> column names, not the <i>input</i> names.</li> <li>We match the exact column names first. If that fails, we match as a regex</li>
</ul>
<p>Example. To grab all the columns <i>except</i> the temperature(s) do this:</p>

<pre> vnl-filter -p !temperature
</pre>
<p>To grab all the columns that describe <i>something</i> about a robot (columns whose names have the string &quot;robot_&quot; in them), but <i>not</i> its temperature (i.e. <i>not</i> &quot;robot_temperature&quot;), do this:</p>

<pre> vnl-filter -p robot_,!temperature
</pre> <h3>--has a,b,c,...</h3>
<p>Used to select records (rows) that have a non-empty value in a particular field (column). A <i>null</i> value in a column is designated with a single &quot;-&quot;. If we want to select only records that have a value in the &quot;x&quot; column, we pass &quot;--has x&quot;. To select records that have data for <i>all</i> of a given set of columns, the &quot;--has&quot; option can be repeated, or these multiple columns can be given in a whitespace-less comma-separated list. For instance if we want only records that have data in <i>both</i> columns &quot;x&quot; <i>and</i> &quot;y&quot; we can pass in &quot;--has x,y&quot; or &quot;--has x --has y&quot;. If we want to combine multiple columns in an <i>or</i> (select rows that have data in <i>any</i> of a given set of columns), use a matches expression, as documented below.</p>
<p>If we want to select a column <i>and</i> pick only rows that have a value in this column, a shorthand syntax exists:</p>

<pre> vnl-filter --has col -p col
</pre>
<p>is equivalent to</p>

<pre> vnl-filter -p +col
</pre>
<p>Note that just like the column specifications in &quot;-p&quot; the columns given to &quot;--has&quot; must match exactly <i>or</i> as a regex. In either case, a unique matching column must be found.</p> <h3>-l|list-columns</h3>
<p>Instead of doing any processing, parse the input to get the available columns, print those out, and exit</p> <h3>-A N|--after-context N</h3>
<p>Output N lines following each <i>matches</i> expression, even those lines that do not themselves match. This works just like the &quot;grep&quot; options of the same name. See &quot;Context lines&quot;</p> <h3>-B N|--before-context N</h3>
<p>Output N lines preceding each <i>matches</i> expression, even those lines that do not themselves match. This works just like the &quot;grep&quot; options of the same name. See &quot;Context lines&quot;</p> <h3>-C N|--context N</h3>
<p>Output N lines preceding and following each <i>matches</i> expression, even those lines that do not themselves match. This works just like the &quot;grep&quot; options of the same name. See &quot;Context lines&quot;</p> <h3>--eval expr</h3>
<p>Instead of printing out all matching records and picked columns, just run the given chunk of awk (or perl). In this mode of operation, &quot;vnl-filter&quot; acts just like a glorified awk, that allows fields to be accessed by name instead of by number, as it would be in raw awk.</p>
<p>Since the expression may print <i>anything</i> or nothing at all, the output in this mode is not necessarily itself a valid vnlog stream. And no column-selecting arguments should be given, since they make no sense in this mode.</p>
<p>In awk the expr is a full set of pattern/action statements. So to print the sum of columns &quot;a&quot; and &quot;b&quot; in each row, and at the end, print the sum of all values in the &quot;a&quot; column</p>

<pre> vnl-filter --eval '{print a+b; suma += a} END {print suma}'
</pre>
<p>In perl the arbitrary expression fits in like this:</p>

<pre> sub evalexpr
 {
   eval expression;     # evaluate the arbitrary expression
 }
 while(&lt;&gt;) # read each line
 {
   chomp;
   next unless matches; # skip non-matching lines
   evalexpr();
 }
</pre> <h3>--function|--sub</h3>
<p>Evaluates the given expression as a function that can be used in other expressions. This is most useful when you want to print something that can't trivially be written as a simple expression. For instance:</p>

<pre> $ cat tst.vnl
 # s
 1-2
 3-4
 5-6
 $ &lt; tst.vnl
   vnl-filter --function 'before(x) { sub(&quot;-.*&quot;,&quot;&quot;,x); return x }' \
              --function 'after(x)  { sub(&quot;.*-&quot;,&quot;&quot;,x); return x }' \
              -p 'b=before(s),a=after(s)'
 # b a
 1 2
 3 4
 5 6
</pre>
<p>See the CAVEATS section below if you're doing something sufficiently-complicated where you need this.</p> <h3>--function-abs|--sub-abs</h3>
<p>Convenience option to add an absolute-value abs() function. This is only useful for awk programs (the default, no &quot;--perl&quot; given) since perl already provides abs() by default.</p> <h3>--begin|--BEGIN</h3>
<p>Evaluates the given expression in the BEGIN {} block of the generated awk (or perl) program.</p> <h3>--end|--END</h3>
<p>Evaluates the given expression in the END {} block of the generated awk (or perl) program.</p> <h3>--[no]skipempty</h3>
<p>Do [not] skip records where all fields are blank. By default we <i>do</i> skip all empty records; to include them, pass &quot;--noskipempty&quot;</p> <h3>--skipcomments</h3>
<p>Don't output non-legend comments</p> <h3>--perl</h3>
<p>By default all procesing is performed by &quot;mawk&quot;, but if for whatever reason we want perl instead, pass &quot;--perl&quot;. Both modes work, but &quot;mawk&quot; is noticeably faster. &quot;--perl&quot; could be useful because it is more powerful, which could be important since a number of things pass commandline strings directly to the underlying language (named expressions, matches expressions, &quot;--eval&quot; strings). Note that while variables in perl use sigils, column references should <i>not</i> use sigils. To print the sum of all values in column &quot;a&quot; you'd do this in awk</p>

<pre> vnl-filter --eval '{suma += a} END {print suma}'
</pre>
<p>and this in perl</p>

<pre> vnl-filter --perl --eval '{$suma += a} END {say $suma}'
</pre>
<p>The perl strings are evaluated without &quot;use strict&quot; or &quot;use warnings&quot; so I didn't have to declare $suma in the example.</p>
<p>With &quot;--perl&quot;, empty strings (&quot;-&quot; in the vnlog file) are converted to &quot;undef&quot;.</p> <h3>--dumpexprs</h3>
<p>Used for debugging. This spits out all the final awk (or perl) program we run for the given commandline options and given input. This is the final program, with the column references resolved to numeric indices, so one can figure out what went wrong.</p> <h3>--unbuffered</h3>
<p>Flushes each line after each print. This makes sure each line is output as soon as it is available, which is crucial for realtime output and streaming plots.</p> <h3>--stream</h3>
<p>Synonym for &quot;--unbuffered&quot;</p> <h2>CAVEATS</h2>
<p>This tool is very lax in its input validation (on purpose). As a result, columns with names like %CPU and &quot;TIME+&quot; do work (i.e. you can more or less feed in output from &quot;top -b&quot;). The downside is that shooting yourself in the foot is possible. This tradeoff is currently tuned to be very permissive, which works well for my use cases. I'd be interested in hearing other people's experiences. Potential pitfalls/unexpected behaviors:</p>
<ul> <li>All column names are replaced in all eval strings without regard to context. The earlier example that reports the sum of values in a column: vnl-filter --eval '{suma += a} END {print suma}' will work fine if we <i>do</i> have a column named &quot;a&quot; and do <i>not</i> have a column named &quot;suma&quot;. But will not do the right thing if any of those are violated. For instance, if a column &quot;a&quot; doesn't exist, then &quot;awk&quot; would see &quot;suma += a&quot; instead of something like &quot;suma += $5&quot;. &quot;a&quot; would be an uninitialized variable, which evaluates to 0, so the full &quot;vnl-filter&quot; command would not fail, but would print 0 instead. It's the user's responsibility to make sure we're talking about the right columns. The focus here was one-liners so hopefully nobody has so many columns, they can't keep track of all of them in their head. I don't see any way to resolve this without seriously impacting the scope of the tool, so I'm leaving this alone.</li> <li>It is natural to use vnlog as a database. You can run queries with something like  <pre> vnl-filter 'key == 5'
    </pre> <p>This works. But unlike a real database this is clearly a linear lookup. With large data files, this would be significantly slower than the logarithmic searches provided by a real database. The meaning of &quot;large&quot; and &quot;significant&quot; varies, and you should test it. In my experience vnlog &quot;databases&quot; scale surprisingly well. But at some point, importing your data to something like sqlite is well worth it.</p> </li> <li>When substituting column names I match <i>either</i> a word-nonword transition (&quot;\b&quot;) <i>or</i> a whitespace-nonword transition. The word boundaries is what would be used 99% of the time. But the keys may have special characters in them, which don't work with &quot;\b&quot;. This means that whitespace becomes important: &quot;1+%CPU&quot; will not be parsed as expected, which is correct since &quot;+%CPU&quot; is also a valid field name. But &quot;1+ %CPU&quot; will be parsed correctly, so if you have weird field names, put the whitespace into your expressions. It'll make them more readable anyway.</li> <li>Strings passed to &quot;-p&quot; are split on &quot;,&quot; <i>except</i> if the &quot;,&quot; is inside balanced &quot;()&quot;. This makes it possible to say things like vnl-filter --function 'f(a,b) { ... }' -p 'c=f(a,b)'. This is probably the right behavior, although some questionable looking field names become potentially impossible: &quot;f(a&quot; and &quot;b)&quot; <i>could</i> otherwise be legal field names, but you're probably asking for trouble if you do that.</li> <li>Currently there're two modes: a pick/print mode and an &quot;--eval&quot; mode. Then there's also &quot;--function&quot;, which adds bits of &quot;--eval&quot; to the pick/print mode, but it feels maybe insufficient. I don't yet have strong feelings about what this should become. Comments welcome</li>
</ul> <h2>REPOSITORY</h2>
<p>https://github.com/dkogan/vnlog/</p> <h2>AUTHOR</h2>
<p>Dima Kogan &quot;&lt;dima@secretsauce.net&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2016-2017 California Institute of Technology</p>
<p>Copyright 2017-2019 Dima Kogan &quot;&lt;dima@secretsauce.net&gt;&quot;</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.</p>
