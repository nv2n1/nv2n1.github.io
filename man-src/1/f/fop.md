---
title: "fop(1)"
name: "fop"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fop/"
description: "fop – Command line wrapper for the java version of fop."
---

<p>fop – Command line wrapper for the java version of fop.</p> <h2>DESCRIPTION</h2>
<p>Apache FOP (Formatting Objects Processor) is a print formatter driven by XSL formatting objects (XSL-FO) and an output independent formatter. It is a Java application that reads a formatting object (FO) tree and renders the resulting pages to a specified output. Output formats currently supported include PDF, PS, PCL, AFP, XML (area tree representation), Print, AWT and PNG, and to a lesser extent, RTF and TXT. The primary output target is PDF.</p> <h2>SYNOPSIS</h2>
<pre><code>fop [options] [-fo|-xml] infile [-xsl file] [-awt|-pdf|-mif|-rtf|-tiff|-png|-pcl|-ps|-txt|-at [mime]|-print] &lt;outfile&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-version</b></dt> 
<dd>print FOP version and exit</dd> 
<dt><b>-x</b></dt> 
<dd>dump configuration settings</dd> 
<dt><b>-c</b> cfg.xml</dt> 
<dd>use additional configuration file cfg.xml</dd> 
<dt><b>-l</b> lang</dt> 
<dd>the language to use for user information</dd> 
<dt><b>-nocs</b></dt> 
<dd>disable complex script features</dd> 
<dt><b>-r</b></dt> 
<dd>relaxed/less strict validation (where available)</dd> 
<dt><b>-dpi</b> xxx</dt> 
<dd>target resolution in dots per inch (dpi) where xxx is a number</dd> 
<dt><b>-s</b></dt> 
<dd>for area tree XML, down to block areas only</dd> 
<dt><b>-v</b></dt> 
<dd>run in verbose mode (currently simply print FOP version and continue)</dd> 
<dt><b>-o</b> [password]</dt> 
<dd>PDF file will be encrypted with option owner password</dd> 
<dt><b>-u</b> [password]</dt> 
<dd>PDF file will be encrypted with option user password</dd> 
<dt><b>-noprint</b></dt> 
<dd>PDF file will be encrypted without printing permission</dd> 
<dt><b>-nocopy</b></dt> 
<dd>PDF file will be encrypted without copy content permission</dd> 
<dt><b>-noedit</b></dt> 
<dd>PDF file will be encrypted without edit content permission</dd> 
<dt><b>-noannotations</b></dt> 
<dd>PDF file will be encrypted without edit annotation permission</dd> 
<dt><b>-nofillinforms</b></dt> 
<dd>PDF file will be encrypted without fill in interactive form fields permission</dd> 
<dt><b>-noaccesscontent</b></dt> 
<dd>PDF file will be encrypted without extract text and graphics permission</dd> 
<dt><b>-noassembledoc</b></dt> 
<dd>PDF file will be encrypted without assemble the document permission</dd> 
<dt><b>-noprinthq</b></dt> 
<dd>PDF file will be encrypted without print high quality permission</dd> 
<dt><b>-a</b></dt> 
<dd>enables accessibility features (Tagged PDF etc., default off)</dd> 
<dt><b>-pdfprofile</b> prof</dt> 
<dd>PDF file will be generated with the specified profile (Examples for prof: PDF/A-1b or PDF/X-3:2003)</dd> 
<dt><b>-conserve</b></dt> 
<dd>enable memory-conservation policy (trades memory-consumption for disk I/O) (Note: currently only influences whether the area tree is serialized.)</dd> 
<dt><b>-cache</b></dt> 
<dd>specifies a file/directory path location for the font cache file</dd> 
<dt><b>-flush</b></dt> 
<dd>flushes the current font cache file</dd>
</dl> <h2>INPUT</h2>
<dl> 
<dt>infile</dt> 
<dd>xsl:fo input file (the same as the next) (use '-' for infile to pipe input from stdin)</dd> 
<dt><b>-fo</b></dt> 
<dd>infile xsl:fo input file</dd> 
<dt><b>-xml</b> infile</dt> 
<dd>xml input file, must be used together with <b>-xsl</b></dd> 
<dt><b>-atin</b> infile</dt> 
<dd>area tree input file</dd> 
<dt><b>-ifin</b> infile</dt> 
<dd>intermediate format input file</dd> 
<dt><b>-imagein</b> infile</dt> 
<dd>image input file (piping through stdin not supported)</dd> 
<dt><b>-xsl</b> stylesheet</dt> 
<dd>xslt stylesheet</dd> 
<dt><b>-param</b> name value &lt;value&gt; to use for parameter &lt;name&gt; in xslt stylesheet</dt> 
<dd>(repeat '-param name value' for each parameter)</dd> 
<dt><b>-catalog</b></dt> 
<dd>use catalog resolver for input XML and XSLT files</dd>
</dl> <h2>OUTPUT</h2>
<dl> 
<dt>outfile</dt> 
<dd>input will be rendered as PDF into outfile (use '-' for outfile to pipe output to stdout)</dd> 
<dt><b>-pdf</b> outfile</dt> 
<dd>input will be rendered as PDF (outfile req'd)</dd> 
<dt><b>-pdfa1b</b> outfile</dt> 
<dd>input will be rendered as PDF/A-1b compliant PDF (outfile req'd, same as &quot;-pdf outfile <b>-pdfprofile</b> PDF/A-1b&quot;)</dd> 
<dt><b>-awt</b></dt> 
<dd>input will be displayed on screen</dd> 
<dt><b>-rtf</b> outfile</dt> 
<dd>input will be rendered as RTF (outfile req'd)</dd> 
<dt><b>-pcl</b> outfile</dt> 
<dd>input will be rendered as PCL (outfile req'd)</dd> 
<dt><b>-ps</b> outfile</dt> 
<dd>input will be rendered as PostScript (outfile req'd)</dd> 
<dt><b>-afp</b> outfile</dt> 
<dd>input will be rendered as AFP (outfile req'd)</dd> 
<dt><b>-tiff</b> outfile</dt> 
<dd>input will be rendered as TIFF (outfile req'd)</dd> 
<dt><b>-png</b> outfile</dt> 
<dd>input will be rendered as PNG (outfile req'd)</dd> 
<dt><b>-txt</b> outfile</dt> 
<dd>input will be rendered as plain text (outfile req'd)</dd> 
<dt><b>-at</b> [mime] out</dt> 
<dd>representation of area tree as XML (outfile req'd) specify optional mime output to allow the AT to be converted to final format later</dd> 
<dt><b>-if</b> [mime] out</dt> 
<dd>representation of document in intermediate format XML (outfile req'd) specify optional mime output to allow the IF to be converted to final format later</dd> 
<dt><b>-print</b></dt> 
<dd>input file will be rendered and sent to the printer see options with &quot;-print help&quot;</dd> 
<dt><b>-out</b> mime outfile input will be rendered using the given MIME type</dt> 
<dd>(outfile req'd) Example: &quot;-out application/pdf D:\out.pdf&quot; (Tip: &quot;-out list&quot; prints the list of supported MIME types and exits)</dd> 
<dt><b>-svg</b> outfile</dt> 
<dd>input will be rendered as an SVG slides file (outfile req'd) Experimental feature - requires additional fop-sandbox.jar.</dd> 
<dt><b>-foout</b> outfile</dt> 
<dd>input will only be XSL transformed. The intermediate XSL-FO file is saved and no rendering is performed. (Only available if you use <b>-xml</b> and <b>-xsl</b> parameters)</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <p>fop foo.fo foo.pdf</p> <p>fop <b>-fo</b> foo.fo <b>-pdf</b> foo.pdf (does the same as the previous line)</p> <p>fop <b>-xml</b> foo.xml <b>-xsl</b> foo.xsl <b>-pdf</b> foo.pdf</p> <p>fop <b>-xml</b> foo.xml <b>-xsl</b> foo.xsl <b>-foout</b> foo.fo</p> <p>fop <b>-xml</b> - <b>-xsl</b> foo.xsl <b>-pdf</b> -</p> <p>fop foo.fo <b>-mif</b> foo.mif</p> <p>fop foo.fo <b>-rtf</b> foo.rtf</p> <p>fop foo.fo <b>-print</b></p> <p>fop foo.fo <b>-awt</b></p> </dd>
</dl> <h2>HYPHENATION</h2>
<p>fop can make use of external hyphenation rules that can be supplied in the form of a <b>hyphenation jar</b>. You can find such a one at <i>http://offo.sourceforge.net/</i>.</p>
<p>To actually use that, set the <b>FOP_HYPHENATION_PATH</b> environment variable to the full path of this file, or use configuration files, see below.</p> <h2>CONFIGURATION FILES</h2>
<p>fop reads two configuration files on startup: <i>/etc/fop.conf</i> and <i>$HOME/.foprc</i>. These are plain shell script files where you can define for instance the <b>FOP_HYPHENATION_PATH</b> variable.</p>
<p>Another way to extend is <i>conf.d/</i> files. Simply add a configuration file into <i>/etc/fop.conf.d/my.conf</i>.</p> <h2>JAVA-WRAPPERS NOTE</h2>
<p>This program is a shell script wrapper based on <b>java-wrappers(7)</b>. You therefore benefit from several features; please see the <b>java-wrappers(7)</b> manual page for more information about them.</p> <h2>AUTHOR</h2>
<p>Wrapper author: Ola Lundqvist &lt;opal@debian.org&gt;</p>
<p>This manual page was written by Mathieu Malaterre &lt;malat@debian.org&gt;, for the Debian project (and may be used by others).</p> <h2>SEE ALSO</h2>
<p><b>fop-ttfreader(1),</b> <b>java-wrappers(7).</b></p>
