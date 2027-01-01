---
title: "XML::Stream::Tree(3)"
name: "xml-stream-tree"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-stream-tree/"
description: "XML::Stream::Tree – Functions to make building and parsing the tree easier to work with."
---

<p>XML::Stream::Tree – Functions to make building and parsing the tree easier to work with.</p> <h2>SYNOPSIS</h2>
<pre><code>  Just a collection of functions that do not need to be in memory if you
choose one of the other methods of data storage.</code></pre><h2>FORMAT</h2>
<p>The result of parsing:</p>

<pre>  &lt;foo&gt;&lt;head id=&quot;a&quot;&gt;Hello &lt;em&gt;there&lt;/em&gt;&lt;/head&gt;&lt;bar&gt;Howdy&lt;ref/&gt;&lt;/bar&gt;do&lt;/foo&gt;
</pre>
<p>would be: <br/> Tag Content <br/> ================================================================== <br/> [foo, [{}, <br/> head, [{id =&gt; &quot;a&quot;}, <br/> 0, &quot;Hello &quot;, <br/> em, [{}, <br/> 0, &quot;there&quot; <br/> ] <br/> ], <br/> bar, [{}, <br/> 0, &quot;Howdy&quot;, <br/> ref, [{}] <br/> ], <br/> 0, &quot;do&quot; <br/> ] <br/> ]</p>
<p>The above was copied from the XML::Parser man page. Many thanks to Larry and Clark.</p> <h2>AUTHOR</h2>
<p>By Ryan Eatmon in March 2001 for http://jabber.org/</p>
<p>Currently maintained by Darian Anthony Patrick.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1998-2004 Jabber Software Foundation http://jabber.org/</p>
<p>This module licensed under the LGPL, version 2.1.</p>
