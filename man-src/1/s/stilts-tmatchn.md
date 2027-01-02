---
title: "stilts-tmatchn(1)"
name: "stilts-tmatchn"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-tmatchn/"
description: "stilts-tmatchn – Crossmatches multiple tables using flexible criteria"
---

<p>stilts-tmatchn – Crossmatches multiple tables using flexible criteria</p> <h2>SYNOPSIS</h2>
<pre><code>stilts tmatchn [nin=&lt;count&gt;] [ifmtN=&lt;in-format&gt;] [inN=&lt;tableN&gt;] [icmdN=&lt;cmds&gt;] [ocmd=&lt;cmds&gt;] [omode=out|meta|stats|count|checksum|cgi|discard|topcat|samp|tosql|gui] [out=&lt;out-table&gt;] [ofmt=&lt;out-format&gt;] [multimode=pairs|group] [iref=&lt;table-index&gt;] [matcher=&lt;matcher-name&gt;] [params=&lt;match-params&gt;] [tuning=&lt;tuning-params&gt;] [valuesN=&lt;expr-list&gt;] [joinN=default|match|nomatch|always] [fixcols=none|dups|all] [suffixN=&lt;label&gt;] [progress=none|log|time|profile] [runner=parallel|parallel&lt;n&gt;|parallel-all|sequential|classic|partest]</code></pre><h2>DESCRIPTION</h2>
<p><i>tmatchn</i> performs efficient and flexible crossmatching between multiple tables. It can match rows on the basis of their relative position in the sky, or alternatively using many other criteria such as separation in in some isotropic or anisotropic Cartesian space, identity of a key value, or some combination of these; the full range of match criteria is dicussed in SUN/256.</p>

<p>Since the match criteria define what counts as a match between two objects, it is not immediately obvious what is meant by a multi-table match. In fact the command can work in one of two distinct modes, controlled by the <i>multimode</i> parameter. In <i>pairs</i> mode, one table (by default the first input table) is designated the reference table, and pair matches between each of the other tables and that one are identified. In <i>group</i> mode groups of objects from all the input tables are identified, as discussed in SUN/256. Currently, in both cases an output matched row cannot contain more than one object from each input table. Options for output of multiple rows per input table per match may be forthcoming in future releases if there is demand.</p>

<p><i>tmatchn</i> is intended for use with more than two input tables - see <i>tmatch1</i> and <i>tmatch2</i> for 1- and 2-table crossmatching respectively.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>nin=</b><i>&lt;count&gt;</i></dt> 

</dl>
<p>The number of input tables for this task. For each of the input tables N there will be associated parameters <i>ifmtN</i>, <i>inN</i> and <i>icmdN</i>.</p> <dl> 
<dt><b>ifmtN=</b><i>&lt;in-format&gt;</i></dt> 

</dl>
<p>Specifies the format of input table #N as specified by parameter <i>inN</i>. The known formats are listed in SUN/256. This flag can be used if you know what format your table is in. If it has the special value <i>(auto)</i> (the default), then an attempt will be made to detect the format of the table automatically. This cannot always be done correctly however, in which case the program will exit with an error explaining which formats were attempted. This parameter is ignored for scheme-specified tables.</p> <dl> 
<dt><b>inN=</b><i>&lt;tableN&gt;</i></dt> 

</dl>
<p>The location of input table #N. This may take one of the following forms:</p>

<ul> <li>A filename.</li> <li>A URL.</li> <li>The special value &quot;<i>-</i>&quot;, meaning standard input. In this case the input format must be given explicitly using the <i>ifmtN</i> parameter. Note that not all formats can be streamed in this way.</li> <li>A scheme specification of the form <i>:&lt;scheme-name&gt;:&lt;scheme-args&gt;</i>.</li> <li>A system command line with either a &quot;<i>&lt;</i>&quot; character at the start, or a &quot;<i>|</i>&quot; character at the end (&quot;<i>&lt;syscmd</i>&quot; or &quot;<i>syscmd|</i>&quot;). This executes the given pipeline and reads from its standard output. This will probably only work on unix-like systems.</li>
</ul>
<p><br/> In any case, compressed data in one of the supported compression formats (gzip, Unix compress or bzip2) will be decompressed transparently.</p> <dl> 
<dt><b>icmdN=</b><i>&lt;cmds&gt;</i></dt> 

</dl>
<p>Specifies processing to be performed on input table #N as specified by parameter <i>inN</i>, before any other processing has taken place. The value of this parameter is one or more of the filter commands described in SUN/256. If more than one is given, they must be separated by semicolon characters (&quot;;&quot;). This parameter can be repeated multiple times on the same command line to build up a list of processing steps. The sequence of commands given in this way defines the processing pipeline which is performed on the table.</p><p>Commands may alternatively be supplied in an external file, by using the indirection character '<i>@</i>'. Thus a value of &quot;<i>@filename</i>&quot; causes the file <i>filename</i> to be read for a list of filter commands to execute. The commands in the file may be separated by newline characters and/or semicolons, and lines which are blank or which start with a '<i>#</i>' character are ignored. A backslash character '<i>\fR' at the end of a line joins it with the following line.</i></p>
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
<dt><b>multimode=</b><i>pairs|group</i></dt> 

