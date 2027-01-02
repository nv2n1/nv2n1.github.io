---
title: "stilts-tcat(1)"
name: "stilts-tcat"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-tcat/"
description: "stilts-tcat – Concatenates multiple similar tables"
---

<p>stilts-tcat – Concatenates multiple similar tables</p> <h2>SYNOPSIS</h2>
<pre><code>stilts tcat [in=&lt;table&gt; [&lt;table&gt; ...]] [ifmt=&lt;in-format&gt;] [multi=true|false] [istream=true|false] [icmd=&lt;cmds&gt;] [ocmd=&lt;cmds&gt;] [omode=out|meta|stats|count|checksum|cgi|discard|topcat|samp|tosql|gui] [out=&lt;out-table&gt;] [ofmt=&lt;out-format&gt;] [seqcol=&lt;colname&gt;] [loccol=&lt;colname&gt;] [uloccol=&lt;colname&gt;] [lazy=true|false] [countrows=true|false]</code></pre><h2>DESCRIPTION</h2>
<p><i>tcat</i> is a tool for concatenating any number of similar tables one after the other. The tables must be of similar form to each other (same number and types of columns). Preprocessing of the tables may be done using the <i>icmd</i> parameter, which will operate in the same way on all the input tables. Table parameters of the output table will be taken from the first of the input tables.</p>

<p>Subject to some constraints on the details of the input and output formats and processing, <i>tcat</i> is capable of joining an unlimited number of tables together to produce an output table of unlimited length, without large memory requirements. If there are very many input files, it may be necessary to set the <i>lazy</i> parameter so that they are not all kept open at once.</p>

<p>If you have heterogeneous tables, in different formats or requiring different preprocessing steps from each other before they can be concatenated, use <i>tcatn</i> instead.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>in=</b><i>&lt;table&gt; [&lt;table&gt; ...]</i></dt> 

</dl>
<p>Locations of the input tables. Either specify the parameter multiple times, or supply the input tables as a space-separated list within a single use.</p><p>The following table location forms are allowed:</p> 
<ul> <li>A filename.</li> <li>A URL.</li> <li>The special value &quot;<i>-</i>&quot;, meaning standard input. In this case the input format must be given explicitly using the <i>ifmt</i> parameter. Note that not all formats can be streamed in this way.</li> <li>A scheme specification of the form <i>:&lt;scheme-name&gt;:&lt;scheme-args&gt;</i>.</li> <li>A system command line with either a &quot;<i>&lt;</i>&quot; character at the start, or a &quot;<i>|</i>&quot; character at the end (&quot;<i>&lt;syscmd</i>&quot; or &quot;<i>syscmd|</i>&quot;). This executes the given pipeline and reads from its standard output. This will probably only work on unix-like systems.</li>
</ul>
<p><br/> Compression in any of the supported compression formats (Unix compress, gzip or bzip2) is expanded automatically.</p><p>A list of input table locations may be given in an external file by using the indirction character '@'. Thus &quot;<i>in=@filename</i>&quot; causes the file <i>filename</i> to be read for a list of input table locations. The locations in the file should each be on a separate line.</p>
 <dl> 
<dt><b>ifmt=</b><i>&lt;in-format&gt;</i></dt> 

</dl>
<p>Specifies the format of the input table as specified by parameter <i>in</i>. The known formats are listed in SUN/256. This flag can be used if you know what format your table is in. If it has the special value <i>(auto)</i> (the default), then an attempt will be made to detect the format of the table automatically. This cannot always be done correctly however, in which case the program will exit with an error explaining which formats were attempted. This parameter is ignored for scheme-specified tables.</p><p>The same format parameter applies to all the tables specified by <i>in</i>.</p>
 <dl> 
<dt><b>multi=</b><i>true|false</i></dt> 

</dl>
<p>Determines whether all tables, or just the first one, from input table files will be used. If set <i>false</i>, then just the first table from each file named by <i>in</i> will be used. If <i>true</i>, then all tables present in those input files will be used. This only has an effect for file formats which are capable of containing more than one table, which effectively means FITS and VOTable and their variants.</p> <dl> 
<dt><b>istream=</b><i>true|false</i></dt> 

