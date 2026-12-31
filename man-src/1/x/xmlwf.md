---

title: "xmlwf(1)"
name: "xmlwf"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xmlwf/"
description: "xmlwf – Determines if an XML document is well-formed"
---

<p>xmlwf – Determines if an XML document is well-formed</p> <h2>SYNOPSIS</h2>
<pre><code>xmlwf
[OPTIONS] [FILE ...]
xmlwf
-h | --help
xmlwf
-v | --version</code></pre><h2>DESCRIPTION</h2>
<p><b>xmlwf</b> uses the Expat library to determine if an XML document is well-formed. It is non-validating.</p>
<p>If you do not specify any files on the command-line, and you have a recent version of <b>xmlwf</b>, the input file will be read from standard input.</p> <h2>WELL-FORMED DOCUMENTS</h2>
<p>A well-formed document must adhere to the following rules:</p>
<dl> 
<dt>•</dt> 
<dd>The file begins with an XML declaration. For instance, &lt;?xml version=&quot;1.0&quot; standalone=&quot;yes&quot;?&gt;. <i>NOTE</i>: <b>xmlwf</b> does not currently check for a valid XML declaration.</dd> 
<dt>•</dt> 
<dd>Every start tag is either empty (&lt;tag/&gt;) or has a corresponding end tag.</dd> 
<dt>•</dt> 
<dd>There is exactly one root element. This element must contain all other elements in the document. Only comments, white space, and processing instructions may come after the close of the root element.</dd> 
<dt>•</dt> 
<dd>All elements nest properly.</dd> 
<dt>•</dt> 
<dd>All attribute values are enclosed in quotes (either single or double).</dd>
</dl>
<p>If the document has a DTD, and it strictly complies with that DTD, then the document is also considered <i>valid</i>. <b>xmlwf</b> is a non-validating parser -- it does not check the DTD. However, it does support external entities (see the <b>-x</b> option).</p> <h2>OPTIONS</h2>
<p>When an option includes an argument, you may specify the argument either separately (&quot;<b>-d</b> <i>output</i>&quot;) or concatenated with the option (&quot;<b>-d</b><i>output</i>&quot;). <b>xmlwf</b> supports both.</p>
<dl> 
<dt><b>-a</b> <i>factor</i></dt> 
<dd>Sets the maximum tolerated amplification factor for protection against amplification attacks like the billion laughs attack (default: 100.0 for the sum of direct and indirect output and also for allocations of dynamic memory). The amplification factor is calculated as ..  <pre>    amplification := (direct + indirect) / direct
          </pre> <p>.. with regard to use of entities and ..</p>  <pre>    amplification := allocated / direct
          </pre> <p>.. with regard to dynamic memory while parsing. &lt;direct&gt; is the number of bytes read from the primary document in parsing, &lt;indirect&gt; is the number of bytes added by expanding entities and reading of external DTD files, combined, and &lt;allocated&gt; is the total number of bytes of dynamic memory allocated (and not freed) per hierarchy of parsers.</p> <p><i>NOTE</i>: If you ever need to increase this value for non-attack payload, please file a bug report.</p> </dd> 
