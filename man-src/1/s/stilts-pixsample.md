---
title: "stilts-pixsample(1)"
name: "stilts-pixsample"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-pixsample/"
description: "stilts-pixsample – Samples from a HEALPix pixel data file"
---

<p>stilts-pixsample – Samples from a HEALPix pixel data file</p> <h2>SYNOPSIS</h2>
<pre><code>stilts pixsample [in=&lt;table&gt;] [ifmt=&lt;in-format&gt;] [icmd=&lt;cmds&gt;] [pixdata=&lt;pix-table&gt;] [pfmt=&lt;in-format&gt;] [pcmd=&lt;cmds&gt;] [ocmd=&lt;cmds&gt;] [omode=out|meta|stats|count|checksum|cgi|discard|topcat|samp|tosql|gui] [out=&lt;out-table&gt;] [ofmt=&lt;out-format&gt;] [pixorder=nested|ring|(auto)] [stat=point|mean] [lon=&lt;expr&gt;] [lat=&lt;expr&gt;] [insys=icrs|fk5|fk4|galactic|supergalactic|ecliptic] [pixsys=icrs|fk5|fk4|galactic|supergalactic|ecliptic] [radius=&lt;expr&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><i>pixsample</i> samples data at the sky position represented by each row from an all-sky map contained in a HEALPix-format pixel data file. Such files are actually tables (usually in FITS format) in which the row number corresponds to a HEALPix pixel index, and the pixel values are cell contents; one or more columns may be present containing values for one or more all-sky maps. The result of this command is to add a column to the input table representing the pixel data at the position of each input row for each of the data columns in the HEALPix table.</p>

<p>This command does not attempt to convert between coordinate systems except as instructed, so it is important to know what coordinate system the HEALPix file is in, and ensure that the coordinates supplied from the input table match this. You may need to examine the documentation or headers of the HEALPix file in question to find out. See the Examples section for some examples.</p>

<p>There is a choice of how the sampling is done; the simplest way is just to use the value of the pixel covering the indicated position. An alternative is to average over a disc of given radius (perhaps a function of the input row). Other options (e.g. max/min) could easily be added.</p>

<p>Although HEALPix is not a common format for storing image data in general, it is used for storing a number of important all-sky data sets such as the WMAP results and Schlegel dust maps. The NASA LAMBDA (Legacy Archive for Microwave Background Data Analysis) archive has a number of maps in a suitable format, including foreground data like predicted reddening as well as CMB maps.</p>

<p>Note at present this command only supports all-sky, not partial, HEALPix maps. Partial map support may be added at some point in the future if there is demand.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>in=</b><i>&lt;table&gt;</i></dt> 

</dl>
<p>The location of the input table. This may take one of the following forms:</p>

<ul> <li>A filename.</li> <li>A URL.</li> <li>The special value &quot;<i>-</i>&quot;, meaning standard input. In this case the input format must be given explicitly using the <i>ifmt</i> parameter. Note that not all formats can be streamed in this way.</li> <li>A scheme specification of the form <i>:&lt;scheme-name&gt;:&lt;scheme-args&gt;</i>.</li> <li>A system command line with either a &quot;<i>&lt;</i>&quot; character at the start, or a &quot;<i>|</i>&quot; character at the end (&quot;<i>&lt;syscmd</i>&quot; or &quot;<i>syscmd|</i>&quot;). This executes the given pipeline and reads from its standard output. This will probably only work on unix-like systems.</li>
</ul>
<p><br/> In any case, compressed data in one of the supported compression formats (gzip, Unix compress or bzip2) will be decompressed transparently.</p> <dl> 
<dt><b>ifmt=</b><i>&lt;in-format&gt;</i></dt> 

</dl>
<p>Specifies the format of the input table as specified by parameter <i>in</i>. The known formats are listed in SUN/256. This flag can be used if you know what format your table is in. If it has the special value <i>(auto)</i> (the default), then an attempt will be made to detect the format of the table automatically. This cannot always be done correctly however, in which case the program will exit with an error explaining which formats were attempted. This parameter is ignored for scheme-specified tables.</p> <dl> 
<dt><b>icmd=</b><i>&lt;cmds&gt;</i></dt> 

</dl>
<p>Specifies processing to be performed on the input table as specified by parameter <i>in</i>, before any other processing has taken place. The value of this parameter is one or more of the filter commands described in SUN/256. If more than one is given, they must be separated by semicolon characters (&quot;;&quot;). This parameter can be repeated multiple times on the same command line to build up a list of processing steps. The sequence of commands given in this way defines the processing pipeline which is performed on the table.</p><p>Commands may alternatively be supplied in an external file, by using the indirection character '<i>@</i>'. Thus a value of &quot;<i>@filename</i>&quot; causes the file <i>filename</i> to be read for a list of filter commands to execute. The commands in the file may be separated by newline characters and/or semicolons, and lines which are blank or which start with a '<i>#</i>' character are ignored. A backslash character '<i>\fR' at the end of a line joins it with the following line.</i></p>
 <dl> 
<dt><b>pixdata=</b><i>&lt;pix-table&gt;</i></dt> 

</dl>
<p>The location of the table containing the pixel data. The data must be in the form of a HEALPix table, with one pixel per row in HEALPix order. These files are typically, but not necessarily, FITS tables. A filename or URL may be used, but a local file will be more efficient.</p><p>Some HEALPix format FITS tables seem to have rows which contain 1024-element arrays of pixels instead of single pixel values. This (rather perverse?) format is not currently supported here, but if there is demand support could be added.</p>
 <dl> 
<dt><b>pfmt=</b><i>&lt;in-format&gt;</i></dt> 

</dl>
<p>File format for the HEALPix pixel data table. This is usually, but not necessarily, FITS.</p> <dl> 
<dt><b>pcmd=</b><i>&lt;cmds&gt;</i></dt> 

</dl>
<p>Specifies processing to be performed on pixel data table as specified by parameter <i>pixdata</i>, before any other processing has taken place. The value of this parameter is one or more of the filter commands described in SUN/256. If more than one is given, they must be separated by semicolon characters (&quot;;&quot;). This parameter can be repeated multiple times on the same command line to build up a list of processing steps. The sequence of commands given in this way defines the processing pipeline which is performed on the table.</p><p>Commands may alternatively be supplied in an external file, by using the indirection character '<i>@</i>'. Thus a value of &quot;<i>@filename</i>&quot; causes the file <i>filename</i> to be read for a list of filter commands to execute. The commands in the file may be separated by newline characters and/or semicolons, and lines which are blank or which start with a '<i>#</i>' character are ignored. A backslash character '<i>\fR' at the end of a line joins it with the following line.</i></p>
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
<dt><b>pixorder=</b><i>nested|ring|(auto)</i></dt> 

</dl>
<p>Selects the pixel ordering scheme used by the pixel data file. There are two different ways of ordering pixels in a HEALPix file, &quot;ring&quot; and &quot;nested&quot;, and the sampler needs to know which one is in use. If you know which is in use, choose the appropriate value for this parameter; if <i>(auto)</i> is used it will attempt to work it out from headers in the file (the ORDERING header). If no reliable ordering scheme can be determined, the command will fail with an error.</p> <dl> 
<dt><b>stat=</b><i>point|mean</i></dt> 

</dl>
<p>Determines how the pixel values will be sampled to generate an output value. The options are:</p>

<ul> <li><i>point</i>: Uses the value at the pixel covering the supplied position. In this case the <i>radius</i> parameter is not used.</li> <li><i>mean</i>: Averages the values over all the pixels within a radius given by the <i>radius</i> parameter. This averaging is somewhat approximate; all pixels which are mostly within the radius are averaged with equal weights.</li>
</ul> 
 <dl> 
<dt><b>lon=</b><i>&lt;expr&gt;</i></dt> 

</dl>
<p>Expression which evaluates to the longitude coordinate in degrees in the input table at which positions are to be sampled from the pixel data table. This will usually be the name or ID of a column in the input table, or an expression involving one. If this coordinate does not match the coordinate system used by the pixel data table, both coordinate systems must be set using the <i>insys</i> and <i>pixsys</i> parameters.</p> <dl> 
<dt><b>lat=</b><i>&lt;expr&gt;</i></dt> 

</dl>
<p>Expression which evaluates to the latitude coordinate in degrees in the input table at which positions are to be sampled from the pixel data table. This will usually be the name or ID of a column in the input table, or an expression involving one. If this coordinate does not match the coordinate system used by the pixel data table, both coordinate systems must be set using the <i>insys</i> and <i>pixsys</i> parameters.</p> <dl> 
<dt><b>insys=</b><i>icrs|fk5|fk4|galactic|supergalactic|ecliptic</i></dt> 

</dl>
<p>Specifies the sky coordinate system in which sample positions are provided by the <i>lon</i>/<i>lat</i> parameters. If the sample positions are given in the same coordinate system as that given by the pixel data table, both the <i>insys</i> and <i>pixsys</i> parameters may be set <i>null</i>.</p><p>The available coordinate systems are:</p> 
<ul> <li><i>icrs</i>: ICRS (Right Ascension, Declination)</li> <li><i>fk5</i>: FK5 J2000.0 (Right Ascension, Declination)</li> <li><i>fk4</i>: FK4 B1950.0 (Right Ascension, Declination)</li> <li><i>galactic</i>: IAU 1958 Galactic (Longitude, Latitude)</li> <li><i>supergalactic</i>: de Vaucouleurs Supergalactic (Longitude, Latitude)</li> <li><i>ecliptic</i>: Ecliptic (Longitude, Latitude)</li>
</ul> 
 <dl> 
<dt><b>pixsys=</b><i>icrs|fk5|fk4|galactic|supergalactic|ecliptic</i></dt> 

</dl>
<p>Specifies the sky coordinate system used for the HEALPix data in the pixdata file. If the sample positions are given in the same coordinate system as that given by the pixel data table, both the <i>insys</i> and <i>pixsys</i> parameters may be set <i>null</i>.</p><p>The available coordinate systems are:</p> 
<ul> <li><i>icrs</i>: ICRS (Right Ascension, Declination)</li> <li><i>fk5</i>: FK5 J2000.0 (Right Ascension, Declination)</li> <li><i>fk4</i>: FK4 B1950.0 (Right Ascension, Declination)</li> <li><i>galactic</i>: IAU 1958 Galactic (Longitude, Latitude)</li> <li><i>supergalactic</i>: de Vaucouleurs Supergalactic (Longitude, Latitude)</li> <li><i>ecliptic</i>: Ecliptic (Longitude, Latitude)</li>
</ul> 
 <dl> 
<dt><b>radius=</b><i>&lt;expr&gt;</i></dt> 

</dl>
<p>Determines the radius in degrees over which pixels will be sampled to generate the output statistic in accordance with the value of the <i>stat</i> parameter. This will typically be a constant value, but it may be an algebraic expression based on columns from the input table.</p><p>Not used if <i>stat=point</i>.</p>
 <h2>SEE ALSO</h2>
<p><b>stilts</b>(1)</p>
<p>If the package stilts-doc is installed, the full documentation <b>SUN/256</b> is available in HTML format: <br/> file:///usr/share/doc/stilts/sun256/index.html</p> <h2>VERSION</h2>
<p>STILTS version 3.5.4-debian</p>
<p>This is the Debian version of Stilts, which lack the support of some file formats and network protocols. For differences see <br/> file:///usr/share/doc/stilts/README.Debian</p> <h2>AUTHOR</h2>
<p>Mark Taylor (Bristol University)</p>
