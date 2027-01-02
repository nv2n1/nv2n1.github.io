---
title: "sdfbatch(1)"
name: "sdfbatch"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdfbatch/"
description: "sdfbatch – Batch Processing Utility"
---

<p>sdfbatch – Batch Processing Utility</p> <h2>PURPOSE</h2>
<p><i>sdfbatch</i> is a preprocessor for <i>fmbatch</i>, <i>FrameMaker</i>'s command-line driven batch processing utility.</p> <h2>USAGE</h2>
<pre> usage  : sdfbatch [+alias] [-h[help]] [-f fmt_file]
         [-F fmt_what] [-u] [-p[print_doc]]
         [-P paper_size] [-s[save_ext]]
         [-S save_fmt] [-n] [-t timeout]
         frame_file ...
purpose: generate fmbatch input file
version: 2.000    (SDF 2.001)
</pre>
<p>The options are:</p>

<pre> Option       Description
 -h           display help on options
 -f           formats file
 -F           formats to import
 -u           update documents
 -p           print documents
 -P           paper size name
 -s           save extension
 -S           save file format
 -n           output the batch file (instead of calling fmbatch)
 -t           timeout for printer driver to generate ps
</pre>
<p>The aliases are:</p>

<pre> Alias        Description
 fm2ps        convert Frame files to PostScript
</pre> <h2>DESCRIPTION</h2>
<p>Given a set of <i>FrameMaker</i> documents, <i>sdfbatch</i> can be used to:</p>
<ul> <li>change the formatting of the documents (ala <i>Use Formats From</i>)</li> <li>update the documents (i.e. cross-references, etc.)</li> <li>print the documents</li> <li>save the documents in a nominated file format</li>
</ul>
<p>The -h option provides help. If it is specified without a parameter, a brief description of each option is displayed. To display the attributes for an option, specify the option letter as a parameter.</p>
<p>To change formatting, use the -f option to specify the file to import the formats from. The -F option can be used to specify what formats are imported. The argument to the -F option is a set of the characters in the table below.</p>

<pre> Character    Meaning
 p            Paragraph formats
 f            Font formats
 l            Page layouts
 c            Cross references
 v            Variables
 r            Reference page contents
 t            Table formats
 x            Conditional text
 k            Color
 m            math
 B            Preserve manual page breaks
 O            Preserve other formatting overrides
</pre>
<p>By default, all formats are imported.</p>
<p>To update documents, use the -u option.</p>
<p>To print documents, use the -p option. If a parameter is not provided, the file will be printed to the default printer. To print to a <i>PostScript</i> file, specify the &quot;file&quot; keyword as the parameter. Alternatively, the parameter is the name of a <i>print settings</i> file.</p>
<p>When generating a <i>PostScript</i> file, the paper size can be specified using the -P option. The default value is <i>global</i>. The paper size name is actually mapped to a <i>print settings</i> file called <i>paper_size</i>.<i>fmver</i> in the <i>stdlib</i> library directory. <i>fmver</i> is typically either fm4 or fm5, depending on which version of FrameMaker you are using.</p>
<p>To save documents, use the -s option. By default, this saves each file. To change the extension, supply an argument to the -s option.</p>
<p>To specify a different format, use the -S option. Possible values are:</p>
<ul> <li>m - MIF</li> <li>a - line-oriented ASCII</li> <li>t - paragraph-oriented ASCII</li> <li>d - Frame document</li> <li>l - View-Only Frame document</li> <li>- - file's current format [default]</li>
</ul>
<p>Take care with the file extension - any existing files will be replaced without warning.</p>
<p>The -n option causes the generated <i>fmbatch</i> file to be output. i.e. fmbatch is not called. This option is useful for debugging.</p>
<p>The -t option enables the user to tune the time-out used when waiting for the print driver to generate a PostScript file. The default value is 300 seconds (i.e. 5 minutes).</p>
<p>A combination of the f, u, p and s options can be supplied if more that one operation is required per file. For example, you may wish to import formats and then save the resultant file. For each file, the operations are always done in the following order:</p>
<dl> 
<dt>1.</dt> 
<dd>formatting</dd> 
<dt>2.</dt> 
<dd>updating</dd> 
<dt>3.</dt> 
<dd>printing</dd> 
<dt>4.</dt> 
<dd>saving</dd>
</dl>
<p><b>Note: </b>Not all of the values documented for the -F and -S options may be supported in Frame versions before 4.0 and additional values may be supported in future versions. As such, the values supplied to these options are simply embedded in the generated <i>sdfbatch</i> file. i.e. no checking is done on the value. This behaviour is considered a feature.</p> <h2>EXAMPLES</h2>
<p>To format and print a set of files:</p>

<pre>        sdfbatch -fmyfmts.doc -p *.doc
</pre>
<p>To convert mif files to binary files:</p>

<pre>        sdfbatch -sdoc -Sd *.mif
</pre>
<p>To copy Frame variables from a file to a set of files:</p>

<pre>        sdfbatch -fvariable.mif -Fv -s *.doc
</pre>