<dt><b>-b</b> <i>bytes</i></dt> 
<dd>Sets the number of output bytes (including amplification) needed to activate protection against amplification attacks like billion laughs (default: 8 MiB for the sum of direct and indirect output, and 64 MiB for allocations of dynamic memory). This can be thought of as an &quot;activation threshold&quot;. <p><i>NOTE</i>: If you ever need to increase this value for non-attack payload, please file a bug report.</p> </dd> 
<dt><b>-c</b></dt> 
<dd>If the input file is well-formed and <b>xmlwf</b> doesn't encounter any errors, the input file is simply copied to the output directory unchanged. This implies no namespaces (turns off <b>-n</b>) and requires <b>-d</b> to specify an output directory.</dd> 
<dt><b>-d</b> <i>output-dir</i></dt> 
<dd>Specifies a directory to contain transformed representations of the input files. By default, <b>-d</b> outputs a canonical representation (described below). You can select different output formats using <b>-c</b>, <b>-m</b> and <b>-N</b>. <p>The output filenames will be exactly the same as the input filenames or &quot;STDIN&quot; if the input is coming from standard input. Therefore, you must be careful that the output file does not go into the same directory as the input file. Otherwise, <b>xmlwf</b> will delete the input file before it generates the output file (just like running cat &lt; file &gt; file in most shells).</p> <p>Two structurally equivalent XML documents have a byte-for-byte identical canonical XML representation. Note that ignorable white space is considered significant and is treated equivalently to data. More on canonical XML can be found at http://www.jclark.com/xml/canonxml.html .</p> </dd> 
<dt><b>-e</b> <i>encoding</i></dt> 
<dd>Specifies the character encoding for the document, overriding any document encoding declaration. <b>xmlwf</b> supports four built-in encodings: US-ASCII, UTF-8, UTF-16, and ISO-8859-1. Also see the <b>-w</b> option.</dd> 
<dt><b>-g</b> <i>bytes</i></dt> 
<dd>Sets the buffer size to request per call pair to <b>XML_GetBuffer</b> and <b>read</b> (default: 8 KiB).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Prints short usage information on command <b>xmlwf</b>, and then exits. Similar to this man page but more concise.</dd> 
<dt><b>-k</b></dt> 
<dd>When processing multiple files, <b>xmlwf</b> by default halts after the the first file with an error. This tells <b>xmlwf</b> to report the error but to keep processing. This can be useful, for example, when testing a filter that converts many files to XML and you want to quickly find out which conversions failed.</dd> 
<dt><b>-m</b></dt> 
<dd>Outputs some strange sort of XML file that completely describes the input file, including character positions. Requires <b>-d</b> to specify an output file.</dd> 
<dt><b>-n</b></dt> 
<dd>Turns on namespace processing. (describe namespaces) <b>-c</b> disables namespaces.</dd> 
<dt><b>-N</b></dt> 
<dd>Adds a doctype and notation declarations to canonical XML output. This matches the example output used by the formal XML test cases. Requires <b>-d</b> to specify an output file.</dd> 
<dt><b>-p</b></dt> 
<dd>Tells <b>xmlwf</b> to process external DTDs and parameter entities. <p>Normally <b>xmlwf</b> never parses parameter entities. <b>-p</b> tells it to always parse them. <b>-p</b> implies <b>-x</b>.</p> </dd> 
<dt><b>-q</b></dt> 
<dd>Disable reparse deferral, and allow quadratic parse runtime on large tokens (default: reparse deferral enabled).</dd> 
<dt><b>-r</b></dt> 
<dd>Normally <b>xmlwf</b> memory-maps the XML file before parsing; this can result in faster parsing on many platforms. <b>-r</b> turns off memory-mapping and uses normal file IO calls instead. Of course, memory-mapping is automatically turned off when reading from standard input. <p>Use of memory-mapping can cause some platforms to report substantially higher memory usage for <b>xmlwf</b>, but this appears to be a matter of the operating system reporting memory in a strange way; there is not a leak in <b>xmlwf</b>.</p> </dd> 
<dt><b>-s</b></dt> 
<dd>Prints an error if the document is not standalone. A document is standalone if it has no external subset and no references to parameter entities.</dd> 
<dt><b>-t</b></dt> 
<dd>Turns on timings. This tells Expat to parse the entire file, but not perform any processing. This gives a fairly accurate idea of the raw speed of Expat itself without client overhead. <b>-t</b> turns off most of the output options (<b>-d</b>, <b>-m</b>, <b>-c</b>, ...).</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Prints the version of the Expat library being used, including some information on the compile-time configuration of the library, and then exits.</dd> 
<dt><b>-w</b></dt> 
<dd>Enables support for Windows code pages. Normally, <b>xmlwf</b> will throw an error if it runs across an encoding that it is not equipped to handle itself. With <b>-w</b>, <b>xmlwf</b> will try to use a Windows code page. See also <b>-e</b>.</dd> 
<dt><b>-x</b></dt> 
<dd>Turns on parsing external entities. (CAREFUL! This makes xmlwf vulnerable to external entity attacks (XXE).) <p>Non-validating parsers are not required to resolve external entities, or even expand entities at all. Expat always expands internal entities (?), but external entity parsing must be enabled explicitly.</p> <p>External entities are simply entities that obtain their data from outside the XML file currently being parsed.</p> <p>This is an example of an internal entity:</p>  <pre>&lt;!ENTITY vers '1.0.2'&gt;
            </pre> <p>And here are some examples of external entities:</p>  <pre>&lt;!ENTITY header SYSTEM &quot;header-&amp;vers;.xml&quot;&gt;  (parsed)
&lt;!ENTITY logo SYSTEM &quot;logo.png&quot; PNG&gt;         (unparsed)
            </pre> </dd> 
<dt><b>--</b></dt> 
<dd>(Two hyphens.) Terminates the list of options. This is only needed if a filename starts with a hyphen. For example:  <pre>xmlwf -- -myfile.xml
          </pre> <p>will run <b>xmlwf</b> on the file <i>-myfile.xml</i>.</p> </dd>
</dl>
<p>Older versions of <b>xmlwf</b> do not support reading from standard input.</p> <h2>OUTPUT</h2>
<p><b>xmlwf</b> outputs nothing for files which are problem-free. If any input file is not well-formed, or if the output for any input file cannot be opened, <b>xmlwf</b> prints a single line describing the problem to standard output.</p>
<p>If the <b>-k</b> option is not provided, <b>xmlwf</b> halts upon encountering a well-formedness or output-file error. If <b>-k</b> is provided, <b>xmlwf</b> continues processing the remaining input files, describing problems found with any of them.</p> <h2>EXIT STATUS</h2>
<p>For options <b>-v</b>|<b>--version</b> or <b>-h</b>|<b>--help</b>, <b>xmlwf</b> always exits with status code 0. For other cases, the following exit status codes are returned:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>The input files are well-formed and the output (if requested) was written successfully.</dd> 
<dt><b>1</b></dt> 
<dd>An internal error occurred.</dd> 
<dt><b>2</b></dt> 
<dd>One or more input files were not well-formed or could not be parsed.</dd> 
<dt><b>3</b></dt> 
<dd>If using the <b>-d</b> option, an error occurred opening an output file.</dd> 
<dt><b>4</b></dt> 
<dd>There was a command-line argument error in how <b>xmlwf</b> was invoked.</dd>
</dl> <h2>BUGS</h2>
<p>The errors should go to standard error, not standard output.</p>
<p>There should be a way to get <b>-d</b> to send its output to standard output rather than forcing the user to send it to a file.</p>
<p>I have no idea why anyone would want to use the <b>-d</b>, <b>-c</b>, and <b>-m</b> options. If someone could explain it to me, I'd like to add this information to this manpage.</p> <h2>SEE ALSO</h2>
<pre>The Expat home page:                            https://libexpat.github.io/
The W3 XML 1.0 specification (fourth edition):  https://www.w3.org/TR/2006/REC-xml-20060816/
Billion laughs attack:                          https://en.wikipedia.org/wiki/Billion_laughs_attack
      </pre> <h2>AUTHOR</h2>
<p>This manual page was originally written by Scott Bronson &lt;bronson@rinspin.com&gt; in December 2001 for the Debian GNU/Linux system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.1.</p>
