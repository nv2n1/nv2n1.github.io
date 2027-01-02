---
title: "swish++.conf(5)"
name: "swish-conf"
section: "5"
letter: "s"
url: "/docs/linux/man/5-swish-conf/"
description: "swish++.conf – SWISH++ configuration file format"
---

<p>swish++.conf – SWISH++ configuration file format</p> <h2>DESCRIPTION</h2>
<p>The configuration file format used by SWISH++ consists of three types of lines: blank lines, comments, and variable definitions.</p> <h3>Blank lines</h3>
<p>Blank lines, or lines consisting entirely of whitespace, are ignored.</p> <h3>Comments</h3>
<p>Comments start with the # character and continue up to and including the end of the line. While leading whitespace is permitted, <b>comments are treated as such only if they are on lines by themselves</b>.</p> <h3>Variable definitions</h3>
<p>Variable definition lines are of the form:</p>
 <pre><i>variable_name argument(s)</i>
</pre> 
<p>where <i>variable_name</i> is a member of one of the types described in the remaining sections, and <i>argument(s)</i> are specific to every variable name. For <i>variable_name</i>, case is irrelevant.</p> <h3>Boolean variables</h3>
<p>Variables of this type take one argument that must be one of: f, false, n, no, off, on, t, true, y, or yes. Case is irrelevant. Variables of this type are: <b>AssociateMeta</b>, <b>ExtractFilter</b>, <b>FollowLinks</b>, <b>Incremental</b>, <b>LaunchdCooperation</b>, <b>RecurseSubdirs</b>, <b>SearchBackground</b>, <b>StemWords</b>, and <b>StoreWordPositions</b>.</p> <h3>Enumeration variables</h3>
<p>Variables of this type are just like string variables (see below) except that the argument <i>must</i> be one of a set of pre-determined values. Case is irrelevant. Variables of this type are: <b>ResultsFormat</b> and <b>SearchDaemon</b>. <b>ResultsFormat</b> must be either: classic or XML. <b>SearchDaemon</b> must be one of: none, tcp, unix, or both.</p> <h3>Filter variables</h3>
<p>Variables of this type are of the form:</p>
 <pre><i>pattern command</i>
</pre> 
<p>where <i>pattern</i> is a shell pattern (regular expression) and <i>command</i> is the command-line to execute the filter.</p>
<p>Within a command, there are a few % substitutions that are done at run-time:</p>
 <dl> 
<dt><b>b</b></dt> 
<dd>Basename of filename.</dd> 
<dt><b>B</b></dt> 
<dd>Basename minus last extension.</dd> 
<dt><b>e</b></dt> 
<dd>Extension of filename.</dd> 
<dt><b>E</b></dt> 
<dd>Second-to-last extension of filename.</dd> 
<dt><b>f</b></dt> 
<dd>Entire filename.</dd> 
<dt><b>F</b></dt> 
<dd>Filename minus last extension.</dd>
</dl> <p>That is: the % and one character immediately after it are substituted as described in the above table. Substituted filenames are skipped past and not rescanned for more substitutions, but the remainder of the command is. To use a literal % or @, simply double it. (For more on filter variables, see FILTERS below.)</p>
<p>Variables of this type are: <b>FilterAttachment</b> and <b>FilterFile</b>.</p> <h3>Integer variables</h3>
<p>Variables of this type take one numeric argument. A special string of infinity is taken to mean ``the largest possible integer value.'' Case is irrelevant. Variables of this type are: <b>FilesReserve</b>, <b>ResultsMax</b>, <b>SocketQueueSize</b>, <b>SocketTimeout</b>, <b>ThreadsMax</b>, <b>ThreadsMin</b>, <b>ThreadTimeout</b>, <b>TitleLines</b>, <b>Verbosity</b>, <b>WordFilesMax</b>, <b>WordPercentMax</b>, <b>WordsNear</b>, and <b>WordThreshold</b>.</p>
<p>For <b>WordThreshold</b>, only the super-user can specify a value larger than the compiled-in default.</p> <h3>Percentage variables</h3>
<p>Variables of this type are like integer variables except that if an optional trailing percent sign (%) is present, the value is taken to be a percentage rather than an absolute number. Variables of this type are: <b>FilesGrow</b>.</p> <h3>String variables</h3>
<p>Variables of this type take one argument that is the remainder of the line minus leading and trailing whitespace. To preserve whitespace, surround the argument in either single or double quotes. The quotes themselves are stripped from the argument, but only if they match. Variables of this type are: <b>ExtractExtension</b>, <b>Group</b>, <b>IndexFile</b>, <b>PidFile</b>, <b>ResultSeparator</b>, <b>SocketFile</b>, <b>StopWordFile</b>, <b>TempDirectory</b>, and <b>User</b>.</p> <h3>Set variables</h3>
<p>Variables of this type take one or more arguments separated by whitespace. Variables of this type are: <b>ExcludeClass</b>, <b>ExcludeFile</b>, <b>ExtractFile</b>, and <b>ExcludeMeta</b>.</p> <h3>Other variables</h3>
<p>Variables of this type are: <b>IncludeFile</b>, <b>IncludeMeta</b>, and <b>SocketAddress</b>.</p>
<p>An <b>IncludeFile</b> configuration file line is of the form:</p>
 <pre><i>module_name</i> <i>pattern ...</i>
