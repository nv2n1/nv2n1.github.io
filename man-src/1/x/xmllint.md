---

title: "xmllint(1)"
name: "xmllint"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xmllint/"
description: "xmllint – command line XML tool"
---

<p>xmllint – command line XML tool</p> <h2>SYNOPSIS</h2>
<pre><code>xmllint [--version | --debug |
    --quiet | --shell |
    --xpath "XPath_expression" |
    --xpath0 "XPath_expression" |
    --copy | --recover | --huge | --nocompact |
    --nodefdtd | --nodict | --noenc | --noent |
    --nofixup-base-uris | --noout | --nonet |
    --path "PATH(S)" |
    --load-trace | --valid | --postvalid |
    --dtdvalid URL |
    --dtdvalidfpi FPI | --timing |
    --output FILE | --repeat |
    --insert | --strict-namespace | --compress |
    --html | --xmlout | --push | --memory |
    --max-ampl INTEGER |
    --maxmem NBBYTES | --nowarning |
    --noblanks | --nocdata | --format |
    --pretty INTEGER |
    --encode ENCODING | --dropdtd |
    --nsclean | --catalogs | --nocatalogs | --auto |
    --xinclude | --noxincludenode | --loaddtd |
    --dtdattr | --stream | --walker |
    --pattern PATTERNVALUE |
    --relaxng SCHEMA |
    --schema SCHEMA |
    --schematron SCHEMA | --c14n |
    --c14n11 | --exc-c14n | --pedantic | --sax |
    --sax1 | --oldxml10] {XML-FILE(S)... | -}</code></pre><h2>DESCRIPTION</h2>
