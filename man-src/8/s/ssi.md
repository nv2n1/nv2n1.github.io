---
title: "ssi(8)"
name: "ssi"
section: "8"
letter: "s"
url: "/docs/linux/man/8-ssi/"
description: "ssi – Server-Side-Includes CGI program"
---

<p><code>ssi</code> – Server-Side-Includes CGI program</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ssi</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This is an external CGI program that provides the same functionality as the built-in server-side-includes feature in many HTTP daemons. It is written for use with thttpd(8) and merecat(8), but should be easy to adapt to other systems.</p>
<p>There are two ways to use this; the modern way of using a <code>.shtml</code> pattern in merecat.conf(5) to trigger the SSI script, which requires enabling the SSI module. Then there is the traditional thttpd(8) approach. We start with the relevant settings needed in <code>merecat.conf</code>:</p> <pre>ssi {
    enabled = true
    pattern = &quot;**.shtml&quot;	# default
    cgi-path = &quot;cgi-bin/ssi&quot;    # default, web server root is used
}</pre> <p>The traditional <code>thttpd</code> way runs ssi as a simple CGI script, which requires placing the ssi binary in the web server CGI area, and enabling CGI. Then set up URLs with the path to the document to parse as the &quot;pathinfo&quot;. That's the part of the URL that comes after the CGI program name. For example, if the URL to this program is:</p> <pre>    http://www.acme.com/cgi-bin/ssi

</pre><p>and the url for the document is:</p><pre>    http://www.acme.com/users/wecoyote/doc.html

</pre><p>then the compound URL would be:</p><pre>    http://www.acme.com/cgi-bin/ssi/users/wecoyote/doc.html

</pre> <h2>INCLUDE FORMAT</h2>
<p>The format description below is adapted from ⟨http://hoohoo.ncsa.uiuc.edu/docs/tutorials/includes.html⟩.</p>
<p>All directives are formatted as SGML comments within the document. This is in case the document should ever find itself in the client's hands unparsed. Each directive has the following format:</p> <pre>    &lt;!--#command tag1=&quot;value1&quot; tag2=&quot;value2&quot; --&gt;

</pre><p><i>Note:</i> the lack of space between the initial HTML comment start and the #command. This is explicitly stated in the standard and strictly enforced by all web servers implementing SSI.</p><p>Each command takes different arguments, most only accept one tag at a time. Here is a breakdown of the commands and their associated tags:</p>
<dl> 
<dt><code>config</code></dt> 
<dd>The config directive controls various aspects of the file parsing. There are two valid tags: <dl> 
<dt><code>timefmt</code></dt> 
<dd>gives the server a new format to use when providing dates. This is a string compatible with the <a href="/docs/linux/man/3-strftime/">strftime</a>(3) library call.</dd> 
<dt><code>sizefmt</code></dt> 
<dd>determines the formatting to be used when displaying the size of a file. Valid choices are bytes, for a formatted byte count (formatted as 1,234,567), or abbrev for an abbreviated version displaying the number of kilobytes or megabytes the file occupies.</dd> 
<dt><code>errmsg</code></dt> 
<dd>overrides the default; &quot;[an error occurred while processing this directive]&quot;</dd> </dl> </dd> 
<dt><code>include</code></dt> 
<dd>Inserts the text of another document into the parsed document. The inserted file is parsed recursively, so it can contain server-side-include directives too. This command accepts two tags: <dl> 
<dt><code>virtual</code></dt> 
<dd>Gives a virtual path to a document on the server.</dd> 
<dt><code>file</code></dt> 
<dd>Gives a pathname relative to the current directory. ../ cannot be used in this pathname, nor can absolute paths be used.</dd> </dl> </dd> 
<dt><code>echo</code></dt> 
<dd>Prints the value of one of the include variables (defined below). Any dates are printed subject to the currently configured timefmt. The only valid tag to this command is var, whose value is the name of the variable you wish to echo.</dd> 
<dt><code>fsize</code></dt> 
<dd>prints the size of the specified file, subject to the sizefmt parameter to the config command. Valid tags are the same as with the include command.</dd> 
<dt><code>flastmod</code></dt> 
<dd>prints the last modification date of the specified file, subject to the formatting preference given by the timefmt parameter to config. Valid tags are the same as with the include command.</dd>
</dl> <h2>VARIABLES</h2>
<p>A number of variables are made available to parsed documents. In addition to the CGI variable set, the following variables are made available:</p>
<dl> 
<dt><code>DOCUMENT_NAME</code></dt> 
<dd>The current filename.</dd> 
<dt><code>DOCUMENT_URI</code></dt> 
<dd>The virtual path to this document (such as /~robm/foo.shtml).</dd> 
<dt><code>QUERY_STRING_UNESCAPED</code></dt> 
<dd>The unescaped version of any search query the client sent.</dd> 
<dt><code>DATE_LOCAL</code></dt> 
<dd>The current date, local time zone. Subject to the timefmt parameter to the config command.</dd> 
<dt><code>DATE_GMT</code></dt> 
<dd>Same as <code>DATE_LOCAL</code> but in Greenwich mean time (GMT).</dd> 
<dt><code>LAST_MODIFIED</code></dt> 
<dd>The last modification date of the current document. Subject to timefmt like the others.</dd>
</dl> <h2>SEE ALSO</h2>
<p>merecat(8), merecat.conf(5), <a href="/docs/linux/man/3-strftime/">strftime</a>(3)</p> <h2>AUTHORS</h2><p>Jef Poskanzer ⟨jef@mail.acme.com⟩ wrote the original for use with <code>thttpd</code>. <br/> Joachim Wiberg ⟨troglobit@gmail.com⟩ added minor features and a trigger in <code>merecat</code> for <code>.shtml</code> pages.</p> <h2>BUGS</h2>
<p>Does not implement all &quot;modern&quot; SSI directives are supported. E.g., <code>exec cgi</code> and <code>exec cmd</code> or any control directives like <code>if, elif, else, endif,</code> etc. Patches and pull-requests are welcome :)</p>
