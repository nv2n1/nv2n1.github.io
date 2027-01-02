---
title: "WWW(3)"
name: "www"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www/"
description: "WWW – World Wide Web Package"
---

<p>WWW – World Wide Web Package</p> <h2>SYNOPSIS</h2>
<pre><code>extract_description( FILE )
extract_meta( FILE, NAME )
hyperlink( LIST )</code></pre><h2>DESCRIPTION</h2>
<p>This package provides a utility functions for the World Wide Web to extract descriptions of or meta information from files, and hyperlink text.</p> <h2>SUBROUTINES</h2>
<p>The following Perl subroutines are defined and available:</p>
<dl> 
<dt>extract_description( <i>FILE</i> )</dt> 
<dd>Extracts a description from an HTML or plain text file given by the <i>FILE</i> name; <i>FILE</i> should be an absolute path. The first $description::chars (default: 2048) characters are read. If the file ends in one of the extensions htm, html, or shtml, it is presumed to be an HTML file; if the file ends in txt, it is presumed to be a plain text file. Other extensions are not recognized and no description is returned for them.</dd> 
 
<dd>For HTML files, first, if a &lt;META NAME=&quot;description&quot; CONTENT=&quot;...&quot;&gt; or a &lt;META NAME=&quot;DC.description&quot; CONTENT=&quot;...&quot;&gt; (Dublin Core) element is found, then the words specified as the value of the CONTENT attribute is returned as the description.</dd> 
 
<dd>Otherwise, all HTML comments, text between &lt;SCRIPT&gt;, &lt;STYLE&gt;, and &lt;TITLE&gt; tags, and all other HTML tags are stripped. If &lt;AREA ... ALT=&quot;...&quot;&gt; or &lt;IMG ... ALT=&quot;...&quot;&gt; elements are found, then the words specified as the value of the ALT attributes are extracted.</dd> 
 
<dd>Finally, for either HTML or plain text files, at most $description::words (default: 50) are returned.</dd> 
<dt>extract_meta( <i>FILE</i>, <i>NAME</i> )</dt> 
<dd>Extracts the value of the CONTENT attribute from a META element having the given NAME attribute from an HTML file given by the <i>FILE</i> name; <i>FILE</i> should be an absolute path. The file must end in one of the extensions htm, html, or shtml to be considered an HTML file. The first $description::chars (default: 2048) characters are read. The characters are cached between consecutive calls using the same filename.</dd> 
<dt>hyperlink( <i>LIST</i> )</dt> 
<dd>Adds hyperlinks to strings: that is strings that contain substrings that are valid URLs (according to RFC 1630) have the appropriate HTML tags ``wrapped'' around them so that they will be selectable when displayed in a browser. The ftp, gopher, http, https, mailto, news, telnet, and wais URLs are recognized. Example:  </dd>
</dl> <pre>	Read all about it at
	http://www.usatoday.com/
becomes:
	Read all about it at
	&lt;A HREF=&quot;http://www.usatoday.com/&quot;&gt;http://www.usatoday.com/&lt;/A&gt;
</pre> 
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>
<p>Tim Berners-Lee. ``Universal Resource Identifiers in WWW,'' <i>Request for Comments 1630</i>, Network Working Group of the Internet Engineering Task Force, June 1994.</p>
<p>Tim Berners-Lee, Larry Masinter, and Mark McCahill. ``Uniform Resource Locators (URL),'' <i>Request for Comments 1738</i>, Network Working Group, 1994.</p>
<p>Dave Raggett, Arnaud Le Hors, and Ian Jacobs. ``Notes on helping search engines index your Web site,'' <i>HTML 4.0 Specification, Appendix B: Performance, Implementation, and Design Notes</i>, World Wide Web Consortium, April 1998.</p>
<p>--. ``Objects, Images, and Applets: How to specify alternate text,'' <i>HTML 4.0 Specification, §13.8</i>, World Wide Web Consortium, April 1998.</p>
<p>Dublin Core Directorate. ``The Dublin Core: A Simple Content Description Model for Electronic Resources.''</p>
<p>Larry Wall, et al. <i>Programming Perl, 3rd ed.</i>, O'Reilly &amp; Associates, Inc., Sebastopol, CA, 2000.</p> <h2>AUTHOR</h2>
<p>Paul J. Lucas &lt;<i>pauljlucas@mac.com</i>&gt;</p>
