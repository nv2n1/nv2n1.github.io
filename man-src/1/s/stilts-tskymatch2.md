---
title: "stilts-tskymatch2(1)"
name: "stilts-tskymatch2"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-tskymatch2/"
description: "stilts-tskymatch2 – Crossmatches 2 tables on sky position"
---

<p>stilts-tskymatch2 – Crossmatches 2 tables on sky position</p> <h2>SYNOPSIS</h2>
<pre><code>stilts tskymatch2 [in1=&lt;table1&gt;] [ifmt1=&lt;in-format&gt;] [in2=&lt;table2&gt;] [ifmt2=&lt;in-format&gt;] [omode=out|meta|stats|count|checksum|cgi|discard|topcat|samp|tosql|gui] [out=&lt;out-table&gt;] [ofmt=&lt;out-format&gt;] [ra1=&lt;expr&gt;] [dec1=&lt;expr&gt;] [ra2=&lt;expr&gt;] [dec2=&lt;expr&gt;] [error=&lt;value/arcsec&gt;] [tuning=&lt;healpix-k&gt;] [join=1and2|1or2|all1|all2|1not2|2not1|1xor2] [find=all|best|best1|best2] [runner=parallel|parallel&lt;n&gt;|parallel-all|sequential|classic|partest]</code></pre><h2>DESCRIPTION</h2>
<p><i>tskymatch2</i> performs a crossmatch of two tables based on the proximity of sky positions. You specify the columns or expressions giving right ascension and declination in degrees for each input table, and a maximum permissible separation in arcseconds, and the resulting joined table is output.</p>

<p>If you omit expressions for the RA and Dec, an attempt is made to identify the columns to use using column Unified Content Descriptors (UCDs) or names. First columns bearing appropriate UCD1 or UCD1+ values (<i>POS_EQ_RA</i>, <i>POS_EQ_RA_MAIN</i>, <i>pos.eq.ra</i> or <i>pos.eq.ra;meta.main</i> and their equivalents for declination) are sought. If these cannot be found, columns named something like &quot;RA&quot; or &quot;RA2000&quot; are sought. If either is found, the column units are consulted and radian-&gt;degree conversions are performed if necessary (degrees are assumed if no unit value is given). If nothing likely can be found, then the command will fail with an error message. This search logic is intended as a convenience only; it is somewhat ad hoc and subject to change. To make sure that the correct angle values are being used, specify the <i>ra</i> and <i>dec</i> position parameters explicitly.</p>

<p><i>tskymatch2</i> is simply a cut-down version, provided for convenience, of the more general matching task <i>tmatch2</i>. If you want more match options or otherwise more configurability, you can probably find it by using <i>tmatch2</i>.</p>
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
<dt><b>ra1=</b><i>&lt;expr&gt;</i></dt> 

</dl>
<p>Right ascension in degrees for the position of each row of table 1. This may simply be a column name, or it may be an algebraic expression calculated from columns as explained in SUN/256. If left blank, an attempt is made to guess from UCDs, column names and unit annotations what expression to use.</p> <dl> 
<dt><b>dec1=</b><i>&lt;expr&gt;</i></dt> 

</dl>
<p>Declination in degrees for the position of each row of table 1. This may simply be a column name, or it may be an algebraic expression calculated from columns as explained in SUN/256. If left blank, an attempt is made to guess from UCDs, column names and unit annotations what expression to use.</p> <dl> 
<dt><b>ra2=</b><i>&lt;expr&gt;</i></dt> 

</dl>
<p>Right ascension in degrees for the position of each row of table 2. This may simply be a column name, or it may be an algebraic expression calculated from columns as explained in SUN/256. If left blank, an attempt is made to guess from UCDs, column names and unit annotations what expression to use.</p> <dl> 
<dt><b>dec2=</b><i>&lt;expr&gt;</i></dt> 

</dl>
<p>Declination in degrees for the position of each row of table 2. This may simply be a column name, or it may be an algebraic expression calculated from columns as explained in SUN/256. If left blank, an attempt is made to guess from UCDs, column names and unit annotations what expression to use.</p> <dl> 
<dt><b>error=</b><i>&lt;value/arcsec&gt;</i></dt> 

</dl>
<p>The maximum separation permitted between two objects for them to count as a match. Units are arc seconds.</p> <dl> 
<dt><b>tuning=</b><i>&lt;healpix-k&gt;</i></dt> 

</dl>
<p>Tuning parameter that controls the pixel size used when binning the rows. The legal range is from 0 (corresponding to pixel size of about 60 degrees) to 20 (about 0.2 arcsec). The value of this parameter will not affect the result but may affect the performance in terms of CPU and memory resources required. A default value will be chosen based on the size of the <i>error</i> parameter, but it may be possible to improve performance by adjusting the default value. The value used can be seen by examining the progress output. If your match is taking a long time or is failing from lack of memory it may be worth trying different values for this parameter.</p> <dl> 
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