<p>The <b>xmllint</b> program parses one or more XML files, specified on the command line as <i>XML-FILE</i> (or the standard input if the filename provided is <b>-</b> ). It prints various types of output, depending upon the options selected. It is useful for detecting errors both in XML code and in the XML parser itself.</p>
<p><b>xmllint</b> is part of the libxml2 library.</p> <h2>VALIDATION OPTIONS</h2>
<p>Options enabling validation.</p>
<p><b>--dtdvalid </b><b></b><i>URL</i></p>
<p>Use the DTD specified by an <i>URL</i> for validation.</p>
<p><b>--dtdvalidfpi </b><b></b><i>FPI</i></p>
<p>Use the DTD specified by a Formal Public Identifier <i>FPI</i> for validation, note that this will require a catalog exporting that Formal Public Identifier to work.</p>
<p><b>--relaxng </b><b></b><i>SCHEMA</i></p>
<p>Use RelaxNG file named <i>SCHEMA</i> for validation.</p>
<p><b>--schema </b><b></b><i>SCHEMA</i></p>
<p>Use a W3C XML Schema file named <i>SCHEMA</i> for validation.</p>
<p><b>--schematron </b><b></b><i>SCHEMA</i></p>
<p>Use a Schematron file named <i>SCHEMA</i> for validation.</p>
<p><b>--valid</b></p>
<p>Determine if the document is a valid instance of the included Document Type Definition (DTD). A DTD to be validated against also can be specified at the command line using the <b>--dtdvalid</b> option. By default, <b>xmllint</b> also checks to determine if the document is well-formed.</p>
<p><b>--strict-namespace</b></p>
<p>Return an error if the document is well-formed, but has namespace errors. This enforces namespace-well-formedness.</p> <h2>PARSER OPTIONS</h2>
<p>The following options set the respective parser options.</p>
<p><b>--dtdattr</b></p>
<p>Fetch external DTD and populate the tree with inherited attributes. Implies <b>--loaddtd</b>.</p>
<p><b>--huge</b></p>
<p>Ignore some hardcoded parser limits.</p>
<p><b>--loaddtd</b></p>
<p>Fetch an external DTD and external parameter entities.</p>
<p><b>--max-ampl </b><b></b><i>INTEGER</i></p>
<p>Set the maximum amplification factor which protects against exponential entity expansion (&quot;billion laughs&quot;). The default value is 5. Documents making heavy use of entity expansion may require a higher value.</p>
<p><b>--noblanks</b></p>
<p>Drop &quot;ignorable&quot; blank spaces. This option is unreliable and shouldn't be used.</p>
<p><b>--nocatalogs</b></p>
<p>Do not use any catalogs.</p>
<p><b>--nocdata</b></p>
<p>Substitute CDATA section by equivalent text nodes.</p>
<p><b>--nodefdtd</b></p>
<p>Do not set default HTML doctype (parser option HTML_PARSE_NODEFDTD).</p>
<p><b>--noenc</b></p>
<p>Ignore encoding declaration (parser option XML_PARSE_IGNORE_ENC).</p>
<p><b>--noent</b></p>
<p>Substitute entity values for entity references. By default, <b>xmllint</b> leaves entity references in place. This enables loading of external DTDs and entities.</p>
<p><b>--nofixup-base-uris</b></p>
<p>Don't fix xml:base URIs when processing XIncludes (parser option XML_PARSE_NOBASEFIX).</p>
<p><b>--nonet</b></p>
<p>Do not use the Internet to fetch DTDs or entities. Has no effect with libxml2 2.15 or later.</p>
<p><b>--nowarning</b></p>
<p>Do not emit warnings from the parser and/or validator.</p>
<p><b>--nsclean</b></p>
<p>Remove redundant namespace declarations.</p>
<p><b>--oldxml10</b></p>
<p>Use deprecated parsing rules before XML 1.0, 5th edition.</p>
<p><b>--pedantic</b></p>
<p>Enable additional warnings.</p>
<p><b>--recover</b></p>
<p>Output any parsable portions of an invalid document. Exact behavior is unspecified. Use of this option is discouraged.</p>
<p><b>--xinclude</b></p>
<p>Do XInclude processing.</p> <h2>MISCELLANEOUS OPTIONS</h2>
<p>Options that don't fall in another category.</p>
<p><b>--catalogs</b></p>
<p>Use the SGML catalog(s) from <b>SGML_CATALOG_FILES</b>. XML catalogs are loaded by default.</p>
<p><b>--dropdtd</b></p>
<p>Remove DTD after parsing.</p>
<p><b>--html</b></p>
<p>Use the HTML parser.</p>
<p><b>--path &quot;</b><b></b><i>PATH(S)</i><b>&quot;</b></p>
<p>Use the (space- or colon-separated) list of filesystem paths specified by <i>PATHS</i> to load DTDs or entities. Enclose space-separated lists by quotation marks.</p>
<p><b>--quiet</b></p>
<p>Don't print informational messages to stderr.</p>
<p><b>--sax</b></p>
<p>Print SAX callbacks for debugging. Can be used for streaming DTD and Schema validation when used with <b>--noout</b>.</p>
<p><b>--shell</b></p>
<p>Run a navigating shell. Details on available commands in shell mode are below (see the section called “SHELL COMMANDS”).</p>
<p><b>--stream</b></p>
<p>Use streaming API - useful when used in combination with <b>--relaxng</b> or <b>--valid</b> options for validation of files that are too large to be held in memory.</p>
<p><b>--version</b></p>
<p>Display the version of libxml2 used.</p> <h2>OUTPUT OPTIONS</h2>
<p>Options controlling output. Except for <b>--noout</b> these have no effect in SAX or stream mode.</p>
<p><b>--compress</b></p>
<p>Turn on <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1) compression of output.</p>
<p><b>--c14n</b>, <b>--c14n11</b>, <b>--exc-c14n</b></p>
<p>Use the W3C XML Canonicalisation (C14N) to serialize the result of parsing to stdout. It keeps comments in the result.</p>
<p><b>--encode </b><b></b><i>ENCODING</i></p>
<p>Output in the given encoding. Note that this works for full document not fragments or result from XPath queries.</p>
<p><b>--format</b></p>
<p>Reformat and reindent the output. The <b>XMLLINT_INDENT</b> environment variable controls the indentation. The default value is two spaces &quot; &quot;).</p><p>Especially in the absence of a DTD, this feature has never worked reliably and is fundamentally broken.</p> <p><b>--noout</b></p>
<p>Suppress output. By default, <b>xmllint</b> outputs the result tree.</p>
<p><b>--output </b><b></b><i>FILE</i></p>
<p>Define a file path where <b>xmllint</b> will save the result of parsing. Usually the programs build a tree and save it on stdout, with this option the result XML instance will be saved onto a file.</p>
<p><b>--pretty </b><b></b><i>INTEGER</i></p>
<p>Value 0 means no formatting, 1 means XML_SAVE_FORMAT (same as --format), 2 means XML_SAVE_WSNONSIG.</p>
<p><b>--xmlout</b></p>
<p>Used in conjunction with <b>--html</b>. Usually when HTML is parsed the document is saved with the HTML serializer. But with this option the resulting document is saved with the XML serializer. This is primarily used to generate XHTML from HTML input.</p> <h2>DEBUG OPTIONS</h2>
<p>The following options can be used to debug the libxml2 library. Behavior of these options may change without notice.</p>
<p><b>--auto</b></p>
<p>Generate a small document for testing purposes.</p>
<p><b>--copy</b></p>
<p>Test the internal copy implementation.</p>
<p><b>--debug</b></p>
<p>Parse a file and output an annotated tree of the in-memory version of the document.</p>
<p><b>--insert</b></p>
<p>Test for valid insertions. DEPRECATED: This feature will be removed.</p>
<p><b>--load-trace</b></p>
<p>Display all the documents loaded during the processing to stderr.</p>
<p><b>--maxmem </b><b></b><i>NNBYTES</i></p>
<p>Test the parser memory support. <i>NNBYTES</i> is the maximum number of bytes the library is allowed to allocate. This can also be used to make sure batch processing of XML files will not exhaust the virtual memory of the server running them.</p>
<p><b>--memory</b></p>
<p>Parse from memory.</p>
<p><b>--nocompact</b></p>
<p>Do not generate compact text nodes (parser option XML_PARSE_COMPACT). Only for debugging.</p>
<p><b>--nodict</b></p>
<p>Don't use dictionaries (parser option XML_PARSE_NODICT). Only for debugging.</p>
<p><b>--noxincludenode</b></p>
<p>Do XInclude processing but do not generate XInclude start and end nodes.</p>
<p><b>--pattern </b><b></b><i>PATTERNVALUE</i></p>
<p>Used to exercise the pattern recognition engine, which can be used with the reader interface to the parser. It allows to select some nodes in the document based on an XPath (subset) expression. Used for debugging.</p>
<p><b>--postvalid</b></p>
<p>Validate after parsing has completed.</p>
<p><b>--push</b></p>
<p>Use the push mode of the parser.</p>
<p><b>--repeat</b></p>
<p>Repeat 100 times, for timing or profiling.</p>
<p><b>--sax1</b></p>
<p>Use deprecated SAX1 interface (only for debugging).</p>
<p><b>--timing</b></p>
<p>Output information about the time it takes <b>xmllint</b> to perform the various steps.</p>
<p><b>--walker</b></p>
<p>Test the walker module, which is a reader interface but for a document tree, instead of using the reader API on an unparsed document it works on an existing in-memory tree. Used for debugging.</p>
<p><b>--xpath &quot;</b><b></b><i>XPath_expression</i><b>&quot;</b></p>
<p>Run an XPath expression given as argument and print the result. In case of a nodeset result, each node in the node set is serialized in full in the output. In case of an empty node set the &quot;XPath set is empty&quot; result will be shown and exit code 11 will be returned..</p> <h2>SHELL COMMANDS</h2>
<p><b>xmllint</b> offers an interactive shell mode invoked with the <b>--shell</b> command. Available commands in shell mode include (in alphabetical order):</p>
<p><b>base</b></p>
<p>Display XML base of the node.</p>
<p><b>bye</b></p>
<p>Leave the shell.</p>
<p><b>cat </b><b></b><i>NODE</i></p>
<p>Display the given node or the current one.</p>
<p><b>cd </b><b></b><i>PATH</i></p>
<p>Change the current node to the given path (if unique) or root if no argument is given.</p>
<p><b>dir </b><b></b><i>PATH</i></p>
<p>Dumps information about the node (namespace, attributes, content).</p>
<p><b>du </b><b></b><i>PATH</i></p>
<p>Show the structure of the subtree under the given path or the current node.</p>
<p><b>exit</b></p>
<p>Leave the shell.</p>
<p><b>help</b></p>
<p>Show this help.</p>
<p><b>load </b><b></b><i>FILENAME</i></p>
<p>Load a new document with the given filename.</p>
<p><b>ls </b><b></b><i>PATH</i></p>
<p>List contents of the given path or the current directory.</p>
<p><b>pwd</b></p>
<p>Display the path to the current node.</p>
<p><b>quit</b></p>
<p>Leave the shell.</p>
<p><b>save </b><b></b><i>FILENAME</i></p>
<p>Save the current document to the given filename or to the original name.</p>
<p><b>validate</b></p>
<p>Check the document for errors.</p>
<p><b>write </b><b></b><i>FILENAME</i></p>
<p>Write the current node to the given filename.</p> <h2>ENVIRONMENT</h2>
<p><b>SGML_CATALOG_FILES</b></p>
<p>SGML catalog behavior can be changed by redirecting queries to the user's own set of catalogs. This can be done by setting the <b>SGML_CATALOG_FILES</b> environment variable to a list of catalogs. An empty one should deactivate loading the default catalog.</p>
<p><b>XML_CATALOG_FILES</b></p>
<p>XML catalog behavior can be changed by redirecting queries to the user's own set of catalogs. This can be done by setting the <b>XML_CATALOG_FILES</b> environment variable to a space-separated list of catalogs. Use percent-encoding to escape spaces or other characters. An empty variable should deactivate loading the default catalog.</p>
<p><b>XML_DEBUG_CATALOG</b></p>
<p>Setting the environment variable <b>XML_DEBUG_CATALOG</b> to <i>non-zero</i> using the <b>export</b> command outputs debugging information related to catalog operations.</p>
<p><b>XMLLINT_INDENT</b></p>
<p>Setting the environment variable <b>XMLLINT_INDENT</b> controls the indentation. The default value is two spaces &quot; &quot;.</p> <h2>DIAGNOSTICS</h2>
<p><b>xmllint</b> return codes provide information that can be used when calling it from scripts.</p>
<p><b>0</b></p>
<p>No error</p>
<p><b>1</b></p>
<p>Unclassified</p>
<p><b>2</b></p>
<p>Error in DTD</p>
<p><b>3</b></p>
<p>Validation error</p>
<p><b>4</b></p>
<p>Document isn't well-formed or couldn't be read</p>
<p><b>5</b></p>
<p>Error in schema compilation</p>
<p><b>6</b></p>
<p>Error writing output</p>
<p><b>7</b></p>
<p>Error in pattern (generated when <b>--pattern</b> option is used)</p>
<p><b>9</b></p>
<p>Out of memory error</p>
<p><b>10</b></p>
<p>XPath evaluation error</p>
<p><b>11</b></p>
<p>XPath result is empty</p> <h2>SEE ALSO</h2>
<p>More information can be found in the libxml2 repo at <b>https://gitlab.gnome.org/GNOME/libxml2</b></p> <h2>AUTHORS</h2>
<p><b>John Fleck</b> &lt;jfleck@inkstain.net&gt;</p>

<p><b>Ziying Sherwin</b> &lt;sherwin@nlm.nih.gov&gt;</p>

<p><b>Heiko Rupp</b> &lt;hwr@pilhuhn.de&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001, 2004</p>
