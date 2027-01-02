---
title: "saxonb-xquery(1)"
name: "saxonb-xquery"
section: "1"
letter: "s"
url: "/docs/linux/man/1-saxonb-xquery/"
description: "saxonb-xquery – command line XQuery processor"
---

<p>saxonb-xquery – command line XQuery processor</p> <h2>SYNOPSIS</h2>
<pre><code>saxonb-xquery [OPTION...] QUERYFILE [NAME=VALUE...]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>saxonb-xquery</b> command. This page was written for the Debian(TM) distribution because the original program does not have a manual page. Still, it has HTML documentation which is shipped in the libsaxonb-java-doc package.</p>
<p><b>saxonb-xquery</b> is a command line wrapper around the Saxon-B XSLT and XQuery processor. Using <b>saxonb-xquery</b> you can evaluate <i>XQuery</i> queries directly from the command line. Internally, <b>saxonb-xquery</b> is a wrapper around the Java class <b>net.sf.saxon.Query</b> implemented by Saxon-B.</p>
<p><b>saxonb-xquery</b> should be invoked passing a (required) filename containing the XQuery query to be evaluated; the special filename &quot;-&quot; can be given to require reading the query from standard input.</p>
<p>Before the query filename a list of options can be given, see below.</p> <h3>Parameters</h3>
<p>At the end of the command line, a list of <i>parameters</i> can be given. Parameters are passed using the syntax <i>NAME</i>=<i>VALUE</i>, to specify parameters´ names and values.</p>
<p>A parameter name prefixed with &quot;+&quot; (plus sign) will be interpreted as a <i>filesystem path parameter</i> If the path points to a single file, that file will be parsed as XML and its document node will be passed as the parameter value. If the path points to a directory, all directly contained files will be parsed as XML files, and the sequence of their document nodes will be passed as the parameter value.</p>
<p>A parameter name prefixed with &quot;!&quot; (exclamation mark) will be interpted as a output/serialization parameter. See the specifications of XQuery and XSLT 2.0 for more information on output/serialization parameters.</p>
<p>To pass parameters belonging to the non-null namespace, the syntax {<i>uri</i>}<i>localname</i>=<i>value</i> is provided.</p>
<p>Parameters will be visible as external variables during query evaluation, provided they have been declared in the query prolog. See the XQuery specification for more information on variables and their declarations.</p> <h2>OPTIONS</h2>
<p>A summary of supported options is included below. Options can be passed in any order.</p>
<p>We first report the options which are shared by <b>saxonb-xquery</b> and <b>saxonb-xslt</b>, then those specific to <b>saxonb-xquery</b> (or which have a different semantics).</p>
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
<p>Display a help message and exit.</p> <h3>Options specific to saxonb-xquery</h3>
<p><b>-mr:</b><b></b><i>classname</i></p>
<p>Use the specified class as a ModuleURIResolver to resolve query module URIs. The class must implement net.sf.saxon.query.ModuleURIResolver.</p>
<p><b>-o</b>:<i>filename</i></p>
<p>Send the query output to the specified filename. If not specified the output will be sent to standard output. See also <b>-wrap</b>.</p>
<p><b>-pipe</b>: {[push] | [pull]}</p>
<p>Internally, execute query in push or pull mode. Mainly for testing purposes. Push mode is usually faster when intermediate tree are constructed in memory. Default: push.</p>
<p><b>-projection</b>: {[on] | [off]}</p>
<p>Enable or disable document projection, i.e. the ability to throw away tree parts which will not be accessed by a query. Saxon-SA only.</p>
<p><b>-s</b>: {[<i>file</i>] | [<i>URI</i>]}</p>
<p>Read document input from the specified filename (&quot;-&quot; can be given to read from standard input). The read document will be available to the query as the context node. <b>-u</b> affects how filename is interpreted.</p>
<p><b>-wrap</b>: {[on] | [off]}</p>
<p>Enable or disable wrapping of query result in a XML structure which makes explicit the kind of each output node or atomic value. For example free-standing attributes will be wrapped in an explicit XML element stating that they are attributes. When this is off, the query output will be wrapped only using a document node; in such a setting is possible that output parts, such as free-standing attributes, can´t be serialized. Default: off.</p> <h2>SEE ALSO</h2>
<p>saxonb-xslt (1), XQuery 1.0: An XML Query Language (W3C Recommendation).</p>
<p>This program is fully documented by the HTML documentation of Saxon, available in the libsaxon-java-doc Debian package.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Stefano Zacchiroli &lt;zack@debian.org&gt; for the Debian(TM) system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 or any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008 Stefano Zacchiroli</p>
