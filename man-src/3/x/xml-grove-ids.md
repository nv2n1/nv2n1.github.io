---
title: "XML::Grove::IDs(3)"
name: "xml-grove-ids"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-grove-ids/"
description: "XML::Grove::IDs – return an index of `id' attributes in a grove"
---

<p>XML::Grove::IDs – return an index of `id' attributes in a grove</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::Grove::IDs;
 # Using get_ids method on XML::Grove::Document or XML::Grove::Element:
 $hash = $grove_object-&gt;get_ids($attr_name, $elements);
 # Using an XML::Grove::IDs instance:
 $indexer = XML::Grove::IDs-&gt;new($attr_name, $elements);
 my $hash = {};
 $grove_object-&gt;accept($indexer, $hash);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;XML::Grove::IDs&quot; returns a hash index of all nodes in a grove with an `id' attribute. The keys of the hash are the ID attribute value and the value at that key is the element. `$attr_name' and `$elements' are optional. The attribute name defaults to `&quot;id&quot;' if `$attr_name' is not supplied. Indexing can be restricted to only certain elements, by name, by providing a hash containing NAME=&gt;1 values.</p> <h2>AUTHOR</h2>
<p>Ken MacLeod, ken@bitsko.slc.ut.us</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>XML::Grove</b>(3), <b>Data::Grove::Visitor</b>(3)</p>
<p>Extensible Markup Language (XML) &lt;http://www.w3c.org/XML&gt;</p>