</dl>
<p>Defines what is meant by a multi-table match. There are two possibilities:</p>

<ul> <li><i>pairs</i>: Each output row corresponds to a single row of the reference table (see parameter <i>iref</i>) and contains entries from other tables which are pair matches to that. If a reference table row matches multiple rows from one of the other tables, only the best one is included.</li> <li><i>group</i>: Each output row corresponds to a group of entries from the input tables which are mutually linked by pair matches between them. This means that although you can get from any entry to any other entry via one or more pair matches, there is no guarantee that any entry is a pair match with any other entry. No table has privileged status in this case. If there are multiple entries from a given table in the match group, an arbitrary one is chosen for inclusion (there is no unique way to select the best). See SUN/256 for more discussion.</li>
</ul>
<p><br/> Note that which rows actually appear in the output is also influenced by the <i>joinN</i> parameter.</p> <dl> 
<dt><b>iref=</b><i>&lt;table-index&gt;</i></dt> 

</dl>
<p>If <i>multimode</i>=<i>pairs</i> this parameter gives the index of the table in the input table list which is to serve as the reference table (the one which must be matched by other tables). Ignored in other modes.</p><p>Row ordering in the output table is usually tidiest if the default setting of 1 is used (i.e. if the first input table is used as the reference table).</p>
 <dl> 
<dt><b>matcher=</b><i>&lt;matcher-name&gt;</i></dt> 

</dl>
<p>Defines the nature of the matching that will be performed. Depending on the name supplied, this may be positional matching using celestial or Cartesian coordinates, exact matching on the value of a string column, or other things. A list and explanation of the available matching algorithms is given in SUN/256. The value supplied for this parameter determines the meanings of the values required by the <i>params</i>, <i>values*</i> and <i>tuning</i> parameter(s).</p> <dl> 
<dt><b>params=</b><i>&lt;match-params&gt;</i></dt> 

</dl>
<p>Determines the parameters of this match. This is typically one or more tolerances such as error radii. It may contain zero or more values; the values that are required depend on the match type selected by the <i>matcher</i> parameter. If it contains multiple values, they must be separated by spaces; values which contain a space can be 'quoted' or &quot;quoted&quot;.</p> <dl> 
<dt><b>tuning=</b><i>&lt;tuning-params&gt;</i></dt> 

</dl>
<p>Tuning values for the matching process, if appropriate. It may contain zero or more values; the values that are permitted depend on the match type selected by the <i>matcher</i> parameter. If it contains multiple values, they must be separated by spaces; values which contain a space can be 'quoted' or &quot;quoted&quot;. If this optional parameter is not supplied, sensible defaults will be chosen.</p> <dl> 
<dt><b>valuesN=</b><i>&lt;expr-list&gt;</i></dt> 

</dl>
<p>Defines the values from table N which are used to determine whether a match has occurred. These will typically be coordinate values such as RA and Dec and perhaps some per-row error values as well, though exactly what values are required is determined by the kind of match as determined by <i>matcher</i>. Depending on the kind of match, the number and type of the values required will be different. Multiple values should be separated by whitespace; if whitespace occurs within a single value it must be 'quoted' or &quot;quoted&quot;. Elements of the expression list are commonly just column names, but may be algebraic expressions calculated from zero or more columns as explained in SUN/256.</p> <dl> 
<dt><b>joinN=</b><i>default|match|nomatch|always</i></dt> 

</dl>
<p>Determines which rows from input table N are included in the output table. The matching algorithm determines which of the rows in each of the input tables correspond to which rows in the other input tables, and this parameter determines what to do with that information.</p><p>The default behaviour is that a row will appear in the output table if it represents a match of rows from two or more of the input tables. This can be altered on a per-input-table basis however by choosing one of the non-default options below:</p> 
<ul> <li><i>match</i>: Rows are included only if they contain an entry from input table N.</li> <li><i>nomatch</i>: Rows are included only if they do not contain an entry from input table N.</li> <li><i>always</i>: Rows are included if they contain an entry from input table N (overrides any match and nomatch settings of other tables).</li> <li><i>default</i>: Input table N has no special effect on whether rows are included.</li>
</ul> 
 <dl> 
<dt><b>fixcols=</b><i>none|dups|all</i></dt> 

</dl>
<p>Determines how input columns are renamed before use in the output table. The choices are:</p>

<ul> <li><i>none</i>: columns are not renamed</li> <li><i>dups</i>: columns which would otherwise have duplicate names in the output will be renamed to indicate which table they came from</li> <li><i>all</i>: all columns will be renamed to indicate which table they came from</li>
</ul>
<p><br/> If columns are renamed, the new ones are determined by <i>suffix*</i> parameters.</p> <dl> 
<dt><b>suffixN=</b><i>&lt;label&gt;</i></dt> 

</dl>
<p>If the <i>fixcols</i> parameter is set so that input columns are renamed for insertion into the output table, this parameter determines how the renaming is done. It gives a suffix which is appended to all renamed columns from table N.</p> <dl> 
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
