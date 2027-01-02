---
title: "stilts-tmatch2(1)"
name: "stilts-tmatch2"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-tmatch2/"
description: "stilts-tmatch2 – Crossmatches 2 tables using flexible criteria"
---

<p>stilts-tmatch2 – Crossmatches 2 tables using flexible criteria</p> <h2>SYNOPSIS</h2>
<pre><code>stilts tmatch2 [in1=&lt;table1&gt;] [ifmt1=&lt;in-format&gt;] [in2=&lt;table2&gt;] [ifmt2=&lt;in-format&gt;] [icmd1=&lt;cmds&gt;] [icmd2=&lt;cmds&gt;] [ocmd=&lt;cmds&gt;] [omode=out|meta|stats|count|checksum|cgi|discard|topcat|samp|tosql|gui] [out=&lt;out-table&gt;] [ofmt=&lt;out-format&gt;] [matcher=&lt;matcher-name&gt;] [values1=&lt;expr-list&gt;] [values2=&lt;expr-list&gt;] [params=&lt;match-params&gt;] [tuning=&lt;tuning-params&gt;] [join=1and2|1or2|all1|all2|1not2|2not1|1xor2] [find=all|best|best1|best2] [fixcols=none|dups|all] [suffix1=&lt;label&gt;] [suffix2=&lt;label&gt;] [scorecol=&lt;col-name&gt;] [progress=none|log|time|profile] [runner=parallel|parallel&lt;n&gt;|parallel-all|sequential|classic|partest]</code></pre><h2>DESCRIPTION</h2>
<p><i>tmatch2</i> is an efficient and highly configurable tool for crossmatching pairs of tables. It can match rows between tables on the basis of their relative position in the sky, or alternatively using many other criteria such as separation in some isotropic or anisotropic Cartesian space, identity of a key value, or some combination of these; the full range of match criteria is discussed in SUN/256. You can choose whether you want to identify all the matches or only the closest, and what form the output table takes, for instance matched rows only, or all rows from one or both tables, or only the unmatched rows.</p>

<p>If you simply want to match two tables based on sky position with a fixed maximum separation, you may find the <i>tskymatch2</i> command easier to use.</p>

<p><b>Note:</b> the <i>duptag1</i> and <i>duptag2</i> parameters have been replaced at version 1.4 by <i>suffix1</i> and <i>suffix2</i> for consistency with other table join tasks.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>in1=</b><i>&lt;table1&gt;</i></dt> 

</dl>
<p>The location of the first input table. This may take one of the following forms:</p>

<ul> <li>A filename.</li> <li>A URL.</li> <li>The special value &quot;<i>-</i>&quot;, meaning standard input. In this case the input format must be given explicitly using the <i>ifmt1</i> parameter. Note that not all formats can be streamed in this way.</li> <li>A scheme specification of the form <i>:&lt;scheme-name&gt;:&lt;scheme-args&gt;</i>.</li> <li>A system command line with either a &quot;<i>&lt;</i>&quot; character at the start, or a &quot;<i>|</i>&quot; character at the end (&quot;<i>&lt;syscmd</i>&quot; or &quot;<i>syscmd|</i>&quot;). This executes the given pipeline and reads from its standard output. This will probably only work on unix-like systems.</li>
</ul>
<p><br/> In any case, compressed data in one of the supported compression formats (gzip, Unix compress or bzip2) will be decompressed transparently.</p> <dl> 
<dt><b>ifmt1=</b><i>&lt;in-format&gt;</i></dt> 

</dl>
<p>Specifies the format of the first input table as specified by parameter <i>in1</i>. The known formats are listed in SUN/256. This flag can be used if you know what format your table is in. If it has the special value <i>(auto)</i> (the default), then an attempt will be made to detect the format of the table automatically. This cannot always be done correctly however, in which case the program will exit with an error explaining which formats were attempted. This parameter is ignored for scheme-specified tables.</p> <dl> 
<dt><b>in2=</b><i>&lt;table2&gt;</i></dt> 

</dl>
<p>The location of the second input table. This may take one of the following forms:</p>

