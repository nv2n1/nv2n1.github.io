---

title: "xsltproc(1)"
name: "xsltproc"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xsltproc/"
description: "xsltproc – command line XSLT processor"
---

<p>xsltproc – command line XSLT processor</p> <h2>SYNOPSIS</h2>
<pre><code>xsltproc [[-V | --version] [-v |
    --verbose] [{-o | --output} {FILE |
    DIRECTORY}] | --timing | --repeat | --debug |
    --novalid | --noout |
    --maxdepth VALUE |
    --maxvars VALUE | --huge |
    --seed-rand VALUE | --html |
    --encoding ENCODING  |
    --param PARAMNAME PARAMVALUE 
    |
    --stringparam PARAMNAME PARAMVALUE 
    | --nonet |
    --path "PATH(S)" |
    --load-trace | --catalogs | --xinclude |
    --xincludestyle | [--profile | --norman]
    | --dumpextensions | --nowrite | --nomkdir |
    --writesubtree PATH | --nodtdattr]
    [STYLESHEET] {XML-FILE... | -}</code></pre><h2>DESCRIPTION</h2>
<p><b>xsltproc</b> is a command line tool for applying XSLT stylesheets to XML documents. It is part of <b><a href="/docs/linux/man/3-libxslt/">libxslt</a></b>(3), the XSLT C library for GNOME. While it was developed as part of the GNOME project, it can operate independently of the GNOME desktop.</p>
<p><b>xsltproc</b> is invoked from the command line with the name of the stylesheet to be used followed by the name of the file or files to which the stylesheet is to be applied. It will use the standard input if a filename provided is <b>-</b> .</p>
<p>If a stylesheet is included in an XML document with a Stylesheet Processing Instruction, no stylesheet need to be named at the command line. <b>xsltproc</b> will automatically detect the included stylesheet and use it.</p>
<p>By default, output is to stdout. You can specify a file for output using the <b>-o</b> or <b>--output</b> option.</p> <h2>OPTIONS</h2>
<p><b>xsltproc</b> accepts the following options (in alphabetical order):</p>
<p><b>--catalogs</b></p>
<p>Use the SGML catalog specified in <b>SGML_CATALOG_FILES</b> to resolve the location of external entities. By default, <b>xsltproc</b> looks for the catalog specified in <b>XML_CATALOG_FILES</b>. If that is not specified, it uses /etc/xml/catalog.</p>
<p><b>--debug</b></p>
<p>Output an XML tree of the transformed document for debugging purposes.</p>
<p><b>--dumpextensions</b></p>
<p>Dumps the list of all registered extensions on stdout.</p>
<p><b>--html</b></p>
<p>The input document is an HTML file.</p>
<p><b>--load-trace</b></p>
<p>Display all the documents loaded during the processing to stderr.</p>
<p><b>--maxdepth </b><b></b><i>VALUE</i></p>
<p>Adjust the maximum depth of the template stack before <b><a href="/docs/linux/man/3-libxslt/">libxslt</a></b>(3) concludes it is in an infinite loop. The default is 3000.</p>
<p><b>--maxvars </b><b></b><i>VALUE</i></p>
<p>Maximum number of variables. The default is 15000.</p>
<p><b>--huge</b></p>
<p>Relax hardcoded limits of the XML parser by setting the XML_PARSE_HUGE parser option.</p>
<p><b>--seed-rand </b><b></b><i>VALUE</i></p>
<p>Initialize pseudo random number generator with specific seed.</p>
<p><b>--nodtdattr</b></p>
<p>Do not apply default attributes from the document's DTD.</p>
<p><b>--nomkdir</b></p>
<p>Refuses to create directories.</p>
<p><b>--nonet</b></p>
<p>Do not use the Internet to fetch DTDs, entities or documents.</p>
<p><b>--noout</b></p>
<p>Do not output the result.</p>
<p><b>--novalid</b></p>
<p>Skip loading the document's DTD.</p>
<p><b>--nowrite</b></p>
<p>Refuses to write to any file or resource.</p>
<p><b>-o</b> or <b>--output</b> <i>FILE</i> | <i>DIRECTORY</i></p>
<p>Direct output to the given <i>FILE</i>. Using the option with a <i>DIRECTORY</i> directs the output files to the specified directory. This can be useful for multiple outputs (also known as &quot;chunking&quot;) or manpage processing.</p>
<p><br/>
<b>Important</b>
<br/>
The given directory <b>must</b> already exist.</p> 
<p><br/>
<b>Note</b>
<br/>
Make sure that <i>FILE</i> and <i>DIRECTORY</i> follow the “URI reference computation” as described in RFC 2396 and laters. This means, that e.g. <b>-o directory</b> will maybe not work, but <b>-o directory/</b> will.</p> <p><b>--encoding </b><b></b><i>ENCODING</i></p>
<p>Allow to specify the encoding for the input.</p>
<p><b>--param </b><b></b><i>PARAMNAME</i><b> </b><b></b><i>PARAMVALUE</i></p>
<p>Pass a parameter of name <i>PARAMNAME</i> and value <i>PARAMVALUE</i> to the stylesheet. You may pass multiple name/value pairs up to a maximum of 32. If the value being passed is a string, you can use <b>--stringparam</b> instead, to avoid additional quote characters that appear in string expressions. Note: the XPath expression must be UTF-8 encoded.</p>
<p><b>--path &quot;</b><b></b><i>PATH(S)</i><b>&quot;</b></p>
<p>Use the (space- or colon-separated) list of filesystem paths specified by <i>PATHS</i> to load DTDs, entities or documents. Enclose space-separated lists by quotation marks.</p>
<p><b>--profile</b> or <b>--norman</b></p>
<p>Output profiling information detailing the amount of time spent in each part of the stylesheet. This is useful in optimizing stylesheet performance.</p>
<p><b>--repeat</b></p>
<p>Run the transformation 20 times. Used for timing tests.</p>
<p><b>--stringparam </b><b></b><i>PARAMNAME</i><b> </b><b></b><i>PARAMVALUE</i></p>
<p>Pass a parameter of name <i>PARAMNAME</i> and value <i>PARAMVALUE</i> where <i>PARAMVALUE</i> is a string rather than a node identifier. <b>Note:</b> The string must be UTF-8 encoded.</p>
<p><b>--timing</b></p>
<p>Display the time used for parsing the stylesheet, parsing the document and applying the stylesheet and saving the result. Displayed in milliseconds.</p>
<p><b>-v</b> or <b>--verbose</b></p>
<p>Output each step taken by <b>xsltproc</b> in processing the stylesheet and the document.</p>
<p><b>-V</b> or <b>--version</b></p>
<p>Show the version of <b><a href="/docs/linux/man/3-libxml/">libxml</a></b>(3) and <b><a href="/docs/linux/man/3-libxslt/">libxslt</a></b>(3) used.</p>
<p><b>--writesubtree </b><b></b><i>PATH</i></p>
<p>Allow file write only within the <i>PATH</i> subtree.</p>
<p><b>--xinclude</b></p>
<p>Process the input document using the XInclude specification. More details on this can be found in the XInclude specification: <b>http://www.w3.org/TR/xinclude/</b></p>
<p><b>--xincludestyle</b></p>
<p>Process the stylesheet with XInclude.</p> <h2>ENVIRONMENT</h2>
<p><b>SGML_CATALOG_FILES</b></p>
<p>SGML catalog behavior can be changed by redirecting queries to the user's own set of catalogs. This can be done by setting the <b>SGML_CATALOG_FILES</b> environment variable to a list of catalogs. An empty one should deactivate loading the default /etc/sgml/catalog catalog.</p>
<p><b>XML_CATALOG_FILES</b></p>
<p>XML catalog behavior can be changed by redirecting queries to the user's own set of catalogs. This can be done by setting the <b>XML_CATALOG_FILES</b> environment variable to a list of catalogs. An empty one should deactivate loading the default /etc/xml/catalog catalog.</p> <h2>DIAGNOSTICS</h2>
<p><b>xsltproc</b> return codes provide information that can be used when calling it from scripts.</p>
<p><b>0</b></p>
<p>No error (normal operation)</p>
<p><b>1</b></p>
<p>No argument</p>
<p><b>2</b></p>
<p>Too many parameters</p>
<p><b>3</b></p>
<p>Unknown option</p>
<p><b>4</b></p>
<p>Failed to parse the stylesheet</p>
<p><b>5</b></p>
<p>Error in the stylesheet</p>
<p><b>6</b></p>
<p>Error in one of the documents</p>
<p><b>7</b></p>
<p>Unsupported xsl:output method</p>
<p><b>8</b></p>
<p>String parameter contains both quote and double-quotes</p>
<p><b>9</b></p>
<p>Internal processing error</p>
<p><b>10</b></p>
<p>Processing was stopped by a terminating message</p>
<p><b>11</b></p>
<p>Could not write the result to the output file</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libxml/">libxml</a></b>(3), <b><a href="/docs/linux/man/3-libxslt/">libxslt</a></b>(3)</p>
<p>More information can be found at</p>

<p>•<b><a href="/docs/linux/man/3-libxml/">libxml</a></b>(3) web page <b>https://gitlab.gnome.org/GNOME/libxslt</b></p>

<p>•W3C XSLT page <b>http://www.w3.org/TR/xslt</b></p>
 <h2>AUTHOR</h2>
<p><b>John Fleck</b> &lt;jfleck@inkstain.net&gt;</p>
<p>Author.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001, 2002</p>