</dl>
<p>If set true, the input table specified by the <i>in</i> parameter will be read as a stream. It is necessary to give the <i>ifmt</i> parameter in this case. Depending on the required operations and processing mode, this may cause the read to fail (sometimes it is necessary to read the table more than once). It is not normally necessary to set this flag; in most cases the data will be streamed automatically if that is the best thing to do. However it can sometimes result in less resource usage when processing large files in certain formats (such as VOTable). This parameter is ignored for scheme-specified tables.</p><p>The same streaming flag applies to all the tables specified by <i>in</i>.</p>
 <dl> 
<dt><b>icmd=</b><i>&lt;cmds&gt;</i></dt> 

</dl>
<p>Specifies processing to be performed on each input table as specified by parameter <i>in</i>, before any other processing has taken place. The value of this parameter is one or more of the filter commands described in SUN/256. If more than one is given, they must be separated by semicolon characters (&quot;;&quot;). This parameter can be repeated multiple times on the same command line to build up a list of processing steps. The sequence of commands given in this way defines the processing pipeline which is performed on the table.</p><p>Commands may alternatively be supplied in an external file, by using the indirection character '<i>@</i>'. Thus a value of &quot;<i>@filename</i>&quot; causes the file <i>filename</i> to be read for a list of filter commands to execute. The commands in the file may be separated by newline characters and/or semicolons, and lines which are blank or which start with a '<i>#</i>' character are ignored. A backslash character '<i>\fR' at the end of a line joins it with the following line.</i></p>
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
<dt><b>seqcol=</b><i>&lt;colname&gt;</i></dt> 

</dl>
<p>Name of a column to be added to the output table which will contain the sequence number of the input table from which each row originated. This column will contain 1 for the rows from the first concatenated table, 2 for the second, and so on.</p> <dl> 
<dt><b>loccol=</b><i>&lt;colname&gt;</i></dt> 

</dl>
<p>Name of a column to be added to the output table which will contain the location (as specified in the input parameter(s)) of the input table from which each row originated.</p> <dl> 
<dt><b>uloccol=</b><i>&lt;colname&gt;</i></dt> 

</dl>
<p>Name of a column to be added to the output table which will contain the unique part of the location (as specified in the input parameter(s)) of the input table from which each row originated. If not null, parameters will also be added to the output table giving the pre- and post-fix string common to all the locations. For example, if the input tables are &quot;/data/cat_a1.fits&quot; and &quot;/data/cat_b2.fits&quot; then the output table will contain a new column &lt;colname&gt; which takes the value &quot;a1&quot; for rows from the first table and &quot;b2&quot; for rows from the second, and new parameters &quot;&lt;colname&gt;_prefix&quot; and &quot;&lt;colname&gt;_postfix&quot; with the values &quot;/data/cat_&quot; and &quot;.fits&quot; respectively.</p> <dl> 
<dt><b>lazy=</b><i>true|false</i></dt> 

</dl>
<p>Whether to perform table resolution lazily. If true, each table is only accessed when the time comes to add its rows to the output; if false, then all the tables are accessed up front. This is mostly a tuning parameter, and on the whole it doesn't matter much how it is set, but for joining an enormous number of tables setting it true may avoid running out of resources.</p> <dl> 
<dt><b>countrows=</b><i>true|false</i></dt> 

</dl>
<p>Whether to count the rows in the table before starting the output. This is essentially a tuning parameter - if writing to an output format which requires the number of rows up front (such as normal FITS) it may result in skipping the number of passes through the input files required for processing. Unless you have a good understanding of the internals of the software, your best bet for working out whether to set this true or false is to try it both ways</p> <h2>SEE ALSO</h2>
<p><b>stilts</b>(1)</p>
<p>If the package stilts-doc is installed, the full documentation <b>SUN/256</b> is available in HTML format: <br/> file:///usr/share/doc/stilts/sun256/index.html</p> <h2>VERSION</h2>
<p>STILTS version 3.5.4-debian</p>
<p>This is the Debian version of Stilts, which lack the support of some file formats and network protocols. For differences see <br/> file:///usr/share/doc/stilts/README.Debian</p> <h2>AUTHOR</h2>
<p>Mark Taylor (Bristol University)</p>