<ul> <li>A filename.</li> <li>A URL.</li> <li>The special value &quot;<i>-</i>&quot;, meaning standard input. In this case the input format must be given explicitly using the <i>ifmt2</i> parameter. Note that not all formats can be streamed in this way.</li> <li>A scheme specification of the form <i>:&lt;scheme-name&gt;:&lt;scheme-args&gt;</i>.</li> <li>A system command line with either a &quot;<i>&lt;</i>&quot; character at the start, or a &quot;<i>|</i>&quot; character at the end (&quot;<i>&lt;syscmd</i>&quot; or &quot;<i>syscmd|</i>&quot;). This executes the given pipeline and reads from its standard output. This will probably only work on unix-like systems.</li>
</ul>
<p><br/> In any case, compressed data in one of the supported compression formats (gzip, Unix compress or bzip2) will be decompressed transparently.</p> <dl> 
<dt><b>ifmt2=</b><i>&lt;in-format&gt;</i></dt> 

</dl>
<p>Specifies the format of the second input table as specified by parameter <i>in2</i>. The known formats are listed in SUN/256. This flag can be used if you know what format your table is in. If it has the special value <i>(auto)</i> (the default), then an attempt will be made to detect the format of the table automatically. This cannot always be done correctly however, in which case the program will exit with an error explaining which formats were attempted. This parameter is ignored for scheme-specified tables.</p> <dl> 
<dt><b>icmd1=</b><i>&lt;cmds&gt;</i></dt> 

</dl>
<p>Specifies processing to be performed on the first input table as specified by parameter <i>in1</i>, before any other processing has taken place. The value of this parameter is one or more of the filter commands described in SUN/256. If more than one is given, they must be separated by semicolon characters (&quot;;&quot;). This parameter can be repeated multiple times on the same command line to build up a list of processing steps. The sequence of commands given in this way defines the processing pipeline which is performed on the table.</p><p>Commands may alternatively be supplied in an external file, by using the indirection character '<i>@</i>'. Thus a value of &quot;<i>@filename</i>&quot; causes the file <i>filename</i> to be read for a list of filter commands to execute. The commands in the file may be separated by newline characters and/or semicolons, and lines which are blank or which start with a '<i>#</i>' character are ignored. A backslash character '<i>\fR' at the end of a line joins it with the following line.</i></p>
 <dl> 
<dt><b>icmd2=</b><i>&lt;cmds&gt;</i></dt> 

</dl>
<p>Specifies processing to be performed on the second input table as specified by parameter <i>in2</i>, before any other processing has taken place. The value of this parameter is one or more of the filter commands described in SUN/256. If more than one is given, they must be separated by semicolon characters (&quot;;&quot;). This parameter can be repeated multiple times on the same command line to build up a list of processing steps. The sequence of commands given in this way defines the processing pipeline which is performed on the table.</p><p>Commands may alternatively be supplied in an external file, by using the indirection character '<i>@</i>'. Thus a value of &quot;<i>@filename</i>&quot; causes the file <i>filename</i> to be read for a list of filter commands to execute. The commands in the file may be separated by newline characters and/or semicolons, and lines which are blank or which start with a '<i>#</i>' character are ignored. A backslash character '<i>\fR' at the end of a line joins it with the following line.</i></p>
 <dl> 
<dt><b>ocmd=</b><i>&lt;cmds&gt;</i></dt> 

</dl>
<p>Specifies processing to be performed on the output table, after all other processing has taken place. The value of this parameter is one or more of the filter commands described in SUN/256. If more than one is given, they must be separated by semicolon characters (&quot;;&quot;). This parameter can be repeated multiple times on the same command line to build up a list of processing steps. The sequence of commands given in this way defines the processing pipeline which is performed on the table.</p><p>Commands may alternatively be supplied in an external file, by using the indirection character '<i>@</i>'. Thus a value of &quot;<i>@filename</i>&quot; causes the file <i>filename</i> to be read for a list of filter commands to execute. The commands in the file may be separated by newline characters and/or semicolons, and lines which are blank or which start with a '<i>#</i>' character are ignored. A backslash character '<i>\fR' at the end of a line joins it with the following line.</i></p>
 <dl> 
