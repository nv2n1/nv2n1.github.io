---

title: "xpath(1)"
name: "xpath"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xpath/"
description: "xpath – a script to query XPath statements in XML documents."
---

<p>xpath – a script to query XPath statements in XML documents.</p> <h2>SYNOPSIS</h2>
<pre><code>xpath [-s suffix] [-p prefix] [-n] [-q] -e query [-e query] ... [file] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>xpath</b> uses the XML::XPath perl module to make XPath queries to any XML document. The XML::XPath module aims to comply exactly to the XPath specification at &quot;http://www.w3.org/TR/xpath&quot; and yet allows extensions to be added in the form of functions.</p>
<p>The script takes any number of XPath pointers and tries to apply them to each XML document given on the command line. If no file arguments are given, the query is done using &quot;STDIN&quot; as an XML document.</p>
<p>When multiple queries exist, the result of the last query is used as context for the next query and only the result of the last one is output. The context of the first query is always the root of the current document.</p> <h2>OPTIONS</h2> <h3><b>-q</b></h3>
<p>Be quiet. Output only errors (and no separator) on stderr.</p> <h3><b>-n</b></h3>
<p>Never use an external DTD, ie. instantiate the XML::Parser module with 'ParseParamEnt =&gt; 0'.</p> <h3><b>-s suffix</b></h3>
<p>Place &quot;suffix&quot; at the end of each entry. Default is a linefeed.</p> <h3><b>-p prefix</b></h3>
<p>Place &quot;prefix&quot; preceding each entry. Default is nothing.</p> <h2>BUGS</h2>
<p>The author of this man page is not very fluant in english. Please, send him (fabien@tzone.org) any corrections concerning this text.</p> <h2>SEE ALSO</h2>
<p>XML::XPath</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is copyright 2000 AxKit.com Ltd. This is free software, and as such comes with NO WARRANTY. No dates are used in this module. You may distribute this module under the terms of either the Gnu GPL, or the Artistic License (the same terms as Perl itself).</p>
<p>For support, please subscribe to the Perl-XML &lt;http://listserv.activestate.com/mailman/listinfo/perl-xml&gt; mailing list at the URL</p>