</pre> 
<p>where <i>module_name</i> is the name of the module (case is irrelevant) to handle the indexing of the filename <i>pattern</i>s that follow. Module names are: text (plain text), HTML (HTML and XHTML), ID3 (ID3 tags), LaTeX (LaTeX source), Mail (mail and news messages), Man (Unix manual pages), and RTF (Rich Text Format).</p>
<p>An <b>IncludeMeta</b> configuration file line is of the form:</p>
 <pre>name<b>[</b>=<i>new_name</i><b>]</b> <i>...</i>
</pre> 
<p>It is like a set variable except arguments may optionally be followed by reassignments. For example, a value of:</p>
 <pre>adr=address
</pre> 
<p>says to include and index the words associated with the meta name adr, but to store the name as address in the generated index file so that queries would use address rather than adr.</p>
<p>A <b>SocketAddress</b> configuration file line is of the form:</p>
 <pre><b>[</b> <i>host</i> : <b>]</b> <i>port</i>
</pre> 
<p>that is: an optional host and colon followed by a port number. The <i>host</i> may be one of a host name, an IPv4 address (in dot-decimal notation), an IPv6 address (in colon notation) if supported by the operating system, or the * character meaning ``any IP address.'' Omitting the <i>host</i> and colon also means ``any IP address.''</p> <h2>FILTERS</h2> <h3>Filtering files</h3>
<p>Via the <b>FilterFile</b> configuration file variable, files matching patterns can be filtered prior to indexing or extraction. For example, to uncompress bzip2'd, gzip'd, and compress'd files prior to indexing or extraction, the <b>FilterFile</b> variable lines in a configuration file would be:</p>
 <pre>FilterFile *.bz2  bunzip2 -c %f &gt; @%F
FilterFile *.gz   gunzip -c %f &gt; @%F
FilterFile *.Z    uncompress -c %f &gt; @%F
</pre> 
<p>Given that, a filename such as foo.txt.gz would become foo.txt. If files having txt extensions should be indexed, then it will be. Note that the command on the <b>FilterFile</b> line must <i>not</i> simply be:</p>
 <pre>gunzip @%f				# WRONG!
</pre> 
<p>because gunzip will <i>replace</i> the compressed file with the uncompressed one.</p>
<p>Here's an example to convert PDF to plain text for indexing using the <b><a href="/docs/linux/man/1-xpdf/">xpdf</a></b>(1) package's pdftotext command:</p>
 <pre>FilterFile *.pdf  pdftotext %f @%F.txt