<dt><b>omode=</b><i>out|meta|stats|count|checksum|cgi|discard|topcat|samp|tosql|gui</i></dt> 

</dl>
<p>The mode in which the result table will be output. The default mode is <i>out</i>, which means that the result will be written as a new table to disk or elsewhere, as determined by the <i>out</i> and <i>ofmt</i> parameters. However, there are other possibilities, which correspond to uses to which a table can be put other than outputting it, such as displaying metadata, calculating statistics, or populating a table in an SQL database. For some values of this parameter, additional parameters (<i>&lt;mode-args&gt;</i>) are required to determine the exact behaviour.</p><p>Possible values are</p> 
<ul> <li><i>out</i></li> <li><i>meta</i></li> <li><i>stats</i></li> <li><i>count</i></li> <li><i>checksum</i></li> <li><i>cgi</i></li> <li><i>discard</i></li> <li><i>topcat</i></li> <li><i>samp</i></li> <li><i>tosql</i></li> <li><i>gui</i></li>
</ul>
<p><br/> Use the <i>help=omode</i> flag or see SUN/256 for more information.</p> <dl> 
<dt><b>out=</b><i>&lt;out-table&gt;</i></dt> 

</dl>
<p>The location of the output table. This is usually a filename to write to. If it is equal to the special value &quot;-&quot; (the default) the output table will be written to standard output.</p><p>This parameter must only be given if <i>omode</i> has its default value of &quot;<i>out</i>&quot;.</p>
 <dl> 
<dt><b>ofmt=</b><i>&lt;out-format&gt;</i></dt> 

</dl>
<p>Specifies the format in which the output table will be written (one of the ones in SUN/256 - matching is case-insensitive and you can use just the first few letters). If it has the special value &quot;<i>(auto)</i>&quot; (the default), then the output filename will be examined to try to guess what sort of file is required usually by looking at the extension. If it's not obvious from the filename what output format is intended, an error will result.</p><p>This parameter must only be given if <i>omode</i> has its default value of &quot;<i>out</i>&quot;.</p>
 <dl> 
<dt><b>matcher=</b><i>&lt;matcher-name&gt;</i></dt> 

</dl>
<p>Defines the nature of the matching that will be performed. Depending on the name supplied, this may be positional matching using celestial or Cartesian coordinates, exact matching on the value of a string column, or other things. A list and explanation of the available matching algorithms is given in SUN/256. The value supplied for this parameter determines the meanings of the values required by the <i>params</i>, <i>values*</i> and <i>tuning</i> parameter(s).</p> <dl> 
<dt><b>values1=</b><i>&lt;expr-list&gt;</i></dt> 

</dl>
<p>Defines the values from table 1 which are used to determine whether a match has occurred. These will typically be coordinate values such as RA and Dec and perhaps some per-row error values as well, though exactly what values are required is determined by the kind of match as determined by <i>matcher</i>. Depending on the kind of match, the number and type of the values required will be different. Multiple values should be separated by whitespace; if whitespace occurs within a single value it must be 'quoted' or &quot;quoted&quot;. Elements of the expression list are commonly just column names, but may be algebraic expressions calculated from zero or more columns as explained in SUN/256.</p> <dl> 
<dt><b>values2=</b><i>&lt;expr-list&gt;</i></dt> 

</dl>
<p>Defines the values from table 2 which are used to determine whether a match has occurred. These will typically be coordinate values such as RA and Dec and perhaps some per-row error values as well, though exactly what values are required is determined by the kind of match as determined by <i>matcher</i>. Depending on the kind of match, the number and type of the values required will be different. Multiple values should be separated by whitespace; if whitespace occurs within a single value it must be 'quoted' or &quot;quoted&quot;. Elements of the expression list are commonly just column names, but may be algebraic expressions calculated from zero or more columns as explained in SUN/256.</p> <dl> 
<dt><b>params=</b><i>&lt;match-params&gt;</i></dt> 

