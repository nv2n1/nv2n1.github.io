---

title: "db2x_xsltproc(1)"
name: "db2x_xsltproc"
section: "1"
letter: "d"
url: "/docs/linux/man/1-db2x_xsltproc/"
description: "db2x_xsltproc – XSLT processor invocation wrapper"
---

<p>db2x_xsltproc – XSLT processor invocation wrapper</p> <h2>SYNOPSIS</h2>
<pre><code>db2x_xsltproc
[options] xml-document</code></pre><h2>DESCRIPTION</h2>
<p><b>db2x_xsltproc</b> invokes the XSLT 1.0 processor for docbook2X.</p>
<p>This command applies the XSLT stylesheet (usually given by the <b>--stylesheet</b> option) to the XML document in the file <i>xml-document</i>. The result is written to standard output (unless changed with <b>--output</b>).</p>
<p>To read the source XML document from standard input, specify - as the input document.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Display the docbook2X version.</dd>
</dl> <h3>TRANSFORMATION OUTPUT OPTIONS</h3>
<dl> 
<dt><b>--output </b><i>file</i>, <b>-o </b><i>file</i></dt> 
<dd>Write output to the given file (or URI), instead of standard output.</dd>
</dl> <h3>SOURCE DOCUMENT OPTIONS</h3>
<dl> 
<dt><b>--xinclude</b>, <b>-I</b></dt> 
<dd>Process XInclude directives in the source document.</dd> 
<dt><b>--sgml</b>, <b>-S</b></dt> 
<dd>Indicate that the input document is SGML instead of XML. You need this set this option if <i>xml-document</i> is actually a SGML file. <p>SGML parsing is implemented by conversion to XML via <b><a href="/docs/linux/man/1-sgml2xml/">sgml2xml</a></b>(1) from the SP package (or <b><a href="/docs/linux/man/1-osx/">osx</a></b>(1) from the OpenSP package). All tag names in the SGML file will be normalized to lowercase (i.e. the <b>-xlower</b> option of <b><a href="/docs/linux/man/1-sgml2xml/">sgml2xml</a></b>(1) is used). ID attributes are available for the stylesheet (i.e. option <b>-xid</b>). In addition, any ISO SDATA entities used in the SGML document are automatically converted to their XML Unicode equivalents. (This is done by a <b>sed</b> filter.)</p> <p>The encoding of the SGML document, if it is not us-ascii, must be specified with the standard SP environment variables: <b>SP_CHARSET_FIXED=1</b> <b>SP_ENCODING=</b><i>encoding</i><b></b>. (Note that XML files specify their encoding with the XML declaration <b>&lt;?xml version=&quot;1.0&quot; encoding=&quot;</b><i>encoding&quot;</i><b> ?&gt;</b> at the top of the file.)</p> <p>The above conversion options cannot be changed. If you desire different conversion options, you should invoke <b><a href="/docs/linux/man/1-sgml2xml/">sgml2xml</a></b>(1) manually, and then pass the results of that conversion to this program.</p> </dd>
</dl> <h3>RETRIEVAL OPTIONS</h3>
<dl> 
<dt><b>--catalogs </b><i>catalog-files</i>, <b>-C </b><i>catalog-files</i></dt> 
<dd>Specify additional XML catalogs to use for resolving Formal Public Identifiers or URIs. SGML catalogs are not supported. <p>These catalogs are <i>not</i> used for parsing an SGML document under the <b>--sgml</b> option. Use the environment variable <b>SGML_CATALOG_FILES</b> instead to specify the catalogs for parsing the SGML document.</p> </dd> 
<dt><b>--network</b>, <b>-N</b></dt> 
<dd><b>db2x_xsltproc</b> will normally refuse to load external resources from the network, for security reasons. If you do want to load from the network, set this option. <p>Usually you want to have installed locally the relevent DTDs and other files, and set up catalogs for them, rather than load them automatically from the network.</p> </dd>
</dl> <h3>STYLESHEET OPTIONS</h3>
<dl> 
<dt><b>--stylesheet </b><i>file</i>, <b>-s </b><i>file</i></dt> 
<dd>Specify the filename (or URI) of the stylesheet to use. The special values man and texi are accepted as abbreviations, to specify that <i>xml-document</i> is in DocBook and should be converted to man pages or Texinfo (respectively).</dd> 
<dt><b>--param </b><i>name</i><b>=</b><i>expr</i>, <b>-p </b><i>name</i><b>=</b><i>expr</i></dt> 
<dd>Add or modify a parameter to the stylesheet. <i>name</i> is a XSLT parameter name, and <i>expr</i> is an XPath expression that evaluates to the desired value for the parameter. (This means that strings must be quoted, <i>in addition</i> to the usual quoting of shell arguments; use <b>--string-param</b> to avoid this.)</dd> 
<dt><b>--string-param </b><i>name</i><b>=</b><i>string</i>, <b>-g </b><i>name</i><b>=</b><i>string</i></dt> 
<dd>Add or modify a string-valued parameter to the stylesheet. <p>The string must be encoded in UTF-8 (regardless of the locale character encoding).</p> </dd>
</dl> <h3>DEBUGGING AND PROFILING</h3>
<dl> 
<dt><b>--debug</b>, <b>-d</b></dt> 
<dd>Display, to standard error, logs of what is happening during the XSL transformation.</dd> 
<dt><b>--nesting-limit </b><i>n</i>, <b>-D </b><i>n</i></dt> 
<dd>Change the maximum number of nested calls to XSL templates, used to detect potential infinite loops. If not specified, the limit is 500 (libxslt’s default).</dd> 
<dt><b>--profile</b>, <b>-P</b></dt> 
<dd>Display profile information: the total number of calls to each template in the stylesheet and the time taken for each. This information is output to standard error.</dd> 
<dt><b>--xslt-processor </b><i>processor</i>, <b>-X </b><i>processor</i></dt> 
<dd>Select the underlying XSLT processor used. The possible choices for <i>processor</i> are: libxslt, saxon, xalan-j. <p>The default processor is whatever was set when docbook2X was built. libxslt is recommended (because it is lean and fast), but SAXON is much more robust and would be more helpful when debugging stylesheets.</p> <p>All the processors have XML catalogs support enabled. (docbook2X requires it.) But note that not all the options above work with processors other than the libxslt one.</p> </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>XML_CATALOG_FILES</b></dt> 
<dd>Specify XML Catalogs. If not specified, the standard catalog (<i>/etc/xml/catalog</i>) is loaded, if available.</dd> 
<dt><b>DB2X_XSLT_PROCESSOR</b></dt> 
<dd>Specify the XSLT processor to use. The effect is the same as the <b>--xslt-processor</b> option. The primary use of this variable is to allow you to quickly test different XSLT processors without having to add <b>--xslt-processor</b> to every script or make file in your documentation build system.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>XML Stylesheet Language – Transformations (XSLT), version 1.0 ⟨http://www.w3.org/TR/xslt⟩ , a W3C Recommendation.</p> <h2>NOTES</h2>
<p>In its earlier versions (&lt; 0.8.4), docbook2X required XSLT extensions to run, and <b>db2x_xsltproc</b> was a special libxslt-based processor that had these extensions compiled-in. When the requirement for XSLT extensions was dropped, <b>db2x_xsltproc</b> became a Perl script which translates the options to <b>db2x_xsltproc</b> to conform to the format accepted by the stock <b><a href="/docs/linux/man/1-xsltproc/">xsltproc</a></b>(1) which comes with libxslt.</p>
<p>The prime reason for the existence of this script is backward compatibility with any scripts or make files that invoke docbook2X. However, it also became easy to add in support for invoking other XSLT processors with a unified command-line interface. Indeed, there is nothing special in this script to docbook2X, or even to DocBook, and it may be used for running other sorts of stylesheets if you desire. Certainly the author prefers using this command, because its invocation format is sane and is easy to use. (e.g. no typing long class names for the Java-based processors!)</p> <h2>AUTHOR</h2>
<p>Steve Cheng &lt;stevecheng@users.sourceforge.net&gt;.</p> <h2>SEE ALSO</h2>
<p>The docbook2X manual (in Texinfo or HTML format) fully describes how to convert DocBook to man pages and Texinfo.</p>
<p>Up-to-date information about this program can be found at the docbook2X Web site ⟨http://docbook2x.sourceforge.net/⟩ .</p>
<p>You may wish to consult the documentation that comes with libxslt, SAXON, or Xalan. The W3C XSLT 1.0 specification would be useful for writing stylesheets.</p>