</pre> 
<p>A file can be filtered more than once prior to indexing or extraction, i.e., filters can be ``chained'' together. For example, if the uncompression and PDF examples shown above are used together, compressed PDF files will also be indexed or extracted, i.e., filenames ending with one of .pdf.bz2, .pdf.gz, or .pdf.Z double extensions.</p>
<p>Note, however, that just because a filename has an extension for which a filter has been specified does <i>not</i> mean that a file will be filtered and subsequently indexed or extracted. When <b>index++</b> or <b>extract++</b> encounters a file having an extension for which a filter has been specified, it performs the filename substitution(s) on it first to determine what the target filename would be. If the extension of <i>that</i> filename should be indexed or extracted (because it is among the set of extensions specified with either the <b>-e</b> or <b>--pattern</b> options or the <b>IncludeFile</b> variable or is not among the set specified with either the <b>-E</b> or <b>--no-pattern</b> options or the <b>ExcludeFile</b> variable), <i>then</i> the filter(s) are executed to create it.</p> <h3>Filtering attachments</h3>
<p>Via the <b>FilterAttachment</b> configuration file variable, e-mail attachments whose MIME types match particular patterns can be filtered and thus indexed. An attachment is written to a temporary file by itself (after having been base-64 decoded, if necessary) and a filter command is called on that file.</p>
<p>For example, to convert a PDF attachment to plain text so it can be indexed, the <b>FilterAttachment</b> variable line in a configuration file would be:</p>
 <pre>FilterAttachment application/pdf    pdftotext %f @%F.txt
</pre> 
<p>MIME types <i>must</i> be specified entirely in lower case. Patterns can be useful for MIME types. For example:</p>
 <pre>FilterAttachment application/*word  extract++ -f %f &gt; @%F.txt
</pre> 
<p>can be used regardless of whether the MIME type is application/msword (the official MIME type for Microsoft Word documents) or application/vnd.ms-word (an older version).</p>
<p>The MIME types that are built into <b><a href="/docs/linux/man/1-index/">index++</a></b>(1) are: text/plain, text/enriched (but only if the RTF module is compiled in), text/html (but only if the HTML module is compiled in), text/*vcard, message/rfc822, multipart/<i>something</i> (where <i>something</i> is one of: alternative, mixed, or parallel). <b>FilterAttachment</b> variable lines can override the handling of the built-in MIME types.</p>
<p>Unlike file filters, attachment filters <i>must</i> convert directly to plain text and can not be ``chained'' together. (This restriction exists because there is no way to know what any intermediate MIME types would be to apply more filters.)</p> <h2>SEE ALSO</h2>
<p><b>bzip</b>(1), <b><a href="/docs/linux/man/1-compress/">compress</a></b>(1), <b>extract++</b>(1), <b><a href="/docs/linux/man/1-gunzip/">gunzip</a></b>(1), <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-index/">index++</a></b>(1), <b><a href="/docs/linux/man/1-pdftotext/">pdftotext</a></b>(1), <b>search++</b>(1), <b><a href="/docs/linux/man/1-uncompress/">uncompress</a></b>(1), <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7)</p>
<p>Nathaniel S. Borenstein. ``The text/enriched MIME Content-type,'' <i>Request for Comments 1563</i>, Network Working Group of the Internet Engineering Task Force, January 1994.</p>
<p>David H. Crocker. ``Standard for the Format of ARPA Internet Text Messages,'' <i>Request for Comments 822</i>, Department of Electrical Engineering, University of Delaware, August 1982.</p>
<p>Frank Dawson and Tim Howes. ``vCard MIME Directory Profile,'' <i>Request for Comments 2426</i>, Network Working Group of the Internet Engineering Task Force, September 1998.</p>
<p>Ned Freed and Nathaniel S. Borenstein. ``Multipurpose Internet Mail Extensions (MIME) Part One: Format of Internet Message Bodies,'' <i>Request for Comments 2045</i>, RFC 822 Extensions Working Group of the Internet Engineering Task Force, November 1996.</p>
<p>International Standards Organization. ``ISO/IEC 9945-2: Information Technology -- Portable Operating System Interface (POSIX) -- Part 2: Shell and Utilities,'' 1993.</p>
<p>Steven Pemberton, et al. <i>XHTML 1.0: The Extensible HyperText Markup Language</i>, World Wide Web Consortium, January 2000.</p> <h2>AUTHOR</h2>
<p>Paul J. Lucas &lt;<i>pauljlucas@mac.com</i>&gt;</p>
