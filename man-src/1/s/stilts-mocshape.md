---
title: "stilts-mocshape(1)"
name: "stilts-mocshape"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-mocshape/"
description: "stilts-mocshape – Generates Multi-Order Coverage maps from shape values"
---

<p>stilts-mocshape – Generates Multi-Order Coverage maps from shape values</p> <h2>SYNOPSIS</h2>
<pre><code>stilts mocshape [ifmt=&lt;in-format&gt;] [istream=true|false] [in=&lt;table&gt;] [icmd=&lt;cmds&gt;] [order=0..29] [coords=&lt;expr&gt;] [shape=point|circle|polygon|moc-ascii|uniq|stc-s] [mocfmt=ascii|fits|json|raw|summary|cds_ascii|cds_json|cds_fits] [mocimpl=auto|cds|bits|lists] [out=&lt;out-file&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><i>mocshape</i> takes a list of sky positions or shapes from an input table and generates a Multi-Order Coverage map (MOC) that describes the union of their coverage on the sky.</p>

<p>It does a similar job to the older <i>pixfoot</i> command, but it can cope with input shapes that are more general than just points or circles; it also understands polygons, STC-S strings and other MOC or UNIQ specifications. It is also implemented using some different and more flexible code. It offers more output options for the calculated MOC via the <i>mocfmt</i> parameter, and a choice of MOC construction implementations via the <i>mocimpl</i> parameter. In most cases you can ignore this flexibility, but performance characteristics may be different for the different choices, and it may be worthwhile to experiment when working with very large tables.</p>

<p>See also the Coverage class for MOC-related functions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>ifmt=</b><i>&lt;in-format&gt;</i></dt> 

</dl>
<p>Specifies the format of the input table as specified by parameter <i>in</i>. The known formats are listed in SUN/256. This flag can be used if you know what format your table is in. If it has the special value <i>(auto)</i> (the default), then an attempt will be made to detect the format of the table automatically. This cannot always be done correctly however, in which case the program will exit with an error explaining which formats were attempted. This parameter is ignored for scheme-specified tables.</p> <dl> 
<dt><b>istream=</b><i>true|false</i></dt> 

</dl>
<p>If set true, the input table specified by the <i>in</i> parameter will be read as a stream. It is necessary to give the <i>ifmt</i> parameter in this case. Depending on the required operations and processing mode, this may cause the read to fail (sometimes it is necessary to read the table more than once). It is not normally necessary to set this flag; in most cases the data will be streamed automatically if that is the best thing to do. However it can sometimes result in less resource usage when processing large files in certain formats (such as VOTable). This parameter is ignored for scheme-specified tables.</p> <dl> 
<dt><b>in=</b><i>&lt;table&gt;</i></dt> 

</dl>
<p>The location of the input table. This may take one of the following forms:</p>

<ul> <li>A filename.</li> <li>A URL.</li> <li>The special value &quot;<i>-</i>&quot;, meaning standard input. In this case the input format must be given explicitly using the <i>ifmt</i> parameter. Note that not all formats can be streamed in this way.</li> <li>A scheme specification of the form <i>:&lt;scheme-name&gt;:&lt;scheme-args&gt;</i>.</li> <li>A system command line with either a &quot;<i>&lt;</i>&quot; character at the start, or a &quot;<i>|</i>&quot; character at the end (&quot;<i>&lt;syscmd</i>&quot; or &quot;<i>syscmd|</i>&quot;). This executes the given pipeline and reads from its standard output. This will probably only work on unix-like systems.</li>
</ul>
<p><br/> In any case, compressed data in one of the supported compression formats (gzip, Unix compress or bzip2) will be decompressed transparently.</p> <dl> 
<dt><b>icmd=</b><i>&lt;cmds&gt;</i></dt> 

</dl>
<p>Specifies processing to be performed on the input table as specified by parameter <i>in</i>, before any other processing has taken place. The value of this parameter is one or more of the filter commands described in SUN/256. If more than one is given, they must be separated by semicolon characters (&quot;;&quot;). This parameter can be repeated multiple times on the same command line to build up a list of processing steps. The sequence of commands given in this way defines the processing pipeline which is performed on the table.</p><p>Commands may alternatively be supplied in an external file, by using the indirection character '<i>@</i>'. Thus a value of &quot;<i>@filename</i>&quot; causes the file <i>filename</i> to be read for a list of filter commands to execute. The commands in the file may be separated by newline characters and/or semicolons, and lines which are blank or which start with a '<i>#</i>' character are ignored. A backslash character '<i>\fR' at the end of a line joins it with the following line.</i></p>
 <dl> 
<dt><b>order=</b><i>0..29</i></dt> 

</dl>
<p>Maximum HEALPix order for the MOC. This defines the maximum resolution of the output coverage map. The angular resolution corresponding to order k is approximately 180/sqrt(3.Pi)/2^k degrees (3520*2^-k arcmin). Permitted values are 0..29 inclusive. The default value is 10, which corresponds to about 3 arcmin.</p> <dl> 
<dt><b>coords=</b><i>&lt;expr&gt;</i></dt> 

</dl>
<p>Name of the column or an array expression giving the coordinates of the shape in each row to add to the MOC. The type and semantics of this value (the type of shape represented) are defined by the <i>shape</i> parameter.</p> <dl> 
<dt><b>shape=</b><i>point|circle|polygon|moc-ascii|uniq|stc-s</i></dt> 

</dl>
<p>Defines the interpretation of the <i>coords</i> parameter, i.e. the type of shape defined by the supplied coordinates.</p><p>The options are:</p> 
<ul> <li><i>point</i>: 2-element array (<i>ra</i>,<i>dec</i>)</li> <li><i>circle</i>: 3-element array (<i>ra</i>, <i>dec</i>, <i>r</i>)</li> <li><i>polygon</i>: 2n-element array (<i>ra1</i>,<i>dec1</i>, <i>ra2</i>,<i>dec2</i>,...); a <i>NaN</i>,<i>NaN</i> pair can be used to delimit distinct polygons.</li> <li><i>moc-ascii</i>: Region description using ASCII MOC syntax; see MOC 2.0 sec 4.3.2. Note there are currently a few issues with MOC plotting, especially for large pixels.</li> <li><i>uniq</i>: Region description representing a single HEALPix cell as defined by an UNIQ value, see MOC 2.0 sec 4.3.1.</li> <li><i>stc-s</i>: Region description using STC-S syntax; see TAP 1.0, section 6. Note there are some restrictions: <i>&lt;frame&gt;</i>, <i>&lt;refpos&gt;</i> and <i>&lt;flavor&gt;</i> metadata are ignored, polygon winding direction is ignored (small polygons are assumed) and the <i>INTERSECTION</i> and <i>NOT</i> constructions are not supported. The non-standard <i>MOC</i> construction is supported.</li>
</ul>
<p><br/> If a blank value is supplied (the default) an attempt will be made to guess the shape type given the supplied coordinate column; if no good guess can be made, an error will result.</p> <dl> 
<dt><b>mocfmt=</b><i>ascii|fits|json|raw|summary|cds_ascii|cds_json|cds_fits</i></dt> 

</dl>
<p>Determines the output format for the MOC file.</p> <dl> 
<dt><b>mocimpl=</b><i>auto|cds|bits|lists</i></dt> 

</dl>
<p>Controls how the MOC is built. You can generally leave this alone, but if you find performance is slow, or you are running out of memory, it may be worth experimenting with the options.</p>

<ul> <li><i>auto</i>: Chooses implementation based on order</li> <li><i>cds</i>: Uses CDS SMoc class</li> <li><i>bits</i>: Uses BitSets</li> <li><i>lists</i>: Uses BitSets and lists</li>
</ul> 
 <dl> 
<dt><b>out=</b><i>&lt;out-file&gt;</i></dt> 

</dl>
<p>The location of the output file. This is usually a filename to write to. If it is equal to the special value &quot;-&quot; the output will be written to standard output.</p> <h2>SEE ALSO</h2>
<p><b>stilts</b>(1)</p>
<p>If the package stilts-doc is installed, the full documentation <b>SUN/256</b> is available in HTML format: <br/> file:///usr/share/doc/stilts/sun256/index.html</p> <h2>VERSION</h2>
<p>STILTS version 3.5.4-debian</p>
<p>This is the Debian version of Stilts, which lack the support of some file formats and network protocols. For differences see <br/> file:///usr/share/doc/stilts/README.Debian</p> <h2>AUTHOR</h2>
<p>Mark Taylor (Bristol University)</p>
