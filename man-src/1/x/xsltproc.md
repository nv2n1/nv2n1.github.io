---

title: "xsltproc(1)"
name: "xsltproc"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xsltproc/"
description: "xsltproc – command line XSLT processor"
---

<p> xsltproc &#8211; command line XSLT processor </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>xsltproc</code> [[<code>-V</code> | <code>--version</code>] [<code>-v</code> | <code>--verbose</code>] [{<code>-o</code> | <code>--output</code>} {<i>FILE</i> | <i>DIRECTORY</i>}] | <code>--timing</code> | <code>--repeat</code> | <code>--debug</code> | <code>--novalid</code> | <code>--noout</code> | <code>--maxdepth&nbsp;</code><i>VALUE</i> | <code>--html</code> | <code>--encoding&nbsp;</code><i>ENCODING</i><code>&nbsp;</code> | <code>--param&nbsp;</code><i>PARAMNAME</i><code>&nbsp;</code><i>PARAMVALUE</i><code>&nbsp;</code> | <code>--stringparam&nbsp;</code><i>PARAMNAME</i><code>&nbsp;</code><i>PARAMVALUE</i><code>&nbsp;</code> | <code>--nonet</code> | <code>--path&nbsp;&quot;</code><i>PATH(S)</i><code>&quot;</code> | <code>--load-trace</code> | <code>--catalogs</code> | <code>--xinclude</code> | [<code>--profile</code>&nbsp;|&nbsp;<code>--norman</code>] | <code>--dumpextensions</code> | <code>--nowrite</code> | <code>--nomkdir</code> | <code>--writesubtree&nbsp;</code><i>PATH</i> | <code>--nodtdattr</code>] [<i>STYLESHEET</i>] {<i>XML-FILE</i> | -}</dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>xsltproc</code></p>
<dd>is a command line tool for applying XSLT stylesheets to XML documents. It is part of <code><a href="/docs/linux/man/3-libxslt/">libxslt</a></code>(3), the XSLT C library for GNOME. While it was developed as part of the GNOME project, it can operate independently of the GNOME desktop. </dd>
<p> <code>xsltproc</code> is invoked from the command line with the name of the stylesheet to be used followed by the name of the file or files to which the stylesheet is to be applied. It will use the standard input if a filename provided is <code>--</code> . </p>
<p> If a stylesheet is included in an XML document with a Stylesheet Processing Instruction, no stylesheet need to be named at the command line. <code>xsltproc</code> will automatically detect the included stylesheet and use it. </p>
<p> By default, output is to <i>stdout</i>. You can specify a file for output using the <code>-o</code> or <code>--output</code> option.</p>
<h2>OPTIONS</h2>
<p> <code>xsltproc</code> accepts the following options (in alphabetical order): </p>
<p> <code>--catalogs</code></p>
<dl>
<dd> Use the SGML catalog specified in <code>SGML_CATALOG_FILES</code> to resolve the location of external entities. By default, <code>xsltproc</code> looks for the catalog specified in <code>XML_CATALOG_FILES</code>. If that is not specified, it uses <i>/etc/xml/catalog</i>.</dd></dl>
<p> <code>--debug</code></p>
<dl>
<dd> Output an XML tree of the transformed document for debugging purposes.</dd></dl>
<p> <code>--dumpextensions</code></p>
<dl>
<dd> Dumps the list of all registered extensions on <i>stdout</i>.</dd></dl>
<p> <code>--html</code></p>
<dl>
<dd> The input document is an HTML file.</dd></dl>
<p> <code>--load-trace</code></p>
<dl>
<dd> Display all the documents loaded during the processing to <i>stderr</i>.</dd></dl>
<p> <code>--maxdepth </code><i>VALUE</i></p>
<dl>
<dd> Adjust the maximum depth of the template stack before <code><a href="/docs/linux/man/3-libxslt/">libxslt</a></code>(3) concludes it is in an infinite loop. The default is 3000.</dd></dl>
<p> <code>--nodtdattr</code></p>
<dl>
<dd> Do not apply default attributes from the document&#8217;s DTD.</dd></dl>
<p> <code>--nomkdir</code></p>
<dl>
<dd> Refuses to create directories.</dd></dl>
<p> <code>--nonet</code></p>
<dl>
<dd> Do not use the Internet to fetch DTDs, entities or documents.</dd></dl>
<p> <code>--noout</code></p>
<dl>
<dd> Do not output the result.</dd></dl>
<p> <code>--novalid</code></p>
<dl>
<dd> Skip loading the document&#8217;s DTD.</dd></dl>
<p> <code>--nowrite</code></p>
<dl>
<dd> Refuses to write to any file or resource.</dd></dl>
<p> <code>-o</code> or <code>--output</code> <i>FILE</i> | <i>DIRECTORY</i></p>
<dl>
<dd> Direct output to the given <i>FILE</i>. Using the option with a <i>DIRECTORY</i> directs the output files to the specified directory. This can be useful for multiple outputs (also known as &quot;chunking&quot;) or manpage processing. </dd>
<p> Important The given directory <code>must</code> already exist. </p>
<p> Note Make sure that <i>FILE</i> and <i>DIRECTORY</i> follow the &#8220;URI reference computation&#8221; as described in RFC 2396 and laters. This means, that e.g. <code>-o directory</code> will maybe not work, but <code>-o directory/</code> will.</dl>
<p> <code>--encoding </code><i>ENCODING</i></p>
<dl>
<dd> Allow to specify the encoding for the input.</dd></dl>
<p> <code>--param </code><i>PARAMNAME</i><i>PARAMVALUE</i></p>
<dl>
<dd> Pass a parameter of name <i>PARAMNAME</i> and value <i>PARAMVALUE</i> to the stylesheet. You may pass multiple name/value pairs up to a maximum of 32. If the value being passed is a string, you can use <code>--stringparam</code> instead, to avoid additional quote characters that appear in string expressions. Note: the XPath expression must be UTF-8 encoded.</dd></dl>
<p> <code>--path &quot;</code><i>PATH(S)</i><code>&quot;</code></p>
<dl>
<dd> Use the (space- or colon-separated) list of filesystem paths specified by <i>PATHS</i> to load DTDs, entities or documents. Enclose space-separated lists by quotation marks.</dd></dl>
<p> <code>--profile</code> or <code>--norman</code></p>
<dl>
<dd> Output profiling information detailing the amount of time spent in each part of the stylesheet. This is useful in optimizing stylesheet performance.</dd></dl>
<p> <code>--repeat</code></p>
<dl>
<dd> Run the transformation 20 times. Used for timing tests.</dd></dl>
<p> <code>--stringparam </code><i>PARAMNAME</i><i>PARAMVALUE</i></p>
<dl>
<dd> Pass a parameter of name <i>PARAMNAME</i> and value <i>PARAMVALUE</i> where <i>PARAMVALUE</i> is a string rather than a node identifier. <code>Note:</code> The string must be UTF-8 encoded.</dd></dl>
<p> <code>--timing</code></p>
<dl>
<dd> Display the time used for parsing the stylesheet, parsing the document and applying the stylesheet and saving the result. Displayed in milliseconds.</dd></dl>
<p> <code>-v</code> or <code>--verbose</code></p>
<dl>
<dd> Output each step taken by <code>xsltproc</code> in processing the stylesheet and the document.</dd></dl>
<p> <code>-V</code> or <code>--version</code></p>
<dl>
<dd> Show the version of <code><a href="/docs/linux/man/3-libxml/">libxml</a></code>(3) and <code><a href="/docs/linux/man/3-libxslt/">libxslt</a></code>(3) used.</dd></dl>
<p> <code>--writesubtree </code><i>PATH</i></p>
<dl>
<dd> Allow file write only within the <i>PATH</i> subtree.</dd></dl>
<p> <code>--xinclude</code></p>
<dl>
<dd> Process the input document using the XInclude specification. More details on this can be found in the XInclude specification: <i><a rel="nofollow" href="http://www.w3.org/TR/xinclude/">http://www.w3.org/TR/xinclude/</a></i></dd></dl>
<h2>ENVIRONMENT</h2>
<p> <code>SGML_CATALOG_FILES</code></p>
<dl>
<dd> SGML catalog behavior can be changed by redirecting queries to the user&#8217;s own set of catalogs. This can be done by setting the <code>SGML_CATALOG_FILES</code> environment variable to a list of catalogs. An empty one should deactivate loading the default <i>/etc/sgml/catalog</i> catalog.</dd></dl>
<p> <code>XML_CATALOG_FILES</code></p>
<dl>
<dd> XML catalog behavior can be changed by redirecting queries to the user&#8217;s own set of catalogs. This can be done by setting the <code>XML_CATALOG_FILES</code> environment variable to a list of catalogs. An empty one should deactivate loading the default <i>/etc/xml/catalog</i> catalog.</dd></dl>
<h2>DIAGNOSTICS</h2>
<p> <code>xsltproc</code> return codes provide information that can be used when calling it from scripts. </p>
<p> <code>0</code></p>
<dl>
<dd> No error (normal operation)</dd></dl>
<p> <code>1</code></p>
<dl>
<dd> No argument</dd></dl>
<p> <code>2</code></p>
<dl>
<dd> Too many parameters</dd></dl>
<p> <code>3</code></p>
<dl>
<dd> Unknown option</dd></dl>
<p> <code>4</code></p>
<dl>
<dd> Failed to parse the stylesheet</dd></dl>
<p> <code>5</code></p>
<dl>
<dd> Error in the stylesheet</dd></dl>
<p> <code>6</code></p>
<dl>
<dd> Error in one of the documents</dd></dl>
<p> <code>7</code></p>
<dl>
<dd> Unsupported xsl:output method</dd></dl>
<p> <code>8</code></p>
<dl>
<dd> String parameter contains both quote and double-quotes</dd></dl>
<p> <code>9</code></p>
<dl>
<dd> Internal processing error</dd></dl>
<p> <code>10</code></p>
<dl>
<dd> Processing was stopped by a terminating message</dd></dl>
<p> <code>11</code></p>
<dl>
<dd> Could not write the result to the output file</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/3-libxml/">libxml</a></code>(3), <code><a href="/docs/linux/man/3-libxslt/">libxslt</a></code>(3) </p>
<p> More information can be found at </p>
<dl>
<dd> &bull;<code><a href="/docs/linux/man/3-libxml/">libxml</a></code>(3) web page <i><a rel="nofollow" href="http://www.xmlsoft.org/">http://www.xmlsoft.org/</a></i></dd></dl>
<dl>
<dd> &bull;W3C XSLT page <i><a rel="nofollow" href="http://www.w3.org/TR/xslt">http://www.w3.org/TR/xslt</a></i></dd></dl>
<h2>AUTHOR</h2>
<p> <code>John Fleck</code> &lt;jfleck [at] inkstain.net&gt; </p>
<dl>
<dd> Author.</dd></dl>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2001, 2002 </p>