</dl>
<p>Determines the parameters of this match. This is typically one or more tolerances such as error radii. It may contain zero or more values; the values that are required depend on the match type selected by the <i>matcher</i> parameter. If it contains multiple values, they must be separated by spaces; values which contain a space can be 'quoted' or &quot;quoted&quot;.</p> <dl> 
<dt><b>tuning=</b><i>&lt;tuning-params&gt;</i></dt> 

</dl>
<p>Tuning values for the matching process, if appropriate. It may contain zero or more values; the values that are permitted depend on the match type selected by the <i>matcher</i> parameter. If it contains multiple values, they must be separated by spaces; values which contain a space can be 'quoted' or &quot;quoted&quot;. If this optional parameter is not supplied, sensible defaults will be chosen.</p> <dl> 
<dt><b>join=</b><i>1and2|1or2|all1|all2|1not2|2not1|1xor2</i></dt> 

</dl>
<p>Determines which rows are included in the output table. The matching algorithm determines which of the rows from the first table correspond to which rows from the second. This parameter determines what to do with that information. Perhaps the most obvious thing is to write out a table containing only rows which correspond to a row in both of the two input tables. However, you may also want to see the unmatched rows from one or both input tables, or rows present in one table but unmatched in the other, or other possibilities. The options are:</p>

<ul> <li><i>1and2</i>: An output row for each row represented in both input tables (INNER JOIN)</li> <li><i>1or2</i>: An output row for each row represented in either or both of the input tables (FULL OUTER JOIN)</li> <li><i>all1</i>: An output row for each matched or unmatched row in table 1 (LEFT OUTER JOIN)</li> <li><i>all2</i>: An output row for each matched or unmatched row in table 2 (RIGHT OUTER JOIN)</li> <li><i>1not2</i>: An output row only for rows which appear in the first table but are not matched in the second table</li> <li><i>2not1</i>: An output row only for rows which appear in the second table but are not matched in the first table</li> <li><i>1xor2</i>: An output row only for rows represented in one of the input tables but not the other one</li>
</ul> 
 <dl> 
<dt><b>find=</b><i>all|best|best1|best2</i></dt> 

</dl>
<p>Determines what happens when a row in one table can be matched by more than one row in the other table. The options are:</p>

<ul> <li><i>all</i>: All matches. Every match between the two tables is included in the result. Rows from both of the input tables may appear multiple times in the result.</li> <li><i>best</i>: Best match, symmetric. The best pairs are selected in a way which treats the two tables symmetrically. Any input row which appears in one result pair is disqualified from appearing in any other result pair, so each row from both input tables will appear in at most one row in the result.</li> <li><i>best1</i>: Best match for each Table 1 row. For each row in table 1, only the best match from table 2 will appear in the result. Each row from table 1 will appear a maximum of once in the result, but rows from table 2 may appear multiple times.</li> <li><i>best2</i>: Best match for each Table 2 row. For each row in table 2, only the best match from table 1 will appear in the result. Each row from table 2 will appear a maximum of once in the result, but rows from table 1 may appear multiple times.</li>
</ul>
<p><br/> The differences between <i>best</i>, <i>best1</i> and <i>best2</i> are a bit subtle. In cases where it's obvious which object in each table is the best match for which object in the other, choosing betwen these options will not affect the result. However, in crowded fields (where the distance between objects within one or both tables is typically similar to or smaller than the specified match radius) it will make a difference. In this case one of the asymmetric options (<i>best1</i> or <i>best2</i>) is usually more appropriate than <i>best</i>, but you'll have to think about which of them suits your requirements. The performance (time and memory usage) of the match may also differ between these options, especially if one table is much bigger than the other.</p> <dl> 
<dt><b>fixcols=</b><i>none|dups|all</i></dt> 

</dl>
<p>Determines how input columns are renamed before use in the output table. The choices are:</p>

