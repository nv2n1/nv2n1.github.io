---
title: "stilts-tmultin(1)"
name: "stilts-tmultin"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-tmultin/"
description: "stilts-tmultin – Writes multiple processed tables to single container file"
---

<p>stilts-tmultin – Writes multiple processed tables to single container file</p> <h2>SYNOPSIS</h2>
<pre><code>stilts tmultin [nin=&lt;count&gt;] [ifmtN=&lt;in-format&gt;] [inN=&lt;tableN&gt;] [icmdN=&lt;cmds&gt;] [out=&lt;out-file&gt;] [ofmt=&lt;out-format&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><i>tmultin</i> takes multiple input tables and writes them to a single output container file. The container file must be of some format which can contain more than one table, for instance a FITS file (which can contain multiple extensions) or a VOTable document (which can contain multiple TABLE elements). Individual filtering may be performed on the tables prior to writing them, and their formats may be specified individually. If you want to apply the same pre-processing to all the input tables, you may find the <i>tmulti</i> command more convenient.</p>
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
<dt><b>out=</b><i>&lt;out-file&gt;</i></dt> 

</dl>
<p>The location of the output file. This is usually a filename to write to. If it is equal to the special value &quot;-&quot; the output will be written to standard output.</p> <dl> 
<dt><b>ofmt=</b><i>&lt;out-format&gt;</i></dt> 

</dl>
<p>Specifies the format in which the output tables will be written (one of the ones in SUN/256 - matching is case-insensitive and you can use just the first few letters). If it has the special value &quot;<i>(auto)</i>&quot; (the default), then the output filename will be examined to try to guess what sort of file is required usually by looking at the extension. If it's not obvious from the filename what output format is intended, an error will result.</p><p>Not all output formats are capable of writing multiple tables; if you choose one that is not, an error will result.</p>
 <h2>SEE ALSO</h2>
<p><b>stilts</b>(1)</p>
<p>If the package stilts-doc is installed, the full documentation <b>SUN/256</b> is available in HTML format: <br/> file:///usr/share/doc/stilts/sun256/index.html</p> <h2>VERSION</h2>
<p>STILTS version 3.5.4-debian</p>
<p>This is the Debian version of Stilts, which lack the support of some file formats and network protocols. For differences see <br/> file:///usr/share/doc/stilts/README.Debian</p> <h2>AUTHOR</h2>
<p>Mark Taylor (Bristol University)</p>
