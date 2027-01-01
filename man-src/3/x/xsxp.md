---
title: "xsxp(3)"
name: "xsxp"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xsxp/"
description: "xsxp – eXtremely Simple Xml Parser"
---

<p>xsxp – eXtremely Simple Xml Parser</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require xsxp 1.1</p><p>package require xml</p><p>xsxp::parse xml</p><p>xsxp::fetch pxml path ?part?</p><p>xsxp::fetchall pxml_list path ?part?</p><p>xsxp::only pxml tagname</p><p>xsxp::prettyprint pxml ?chan?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a simple interface to parse XML into a pure-value list. It also provides accessor routines to pull out specific subtags, not unlike DOM access. This package was written for and is used by Darren New's Amazon S3 access package.</p>
<p>This is pretty lame, but I needed something like this for S3, and at the time, TclDOM would not work with the new 8.5 Tcl due to version number problems.</p>
<p>In addition, this is a pure-value implementation. There is no garbage to clean up in the event of a thrown error, for example. This simplifies the code for sufficiently small XML documents, which is what Amazon's S3 guarantees.</p>
<p>Copyright 2006 Darren New. All Rights Reserved. NO WARRANTIES OF ANY TYPE ARE PROVIDED. COPYING OR USE INDEMNIFIES THE AUTHOR IN ALL WAYS. This software is licensed under essentially the same terms as Tcl. See LICENSE.txt for the terms.</p> <h2>COMMANDS</h2>
<p>The package implements five rather simple procedures. One parses, one is for debugging, and the rest pull various parts of the parsed document out for processing.</p>
<dl> 
<dt><b>xsxp::parse</b> <i>xml</i></dt> 
<dd>This parses an XML document (using the standard xml tcllib module in a SAX sort of way) and builds a data structure which it returns if the parsing succeeded. The return value is referred to herein as a &quot;pxml&quot;, or &quot;parsed xml&quot;. The list consists of two or more elements:</dd>
</dl> <ul> <li>The first element is the name of the tag.</li> <li>The second element is an array-get formatted list of key/value pairs. The keys are attribute names and the values are attribute values. This is an empty list if there are no attributes on the tag.</li> <li>The third through end elements are the children of the node, if any. Each child is, recursively, a pxml.</li> <li>Note that if the zero'th element, i.e. the tag name, is &quot;%PCDATA&quot;, then the attributes will be empty and the third element will be the text of the element. In addition, if an element's contents consists only of PCDATA, it will have only one child, and all the PCDATA will be concatenated. In other words, this parser works poorly for XML with elements that contain both child tags and PCDATA. Since Amazon S3 does not do this (and for that matter most uses of XML where XML is a poor choice don't do this), this is probably not a serious limitation.</li>
</ul> 
<dl> 
<dt><b>xsxp::fetch</b> <i>pxml</i> <i>path</i> ?<i>part</i>?</dt> 
<dd><i>pxml</i> is a parsed XML, as returned from xsxp::parse. <i>path</i> is a list of element tag names. Each element is the name of a child to look up, optionally followed by a hash (&quot;#&quot;) and a string of digits. An empty list or an initial empty element selects <i>pxml</i>. If no hash sign is present, the behavior is as if &quot;#0&quot; had been appended to that element. (In addition to a list, slashes can separate subparts where convenient.) <p>An element of <i>path</i> scans the children at the indicated level for the n'th instance of a child whose tag matches the part of the element before the hash sign. If an element is simply &quot;#&quot; followed by digits, that indexed child is selected, regardless of the tags in the children. Hence, an element of &quot;#3&quot; will always select the fourth child of the node under consideration.</p> <p><i>part</i> defaults to &quot;%ALL&quot;. It can be one of the following case-sensitive terms:</p> </dd>
</dl> <dl> 
<dt>%ALL</dt> 
<dd>returns the entire selected element.</dd> 
<dt>%TAGNAME</dt> 
<dd>returns lindex 0 of the selected element.</dd> 
<dt>%ATTRIBUTES</dt> 
<dd>returns index 1 of the selected element.</dd> 
<dt>%CHILDREN</dt> 
<dd>returns lrange 2 through end of the selected element, resulting in a list of elements being returned.</dd> 
<dt>%PCDATA</dt> 
<dd>returns a concatenation of all the bodies of direct children of this node whose tag is %PCDATA. It throws an error if no such children are found. That is, part=%PCDATA means return the textual content found in that node but not its children nodes.</dd> 
<dt>%PCDATA?</dt> 
<dd>is like %PCDATA, but returns an empty string if no PCDATA is found.</dd>
</dl> <p>For example, to fetch the first bold text from the fifth paragraph of the body of your HTML file,</p> <pre>xsxp::fetch $pxml {body p#4 b} %PCDATA</pre> 
<dl> 
<dt><b>xsxp::fetchall</b> <i>pxml_list</i> <i>path</i> ?<i>part</i>?</dt> 
<dd>This iterates over each PXML in <i>pxml_list</i> (which must be a list of pxmls) selecting the indicated path from it, building a new list with the selected data, and returning that new list. <p>For example, <i>pxml_list</i> might be the %CHILDREN of a particular element, and the <i>path</i> and <i>part</i> might select from each child a sub-element in which we're interested.</p>  </dd> 
<dt><b>xsxp::only</b> <i>pxml</i> <i>tagname</i></dt> 
<dd>This iterates over the direct children of <i>pxml</i> and selects only those with <i>tagname</i> as their tag. Returns a list of matching elements.  </dd> 
<dt><b>xsxp::prettyprint</b> <i>pxml</i> ?<i>chan</i>?</dt> 
<dd>This outputs to <i>chan</i> (default stdout) a pretty-printed version of <i>pxml</i>.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>amazon-s3</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>dom, parser, xml</p> <h2>CATEGORY</h2>
<p>Text processing</p> <h2>COPYRIGHT</h2>
<pre>2006 Darren New. All Rights Reserved.
</pre>
