---
title: "saxonb-xslt(1)"
name: "saxonb-xslt"
section: "1"
letter: "s"
url: "/docs/linux/man/1-saxonb-xslt/"
description: "saxonb-xslt – command line XSLT 2.0 processor"
---

<p>saxonb-xslt – command line XSLT 2.0 processor</p> <h2>SYNOPSIS</h2>
<pre><code>saxonb-xslt [OPTION...] [-s:SOURCEFILE] [-xsl:STYLESHEET] [-o:OUTPUT] [NAME=VALUE...]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>saxonb-xslt</b> command. This page was written for the Debian(TM) distribution because the original program does not have a manual page. Instead, it has HTML documentation which is shipped in the libsaxonb-java-doc package.</p>
<p><b>saxonb-xslt</b> is a command line wrapper around the Saxon-B XSLT and XQuery processor. Using <b>saxonb-xslt</b> you can process XML documents with <i>XSLT 2.0</i> stylesheets directly from the command line. Internally, <b>saxonb-xslt</b> is a wrapper around the Java class <b>net.sf.saxon.Transform</b> implemented by Saxon-B.</p>
<p><b>saxonb-xslt</b> is usually invoked passing the 3 options made explicit in the above synopsis. Usually, those options correspond respectively to the input XML file to be transformed, the XSLT stylesheet describing the desired transformation, and the output file where to save the result. However, the meaning and the need of passing them is affected by a number of other options that can be specified. See the option reference below for more information.</p> <h3>Parameters</h3>
<p>At the end of the command line, a list of <i>parameters</i> can be given. Parameters are passed using the syntax <i>NAME</i>=<i>VALUE</i>, to specify parameters´ names and values.</p>
<p>A parameter name prefixed with &quot;+&quot; (plus sign) will be interpreted as a <i>filesystem path parameter</i> If the path points to a single file, that file will be parsed as XML and its document node will be passed as the parameter value. If the path points to a directory, all directly contained files will be parsed as XML files, and the sequence of their document nodes will be passed as the parameter value.</p>
<p>A parameter name prefixed with &quot;!&quot; (exclamation mark) will be interpted as a output/serialization parameter. See the specifications of XQuery and XSLT 2.0 for more information on output/serialization parameters.</p>
<p>To pass parameters belonging to the non-null namespace, the syntax {<i>uri</i>}<i>localname</i>=<i>value</i> is provided.</p>
<p>Parameters will be visible as global variables during XSLT processing, provided they have been declared with &lt;xsl:param&gt;. evaluation, provided they have been declared in the query prolog. See the XSLT specification for more information on variables and their declarations.</p> <h2>OPTIONS</h2>
<p>A summary of supported options is included below. Options can be passed in any order.</p>
<p>We first report the options which are shared by <b>saxonb-xslt</b> and <b>saxonb-xquery</b>, then those specific to <b>saxonb-xslt</b> (or which have a different semantics).</p>
<p>Some options are flagged as &quot;Saxon-SA only&quot;, such options work only if Saxon-SA is installed. Note that Saxon-SA is a commercial product, as such it is not available in Debian.</p> <h3>Common options</h3>
<p><b>-cr</b>:<i>classname</i></p>
<p>Specify a class to be used for processing collection URIs passed to the <b>collection()</b> function. The class must implement net.sf.saxon.CollectionURIResolver.</p>
<p><b>-dtd</b>: {[on] | [off]}</p>
<p>Enable or disable DTD validation. Default: off.</p>
<p><b>-expand</b>: {[on] | [off]}</p>
<p>When validation is enabled, expand default values in validated documents. This option enables or disables such an expansion. Default: on.</p>
<p><b>-explain</b> [:<i>filename</i>]</p>
<p>Display an execution plan; the output is in XML format. If filename is not given it will be displayed on standard output.</p>
<p><b>-ext</b>: {[on] | [off]}</p>
<p>Enable or disable the ability to invoke external Java functions from query files and stylesheets. Beware that enabling them is a potential security risk when processing untrusted files. Default: off.</p>
<p><b>-l</b>: {[on] | [off]}</p>
<p>Keep (when on) or throw away (when off) line numbers in tress corresponding to source documents. When kept, line numbers can be accessed using the function <b>saxon:line-number()</b>. Default: off.</p>
<p><b>-outval</b>: {[recover] | [fatal]}</p>
<p>When validation is required, set whether validation errors are fatal (when &quot;fatal&quot; is passed) or if they only trigger warnings (when &quot;recover&quot; is). Default: fatal.</p>
<p><b>-p</b>: {[on] | [off]}</p>
<p>Enable or disable usage of the PTreeURIResolver. Saxon-SA only.</p>
<p><b>-r</b>:<i>classname</i></p>
<p>Specify a class to be used for resolving all URIs.</p>
<p><b>-repeat</b>:<i>N</i></p>
<p>Repeat the transformation N times. For benchmarking purposes.</p>
<p><b>-sa</b></p>
<p>Perform Schema-aware processing. Saxon-SA only.</p>
<p><b>-strip</b>: {[all] | [none] | [ignorable]}</p>
<p>Specify whitespace stripping policy for source documents: strip all of them (&quot;all&quot;), strip none of them (&quot;none&quot;), strip ignorable whitespace only (&quot;ignorable&quot;). Default: none.</p>
<p><b>-t</b></p>
<p>Display version, timing, and other debugging information on standard error.</p>
<p><b>-tree</b>: {[tiny] | [linked]}</p>
<p>Select the implementation of the internal tree model: tiny tree model (&quot;tiny&quot;) or linked tree model (&quot;linked&quot;). See the Saxon documentation for more information on the internal tree model. Default: tiny.</p>
<p><b>-T</b> [:<i>classname</i>]</p>
<p>Trace various aspect of the processing; an optional class name can be given to specify a user-chosen tracer. The class must implement net.sf.saxon.trace.TraceListener. The default is a system supplied tracer. This option implies <b>-l</b>.</p>
<p><b>-TJ</b></p>
<p>Enable tracing of external Java method invocation. See <b>-ext</b>.</p>
<p><b>-u</b></p>
<p>Force interpretation of source document names as URI. By default they are considered to be file names, unless they start with &quot;file:&quot; or &quot;http:&quot;.</p>
<p><b>-val</b>: {[strict] | [lax]}</p>
<p>When validation is enabled, choose among &quot;strict&quot; or &quot;lax&quot; validation. Saxon-SA only.</p>
<p><b>-x</b>:<i>classname</i></p>
<p>Specify a class to be used as SAX parser for input documents. The class must implement either org.xml.sax.Parser or org.xml.sax.XMLReader.</p>
<p><b>-xi</b></p>
<p>Apply XInclude processing to all input documents.</p>
<p><b>-xmlversion</b>: {[1.0] | [1.1]}</p>
<p>Choose the XML version for processing input documents. &quot;1.1&quot; must be specified to process XML 1.1 and Namespaces 1.1 constructs. Default: 1.0.</p>
<p><b>-?</b></p>
<p>Display a help message and exit.</p> <h3>Options specific to saxonb-xslt</h3>
<p><b>-a</b></p>
<p>Use the &quot;&lt;?xml-stylesheet ... ?&gt;&quot; processing instruction from the source document to find the stylesheet to be used. This option is not compatible with <b>-xsl</b>.</p>
<p><b>-c</b>:<i>filename</i></p>
<p>Use the compiled stylesheet stored in filename. This option is not compatible with <b>-xsl</b>.</p>
<p><b>-im</b>:<i>modename</i></p>
<p>Use modename as the initial mode used for the transformation. Qualified modes can be specified as &quot;{<i>uri</i>}<i>localname</i>&quot;.</p>
<p><b>-it</b>:<i>templatename</i></p>
<p>Use templatename as the initial named template for the transformation. When this option is used, <b>-xsl</b> is optional.</p>
<p><b>-m</b>:<i>classname</i></p>
<p>Specify a class to be used as the receiver for messages generated by &lt;xsl:message&gt;. The class must implement net.sf.saxon.event.Receiver.</p>
<p><b>-o</b>:<i>path</i></p>
<p>Specify the path to be used for saving generated output. Usually path points to a filename where the main result document will be saved. If not specified such a document will be written to standard output.</p><p>Additional output documents generated using the &lt;xsl:result-document&gt; command uses path as the basename for the &quot;href&quot; attribute of the command. If <b>-o</b> is missing they will be saved relatively to the current working directory.</p>
<p>When <b>-s</b> identifies a directory, also <b>-o</b> should identify one. All the output documents will then be written under such a directory.</p> <p><b>-or</b>:<i>classname</i></p>
<p>Specify a class to be used as the output resolver for the &quot;href&quot; attribute of &lt;xsl:result-document&gt;. The class must implement net.sf.saxon.OutputURIResolver.</p>
<p><b>-s</b>:<i>path</i></p>
<p>Specify the input file or directory. This option is required unless <b>-it</b> has been given. If path points to a filename, that file will be parsed as an XML document and its document node will be the context item at the beginning of the transformation. The special filename &quot;-&quot; can be used to require reading the input document from standard input.</p><p>If path points to a directory all files directly contained in it will be individually transformed. In such a case <b>-o</b> is required. <b>-u</b> affects the intepretation of path.</p> <p><b>-versmsg</b>: {[on] | [off]}</p>
<p>Enable or disable the warning about using an XSLT 2.0 processor (which Saxon-B is) on stylesheets which specify version=&quot;1.0&quot; in their root element. Default: on.</p>
<p><b>-warnings</b>: {[silent] | [recover] | [fatal]}</p>
<p>Set the policy for handling recoverable errors: &quot;silent&quot; for silent recovery, &quot;recover&quot; for recovery with warning output on standard error, &quot;fatal&quot; for no recovery. Default: recover.</p>
<p><b>-xsl</b>:<i>filename</i></p>
<p>Specify the main XSLT stylesheet to be used for the transformation. This option is required unless <b>-a</b> or <b>-c</b> are specified. The special filename &quot;-&quot; can be used to require reading the sylesheet from standard input. <b>-u</b> affects the intepretation of filename.</p>
<p><b>-y</b>:<i>filename</i></p>
<p>Specify a class to be used as SAX parser for stylesheets. The class must implement either org.xml.sax.Parser or org.xml.sax.XMLReader. See also <b>-x</b>.</p> <h2>SEE ALSO</h2>
<p>saxonb-xquery (1), XSL Transformations (XSLT) Version 2.0 (W3C Recommendation).</p>
<p>This program is fully documented by the HTML documentation of Saxon, available in the libsaxon-java-doc Debian package.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Stefano Zacchiroli &lt;zack@debian.org&gt; for the Debian(TM) system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 or any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008 Stefano Zacchiroli</p>
