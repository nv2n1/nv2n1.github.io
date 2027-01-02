---
title: "stilts-votcopy(1)"
name: "stilts-votcopy"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-votcopy/"
description: "stilts-votcopy – Transforms between VOTable encodings"
---

<p>stilts-votcopy – Transforms between VOTable encodings</p> <h2>SYNOPSIS</h2>
<pre><code>stilts votcopy [in=&lt;location&gt;] [out=&lt;location&gt;] [format=TABLEDATA|BINARY|BINARY2|FITS] [version=1.0|1.1|1.2|1.3|1.4|1.5] [charset=&lt;xml-encoding&gt;] [cache=true|false] [href=true|false] [nomagic=true|false] [base=&lt;location&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The VOTable standard provides for three basic encodings of the actual data within each table: TABLEDATA, BINARY and FITS. TABLEDATA is a pure-XML encoding, which is relatively easy for humans to read and write. However, it is verbose and not very efficient for transmission and processing, for which reason the more compact BINARY format has been defined. FITS format shares the advantages of BINARY, but is more likely to be used where a VOTable is providing metadata 'decoration' for an existing FITS table. In addition, the BINARY and FITS encodings may carry their data either inline (as the base64-encoded text content of a <i>STREAM</i> element) or externally (referenced by a <i>STREAM</i> element's <i>href</i> attribute).</p>

<p>These different formats have their different advantages and disadvantages. Since, to some extent, programmers are humans too, much existing VOTable software deals in TABLEDATA format even though it may not be the most efficient way to proceed. Conversely, you might wish to examine the contents of a BINARY-encoded table without use of any software more specialised than a text editor. So there are times when it is desirable to convert from one of these encodings to another.</p>

<p><i>votcopy</i> is a tool which translates between these encodings while making a minimum of other changes to the VOTable document. The processing may result in some changes to lexical details such as whitespace in start tags, but the element structure is not modified. Unlike <i>tpipe</i> it does not impose STIL's model of what constitutes a table on the data between reading it in and writing it out, so subtleties dependent on the exact structure of the VOTable document will not be mangled. The only important changes should be the contents of <i>DATA</i> elements in the document.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>in=</b><i>&lt;location&gt;</i></dt> 

</dl>
<p>Location of the input VOTable. May be a URL, filename, or &quot;-&quot; to indicate standard input. The input table may be compressed using one of the known compression formats (Unix compress, gzip or bzip2).</p> <dl> 
<dt><b>out=</b><i>&lt;location&gt;</i></dt> 

</dl>
<p>Location of the output VOTable. May be a filename or &quot;-&quot; to indicate standard output.</p> <dl> 
<dt><b>format=</b><i>TABLEDATA|BINARY|BINARY2|FITS</i></dt> 

</dl>
<p>Determines the encoding format of the table data in the output document. If <i>null</i> is selected, then the tables will be data-less (will contain no DATA element), leaving only the document structure. Data-less tables are legal VOTable elements.</p><p>The <i>BINARY2</i> format is only available for <i>version</i>=<i>1.3</i></p>
 <dl> 
<dt><b>version=</b><i>1.0|1.1|1.2|1.3|1.4|1.5</i></dt> 

</dl>
<p>Determines the version of the VOTable standard to which the output will conform. If null (the default), the output table will have the same version as the input table.</p> <dl> 
<dt><b>charset=</b><i>&lt;xml-encoding&gt;</i></dt> 

</dl>
<p>Selects the Unicode encoding used for the output XML. The available options are dependent on your JVM, use <i>help=charset</i> for a full listing. Setting the value null will use the JVM's system default.</p> <dl> 
<dt><b>cache=</b><i>true|false</i></dt> 

</dl>
<p>Determines whether the input tables are read into a cache prior to being written out. The default is selected automatically depending on the input table; so you should normally leave this flag alone.</p> <dl> 
<dt><b>href=</b><i>true|false</i></dt> 

</dl>
<p>In the case of BINARY or FITS encoding, this determines whether the STREAM elements output will contain their data inline or externally. If set false, the output document will be self-contained, with STREAM data inline as base64-encoded characters. If true, then for each TABLE in the document the binary data will be written to a separate file and referenced by an href attribute on the corresponding STREAM element. The name of these files is usually determined by the name of the main output file; but see also the <i> base</i> flag.</p> <dl> 
<dt><b>nomagic=</b><i>true|false</i></dt> 

</dl>
<p>Eliminate the <i>null</i> attributes of <i>VALUES</i> elements where they are no longer required. In VOTable versions &lt;=1.2, the only way to specify null values for integer-type scalar columns was to use the <i>null</i> attribute of the <i>VALUES</i> element to indicate an in-band magic value representing null. From VOTable v1.3, null values can be represented using empty <i>&lt;TD&gt;</i> elements or flagged specially in <i>BINARY2</i> streams. In these cases, it is recommended (though not required) not to use the <i>VALUES</i>/<i>null</i> mechanism.</p><p>If this parameter is set true, then any <i>VALUES</i>/<i>null</i> attributes will be removed in VOTable 1.3 BINARY2 or TABLEDATA output. If this results in an empty <i>VALUES</i> element, it too will be removed.</p>
<p>This parameter is ignored if the output VOTable version is lower than 1.3 or if <i>format</i>=BINARY/FITS.</p>
 <dl> 
<dt><b>base=</b><i>&lt;location&gt;</i></dt> 

</dl>
<p>Determines the name of external output files written when the <i>href</i> flag is true. Normally these are given names based on the name of the output file. But if this flag is given, the names will be based on the <i>&lt;location&gt;</i> string. This flag is compulsory if <i>href</i> is true and <i>out=-</i> (output is to standard out), since in this case there is no default base name to use.</p> <h2>SEE ALSO</h2>
<p><b>stilts</b>(1)</p>
<p>If the package stilts-doc is installed, the full documentation <b>SUN/256</b> is available in HTML format: <br/> file:///usr/share/doc/stilts/sun256/index.html</p> <h2>VERSION</h2>
<p>STILTS version 3.5.4-debian</p>
<p>This is the Debian version of Stilts, which lack the support of some file formats and network protocols. For differences see <br/> file:///usr/share/doc/stilts/README.Debian</p> <h2>AUTHOR</h2>
<p>Mark Taylor (Bristol University)</p>