<ul> <li><i>none</i>: columns are not renamed</li> <li><i>dups</i>: columns which would otherwise have duplicate names in the output will be renamed to indicate which table they came from</li> <li><i>all</i>: all columns will be renamed to indicate which table they came from</li>
</ul>
<p><br/> If columns are renamed, the new ones are determined by <i>suffix*</i> parameters.</p> <dl> 
<dt><b>suffix1=</b><i>&lt;label&gt;</i></dt> 

</dl>
<p>If the <i>fixcols</i> parameter is set so that input columns are renamed for insertion into the output table, this parameter determines how the renaming is done. It gives a suffix which is appended to all renamed columns from table 1.</p> <dl> 
<dt><b>suffix2=</b><i>&lt;label&gt;</i></dt> 

</dl>
<p>If the <i>fixcols</i> parameter is set so that input columns are renamed for insertion into the output table, this parameter determines how the renaming is done. It gives a suffix which is appended to all renamed columns from table 2.</p> <dl> 
<dt><b>scorecol=</b><i>&lt;col-name&gt;</i></dt> 

</dl>
<p>Gives the name of a column in the output table to contain the &quot;match score&quot; for each pairwise match. The meaning of this column is dependent on the chosen <i>matcher</i>, but it typically represents a distance of some kind between the two matching points. If a null value is chosen, no score column will be inserted in the output table. The default value of this parameter depends on <i>matcher</i>.</p> <dl> 
<dt><b>progress=</b><i>none|log|time|profile</i></dt> 

</dl>
<p>Determines whether information on progress of the match should be output to the standard error stream as it progresses. For lengthy matches this is a useful reassurance and can give guidance about how much longer it will take. It can also be useful as a performance diagnostic.</p><p>The options are:</p> 
<ul> <li><i>none</i>: no progress is shown</li> <li><i>log</i>: progress information is shown</li> <li><i>time</i>: progress information and some time profiling information is shown</li> <li><i>profile</i>: progress information and limited time/memory profiling information are shown</li>
</ul> 
 <dl> 
<dt><b>runner=</b><i>parallel|parallel&lt;n&gt;|parallel-all|sequential|classic|partest</i></dt> 

</dl>
<p>Selects the threading implementation. The options are currently:</p>

<ul> <li><i>parallel</i>: uses multithreaded implementation for large tables, with default parallelism, which is the smaller of 6 and the number of available processors</li> <li><i>parallel&lt;n&gt;</i>: uses multithreaded implementation for large tables, with parallelism given by the supplied value <i>&lt;n&gt;</i></li> <li><i>parallel-all</i>: uses multithreaded implementation for large tables, with a parallelism given by the number of available processors</li> <li><i>sequential</i>: uses multithreaded implementation but with only a single thread</li> <li><i>classic</i>: uses legacy sequential implementation</li> <li><i>partest</i>: uses multithreaded implementation even when tables are small</li>
</ul>
<p><br/> The <i>parallel*</i> options should normally run faster than <i>sequential</i> or <i>classic</i> (which are provided mainly for testing purposes), at least for large matches and where multiple processing cores are available.</p><p>The default value &quot;<i>parallel</i>&quot; is currently limited to a parallelism of 6 since larger values yield diminishing returns given that some parts of the matching algorithms run sequentially (Amdahl's Law), and using too many threads can sometimes end up doing more work or impacting on other operations on the same machine. But you can experiment with other concurrencies, e.g. &quot;<i>parallel16</i>&quot; to run on 16 cores (if available) or &quot;<i>parallel-all</i>&quot; to run on all available cores.</p>
<p>The value of this parameter should make no difference to the matching results. If you notice any discrepancies <b>please report them</b>.</p>
 <h2>SEE ALSO</h2>
<p><b>stilts</b>(1)</p>
<p>If the package stilts-doc is installed, the full documentation <b>SUN/256</b> is available in HTML format: <br/> file:///usr/share/doc/stilts/sun256/index.html</p> <h2>VERSION</h2>
<p>STILTS version 3.5.4-debian</p>
<p>This is the Debian version of Stilts, which lack the support of some file formats and network protocols. For differences see <br/> file:///usr/share/doc/stilts/README.Debian</p> <h2>AUTHOR</h2>
<p>Mark Taylor (Bristol University)</p>
