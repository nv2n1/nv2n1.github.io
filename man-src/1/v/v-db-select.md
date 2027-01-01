---
title: "v.db.select(1)"
name: "v-db-select"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-db-select/"
description: "v.db.select – Prints vector map attributes."
---

<p><i></i><b>v.db.select</b> - Prints vector map attributes.</p> <h2>KEYWORDS</h2>
<p>vector, attribute table, database, SQL, export</p> <h2>SYNOPSIS</h2>
<p>v.db.select v.db.select --help v.db.select [-rcef] map=name [layer=string] [columns=name[,name,...]] [where=sql_query] [group=string] format=name [separator=character] [vertical_separator=character] [null_value=string] [file=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>Print minimal region extent of selected vector features instead of attributes</dd> 
<dt><b>-c</b></dt> 
<dd>Do not include column names in output</dd> 
<dt><b>-e</b></dt> 
<dd>Escape newline and backslash characters</dd> 
<dt><b>-f</b></dt> 
<dd>Exclude attributes not linked to features</dd> 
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
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>columns</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of attribute column(s)</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>group</b>=<i>string</i></dt> 
<dd>GROUP BY conditions of SQL statement without ’group by’ keyword</dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, csv, json, vertical</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Configurable plain text output <br/> <b>csv</b>: CSV (Comma Separated Values) <br/> <b>json</b>: JSON (JavaScript Object Notation) <br/> <b>vertical</b>: Plain text vertical output (instead of horizontal)</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline</dd> 
<dt><b>vertical_separator</b>=<i>character</i></dt> 
<dd>Output vertical record separator <br/> Special characters: pipe, comma, space, tab, newline</dd> 
<dt><b>null_value</b>=<i>string</i></dt> 
<dd>String representing NULL value</dd> 
<dt><b>file</b>=<i>name</i></dt> 
<dd>Name for output file (if omitted or &quot;-&quot; output to stdout)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.db.select</i> prints attributes of a vector map from one or several user selected attribute table columns.</p> <h3>Output formats</h3>
<p>Four different formats can be used depending on the circumstances using the <b>format</b> option: plain text, CSV, JSON, and vertical plain text.</p> <h3>Plain text</h3>
<p>The plain text is the default output which is most suitable for reading by humans, e.g., when working in the command line or obtaining specific values from the attribute table using the <i>v.db.select</i> GUI dialog.</p>
<p>The individual fields (attribute values) are separated by a pipe (|) which can be customized using the <b>separator</b> option. The records (rows) are separated by newlines.</p>
<p>Example with a pipe as a separator (the default): <br/>
</p>
<pre>cat|road_name|multilane|year|length
1|NC-50|no|2001|4825.369405
2|NC-50|no|2002|14392.589058
3|NC-98|no|2003|3212.981242
4|NC-50|no|2004|13391.907552
</pre><p>When escaping is enabled, the following characters in the fields are escaped: backslash (\\), carriage return (\r), line feed (\n), tabulator (\t), form feed (\f), and backslash (\b).</p><p>No quoting or escaping is performed by default, so if these characters are in the output, they look just like the separators. This is usually not a problem for humans looking at the output to get a general idea about query result or attribute table content.</p>
<p>Consequently, this format is not recommended for computers, e.g., for reading attribute data in Python scripts. It works for further parsing in limited cases when the values don’t contain separators or when the separators are set to one of the escaped characters.</p> <h3>CSV</h3>
<p>CSV (comma-separated values) has many variations. This module by default produces CSV with comma (,) as the field separator (delimiter). All text fields (based on the type) are quoted with double quotes. Double quotes in fields are represented as two double quotes. Newline characters in the fields are present as-is in the output. Header is included by default containing column names.</p>
<p>All full CSV parsers such as the ones in LibreOffice or Python are able to parse this format when configured to the above specification.</p>
<p>Example with default settings: <br/>
</p>
<pre>cat,road_name,multilane,year,length
1,&quot;NC-50&quot;,&quot;no&quot;,2001,4825.369405
2,&quot;NC-50&quot;,&quot;no&quot;,2002,14392.589058
3,&quot;NC-98&quot;,&quot;no&quot;,2003,3212.981242
4,&quot;NC-50&quot;,&quot;no&quot;,2004,13391.907552
</pre>
<p>If desired, the separator can be customized and escaping can be enabled with the same characters being escaped as for the plain text. Notably, newlines and tabs are escaped, double quotes are not, and the separator is not escaped either (unless it is a tab). However, the format is guaranteed only for the commonly used separators such as comma, semicolon, pipe, and tab.</p>
<p>Note that using multi-character separator is allowed, but not recommended as it is not generally supported by CSV readers.</p>
<p>CSV is the recommended format for further use in another analytical applications, especially for use with spreadsheet applications. For scripting, it is advantageous when tabular data is needed (rather than key-value pairs).</p> <h3>JSON</h3>
<p>JSON (JavaScript Object Notation) format is produced according to the specification so it is readily readable by JSON parsers. The standard JSON escapes are performed (backslash, carriage return, line feed, tabulator, form feed, backslash, and double quote) for string values. Numbers in the database such as integers and doubles are represented as numbers, while texts (TEXT, VARCHAR, etc.) and dates in the database are represented as strings in JSON. NULL values in database are represented as JSON null. Indentation and newlines in the output are minimal and not guaranteed.</p>
<p>Records which are the result of the query are stored under key records as an array (list) of objects (collections of key-value pairs). The keys for attributes are lowercase or uppercase depending on how the columns were defined in the database.</p>
<p>The JSON also contains information about columns stored under key info. Column names and types are under key columns. Each column has SQL data type under sql_type in all caps. A boolean is_number specifies whether the value is a number, i.e., integer or floating point number. The is_number value is added for convenience and it is recommended to rely on the types derived from the JSON representation or the SQL types. The definition of is_number may change in the future.</p>
<p>Example with added indentation: <br/>
</p>
<pre>{
  &quot;info&quot;: {
    &quot;columns&quot;: [
      {
        &quot;name&quot;: &quot;road_name&quot;,
        &quot;sql_type&quot;: &quot;CHARACTER&quot;,
        &quot;is_number&quot;: false
      },
      {
        &quot;name&quot;: &quot;year&quot;,
        &quot;sql_type&quot;: &quot;INTEGER&quot;,
        &quot;is_number&quot;: true
      },
      {
        &quot;name&quot;: &quot;length&quot;,
        &quot;sql_type&quot;: &quot;DOUBLE PRECISION&quot;,
        &quot;is_number&quot;: true
      }
    ]
  },
  &quot;records&quot;: [
    {
      &quot;road_name&quot;: &quot;NC-50&quot;,
      &quot;year&quot;: 2001,
      &quot;length&quot;: 4825.369405
    },
    {
      &quot;road_name&quot;: &quot;NC-50&quot;,
      &quot;year&quot;: 2001,
      &quot;length&quot;: 14392.589058
    }
  ]
}
</pre>
<p>JSON is the recommended format for reading the data in Python and for any uses and environments where convenient access to individual values is desired and JSON parser is available.</p> <h3>Vertical plain text</h3>
<p>In the vertical plain text format, each value is on a single line and is preceded by the name of the attribute (column) which is separated by separator. The individual records can be separated by the vertical separator (<b>vertical_separator</b> option).</p>
<p>Example with (horizontal) separator = and vertical separator newline: <br/>
</p>
<pre>cat=1
road_name=NC-50
multilane=no
year=2001
length=4825.369405
cat=2
road_name=NC-50
multilane=no
year=2002
length=14392.589058
</pre><p>Newline is automatically added after a vertical separator unless it is a newline which allows for separating the records, e.g., by multiple dashes. The escaping (<b>-e</b>) need to should be enabled in case the output is meant for reading by a computer rather than just as a data overview for humans. Escaping will ensure that values with newlines will be contained to a single line. This format is for special uses in scripting, for example, in combination with <b>columns</b> option set to one column only and escaping (<b>-e</b>) and no column names flags (<b>-c</b>). It is also advantageous when you need implement the parsing yourself.</p><h2>NOTES</h2> <ul> <li>CSV and JSON were added in version 8.0 as new primary formats for further consumption by scripts and other applications.</li> <li>Escaping of plain and vertical formats was extended from just backslash and newlines to all escapes from JSON except for double quote character.</li>
</ul> <h2>EXAMPLES</h2>
<p>All examples are based on the North Carolina sample dataset.</p> <h3>Select and show entire table</h3>
<pre>v.db.select map=roadsmajor
cat|MAJORRDS_|ROAD_NAME|MULTILANE|PROPYEAR|OBJECTID|SHAPE_LEN
1|1|NC-50|no|0|1|4825.369405
2|2|NC-50|no|0|2|14392.589058
3|3|NC-98|no|0|3|3212.981242
4|4|NC-50|no|0|4|13391.907552
...
</pre> <h3>Select and show single column from table</h3>
<p>Note: multiple columns can be specified as comma separated list. <br/>
</p>
<pre>v.db.select map=roadsmajor column=ROAD_NAME
NC-50
NC-50
NC-98
NC-50
NC-98
...
</pre> <h3>Print region extent of selected vector features</h3>
<pre>v.db.select -r map=roadsmajor where=&quot;ROAD_NAME = ’NC-98’&quot;
n=248425.389891
s=245640.640081
w=635906.517653
e=661979.801880
</pre> <h3>Select empty vector features (no data entries)</h3>
<pre>v.db.select geonames_wake where=&quot;ALTERNATEN IS NULL&quot;
cat|GEONAMEID|NAME|ASCIINAME|ALTERNATEN|FEATURECLA|FEATURECOD|...
8|4498303|West Raleigh|West Raleigh||P|PPL|US||NC|338759|123|...
14|4459467|Cary|Cary||P|PPL|US||NC|103945|146|152|America/Iqaluit|...
31|4452808|Apex|Apex||P|PPL|US||NC|30873|167|134|America/Iqaluit|...
...
</pre> <h3>Select not empty vector features (no data entries)</h3>
<pre>v.db.select geonames_wake where=&quot;ALTERNATEN IS NOT NULL&quot;
cat|GEONAMEID|NAME|ASCIINAME|ALTERNATEN|FEATURECLA|FEATURECOD|...
9|4487042|Raleigh|Raleigh|Raleigh,...
31299|4487056|Raleigh-Durham Airport|Raleigh-Durham Airport|...
...
</pre> <h3>Select features with distinct road names</h3>
<pre>v.db.select map=roadsmajor columns=ROAD_NAME group=ROAD_NAME
ROAD_NAME
I-40
I-440
I-540
NC-231
NC-39
NC-42
...
</pre>
<p>It is also possible to combine with <i>where</i> option <br/>
</p>
<pre>v.db.select map=roadsmajor columns=ROAD_NAME,MULTILANE group=ROAD_NAME where=’ROAD_NAME is not null’
ROAD_NAME|MULTILANE
I-40|yes
I-440|yes
I-540|yes
NC-231|no
NC-39|no
NC-42|no
NC-50|no
NC-54|no
NC-55|no
NC-96|no
NC-97|no
NC-98|no
US-1|
US-401|no
US-64|yes
US-70|yes
</pre>
<p>It can also use more columns in <i>group</i> option <br/>
</p>
<pre>v.db.select map=roadsmajor columns=ROAD_NAME,MULTILANE group=ROAD_NAME,MULTILANE where=’ROAD_NAME is not null’
ROAD_NAME|MULTILANE
I-40|yes
I-440|yes
I-540|yes
NC-231|no
NC-39|no
NC-42|no
NC-50|no
NC-54|no
NC-55|no
NC-96|no
NC-97|no
NC-98|no
US-1|
US-1|yes
US-401|no
US-401|yes
US-64|yes
US-70|yes
</pre> <h3>Read results in Python</h3>
<p>The <i>json</i> package in the standard Python library can load a JSON string obtained as output from the <i>v.db.select</i> module through the <i>read_command</i> function: <br/>
</p>
<pre>import json
import grass.script as gs
text = gs.read_command(&quot;v.db.select&quot;, map=&quot;roadsmajor&quot;, format=&quot;json&quot;)
data = json.loads(text)
for row in data[&quot;records&quot;]:
    print(row[&quot;ROAD_NAME&quot;])
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.select</i> <i></i></p>
<p><i></i> <i>GRASS SQL interface</i> <i></i></p> <h2>AUTHORS</h2>
<p>Radim Blazek, ITC-Irst, Trento, Italy <br/> Minimal region extent added by Martin Landa, FBK-irst (formerly ITC-irst), Trento, Italy <br/> Group option added by Luca Delucchi, Fondazione Edmund Mach, Trento, Italy <br/> Huidae Cho (JSON output, escaping and features-only flags) <br/> Vaclav Petras (true CSV output, format option and documentation)</p> <h2>SOURCE CODE</h2>
<p>Available at: v.db.select source code (history)</p>
<p>Latest change: Thursday Nov 06 22:27:54 2025 in commit: 298b38614712934179355ea767403d6bfea8f5f9</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
