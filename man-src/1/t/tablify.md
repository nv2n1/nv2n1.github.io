---
title: "tablify(1)"
name: "tablify"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tablify/"
description: "tablify – turn a delimited text file into a text table"
---

<p>tablify – turn a delimited text file into a text table</p> <h2>SYNOPSIS</h2>
<pre><code>  tablify [options] file</code></pre><p>Options:</p><pre><code>  -h|--help           Show help
  -c|--comment        Define the beginning of a (single-line) comment 
  -n|--no-headers     Assume first line is data, not headers
  --no-pager          Do not use $ENV{'PAGER'} even if defined
  --strip-quotes      Strip " or ' around fields
  -l|--list           List the fields in the file (for use with -f)
  -f|--fields=f1[,f2] Show only fields in comma-separated list;
                      when used in conjunction with "no-headers"
                      the list should be field numbers (starting at 1);
                      otherwise, should be field names
  -w|where=f&lt;cmp&gt;v    Apply the "cmp" Perl operator to restrict output 
                      where field "f" matches the value "v";  acceptable
                      operators include ==, eq, &gt;, &gt;=, &lt;=, and =~
  -v|--vertical       Show records vertically
  -i|--limit=n        Limit to given number of records
  --fs=x              Use "x" as the field separator 
                      (default is tab "\t")
  --rs=x              Use "x" as the record separator 
                      (default is newline "\n")
  --as-html           Create an HTML table instead of plain text
  --headers           Comma-separated list of names matching 
                      the number of columns</code></pre><h2>DESCRIPTION</h2>
<p>This script is essentially a quick way to parse a delimited text file and view it as a nice ASCII table. By selecting only certain <b>fields</b>, employing a <b>where</b> clause to only select records where a field matches some value, and using the <b>limit</b> to only see some of the output, you almost have a mini-database front-end for a simple text file.</p> <h2>EXAMPLES</h2>
<p>Given a data file like this:</p>

<pre>  name,rank,serial_no,is_living,age
  George,General,190293,0,64
  Dwight,General,908348,0,75
  Attila,Hun,,0,56
  Tojo,Emporor,,0,87
  Tommy,General,998110,1,54
</pre>
<p>To find the fields you can reference, use the <b>list</b> option:</p>

<pre>  $ tablify --fs ',' -l people.dat 
  +-----------+-----------+
  | Field No. | Field     |
  +-----------+-----------+
  | 1         | name      |
  | 2         | rank      |
  | 3         | serial_no |
  | 4         | is_living |
  | 5         | age       |
  +-----------+-----------+
</pre>
<p>To extract just the name and serial numbers, use the <b>fields</b> option:</p>

<pre>  $ tablify --fs ',' -f name,serial_no people.dat 
  +--------+-----------+
  | name   | serial_no |
  +--------+-----------+
  | George | 190293    |
  | Dwight | 908348    |
  | Attila |           |
  | Tojo   |           |
  | Tommy  | 998110    |
  +--------+-----------+
  5 records returned
</pre>
<p>To extract the first through third fields and the fifth field (where field numbers start at &quot;1&quot; -- tip: use the <b>list</b> option to quickly determine field numbers), use this syntax for <b>fields</b>:</p>

<pre>  $ tablify --fs ',' -f 1-3,5 people.dat 
  +--------+---------+-----------+------+
  | name   | rank    | serial_no | age  |
  +--------+---------+-----------+------+
  | George | General | 190293    | 64   |
  | Dwight | General | 908348    | 75   |
  | Attila | Hun     |           | 56   |
  | Tojo   | Emporor |           | 87   |
  | Tommy  | General | 998110    | 54   |
  +--------+---------+-----------+------+
  5 records returned
</pre>
<p>To select only the ones with six serial numbers, use a <b>where</b> clause:</p>

<pre>  $ tablify --fs ',' -w 'serial_no=~/^\d{6}$/' people.dat
  +--------+---------+-----------+-----------+------+
  | name   | rank    | serial_no | is_living | age  |
  +--------+---------+-----------+-----------+------+
  | George | General | 190293    | 0         | 64   |
  | Dwight | General | 908348    | 0         | 75   |
  | Tommy  | General | 998110    | 1         | 54   |
  +--------+---------+-----------+-----------+------+
  3 records returned
</pre>
<p>To find Dwight's record, you would do this:</p>

<pre>  $ tablify --fs ',' -w 'name eq &quot;Dwight&quot;' people.dat
  +--------+---------+-----------+-----------+------+
  | name   | rank    | serial_no | is_living | age  |
  +--------+---------+-----------+-----------+------+
  | Dwight | General | 908348    | 0         | 75   |
  +--------+---------+-----------+-----------+------+
  1 record returned
</pre>
<p>To find the name of all the people with a serial number who are living:</p>

<pre>  $ tablify --fs ',' -f name -w 'is_living==1' -w 'serial_no&gt;0' people.dat 
  +-------+
  | name  |
  +-------+
  | Tommy |
  +-------+
  1 record returned
</pre>
<p>To filter outside of program and simply format the results, use &quot;-&quot; as the last argument to force reading of STDIN (and probably assume no headers):</p>

<pre>  $ grep General people.dat | tablify --fs ',' -f 1-3 --no-headers -
  +---------+--------+--------+
  | Field1  | Field2 | Field3 |
  +---------+--------+--------+
  | General | 190293 | 0      |
  | General | 908348 | 0      |
  | General | 998110 | 1      |
  +---------+--------+--------+
  3 records returned
</pre>
<p>When dealing with data lacking field names, you can specify &quot;no-headers&quot; and then refer to fields by number (starting at one), e.g.:</p>

<pre>  $ tail -5 people.dat | tablify --fs ',' --no-headers -w '3 eq &quot;General&quot;' -
  +--------+---------+--------+--------+--------+
  | Field1 | Field2  | Field3 | Field4 | Field5 |
  +--------+---------+--------+--------+--------+
  | George | General | 190293 | 0      | 64     |
  | Dwight | General | 908348 | 0      | 75     |
  | Tommy  | General | 998110 | 1      | 54     |
  +--------+---------+--------+--------+--------+
  3 records returned
</pre>
<p>If your file has many fields which are hard to see across the screen, consider using the vertical display with &quot;-v&quot; or &quot;--vertical&quot;, e.g.:</p>

<pre>  $ tablify --fs ',' -v --limit 1 people.dat
  ************ Record 1 ************
       name: George
       rank: General
  serial_no: 190293
  is_living: 0
       age : 64
  
  1 record returned
</pre> <h2>SEE ALSO</h2>
<ul> <li>Text::RecordParser</li> <li>Text::TabularDisplay</li> <li>DBD::CSV <p>Although I don't DBD::CSV this module, the idea was much the inspiration for this. I just didn't want to have to install DBI and DBD::CSV to get this kind of functionality. I think my interface is simpler.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2006-10 Ken Youens-Clark. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; version 2.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
