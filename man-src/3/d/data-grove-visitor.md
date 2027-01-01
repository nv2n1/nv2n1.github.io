---
title: "Data::Grove::Visitor(3)"
name: "data-grove-visitor"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-grove-visitor/"
description: "Data::Grove::Visitor – add visitor/callback methods to Data::Grove objects"
---

<p>Data::Grove::Visitor – add visitor/callback methods to Data::Grove objects</p> <h2>SYNOPSIS</h2>
<pre><code> use Data::Grove::Visitor;
 @results = $object-&gt;accept ($visitor, ...);
 @results = $object-&gt;accept_name ($visitor, ...);
 @results = $object-&gt;children_accept ($visitor, ...);
 @results = $object-&gt;children_accept_name ($visitor, ...);</code></pre><h2>DESCRIPTION</h2>
<p>Data::Grove::Visitor adds visitor methods (callbacks) to Data::Grove objects. A ``visitor'' is a class (a package) you write that has methods (subs) corresponding to the objects in the classes being visited. You use the visitor methods by creating an instance of your visitor class, and then calling `&quot;accept($my_visitor)&quot;' on the top-most object you want to visit, that object will in turn call your visitor back with `&quot;visit_<i>OBJECT</i>&quot;', where <i>OBJECT</i> is the type of object.</p>
<p>There are several forms of `&quot;accept&quot;'. Simply calling `&quot;accept&quot;' calls your package back using the object type of the object you are visiting. Calling `&quot;accept_name&quot;' on an element object calls you back with `&quot;visit_name_<i>NAME</i>&quot;' where <i>NAME</i> is the tag name of the element, on all other objects it's as if you called `&quot;accept&quot;'.</p>
<p>All of the forms of `&quot;accept&quot;' return a concatenated list of the result of all `&quot;visit&quot;' methods.</p>
<p>`&quot;children_accept&quot;' calls `&quot;accept&quot;' on each of the children of the element. This is generally used in element callbacks to recurse down into the element's children, you don't need to get the element's contents and call `&quot;accept&quot;' on each item. `&quot;children_accept_name&quot;' does the same but calling `&quot;accept_name&quot;' on each of the children. `&quot;attr_accept&quot;' calls `&quot;accept&quot;' on each of the objects in the named attribute.</p>
<p>Refer to the documentation of the classes you are visiting (XML::Grove, etc.) for the type names (`&quot;element&quot;', `&quot;document&quot;', etc.) of the objects it implements.</p> <h2>RESERVED NAMES</h2>
<p>The hash keys `&quot;Contents&quot;' and `&quot;Name&quot;' are used to indicate objects with children (for `&quot;children_accept&quot;') and named objects (for `&quot;accept_name&quot;').</p> <h2>NOTES</h2>
<p>These are random ideas that haven't been implemented yet:</p>
<dl> 
<dt>•</dt> 
<dd>Several objects fall into subclasses, or you may want to be able to subclass a visited object and still be able to tell the difference. In SGML::Grove I had used the package name in the callback (`&quot;visit_SGML_Element&quot;') instead of a generic name (`&quot;visit_element&quot;'). The idea here would be to try calling `&quot;visit_<i>PACKAGE</i>&quot;' with the most specific class first, then try superclasses, and lastly to try the generic.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ken MacLeod, ken@bitsko.slc.ut.us</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Data::Grove</p>
<p>Extensible Markup Language (XML) &lt;http://www.w3c.org/XML&gt;</p>
