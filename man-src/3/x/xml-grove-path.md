---
title: "XML::Grove::Path(3)"
name: "xml-grove-path"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-grove-path/"
description: "XML::Grove::Path – return the object at a path"
---

<p>XML::Grove::Path – return the object at a path</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::Grove::Path;
 # Using at_path method on XML::Grove::Document or XML::Grove::Element:
 $xml_obj = $grove_object-&gt;at_path("/some/path");
 # Using an XML::Grove::Path instance:
 $pather = XML::Grove::Path-&gt;new();
 $xml_obj = $pather-&gt;at_path($grove_object);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;XML::Grove::Path&quot; returns XML objects located at paths. Paths are strings of element names or XML object types separated by slash (&quot;/&quot;) characters. Paths must always start at the grove object passed to `&quot;at_path()&quot;'. &quot;XML::Grove::Path&quot; is <b>not</b> XPath, but it should become obsolete when an XPath implementation is available.</p>
<p>Paths are like URLs</p>

<pre>    /html/body/ul/li[4]
    /html/body/#pi[2]
</pre>
<p>The path segments can be element names or object types, the objects types are named using:</p>

<pre>    #element
    #pi
    #comment
    #text
    #cdata
    #any
</pre>
<p>The `&quot;#any&quot;' object type matches any type of object, it is essentially an index into the contents of the parent object.</p>
<p>The `&quot;#text&quot;' object type treats text objects as if they are not normalized. Two consecutive text objects are separate text objects.</p> <h2>AUTHOR</h2>
<p>Ken MacLeod, ken@bitsko.slc.ut.us</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>XML::Grove</b>(3)</p>
<p>Extensible Markup Language (XML) &lt;http://www.w3c.org/XML&gt;</p>
