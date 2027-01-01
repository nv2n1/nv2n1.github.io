---
title: "Data::Grove(3)"
name: "data-grove"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-grove/"
description: "Data::Grove – support for deeply nested structures"
---

<p>Data::Grove -- support for deeply nested structures</p> <h2>SYNOPSIS</h2>
<pre><code> use Data::Grove;
 $object = MyPackage-&gt;new;
 package MyPackage;
 @ISA = qw{Data::Grove};</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Data::Grove&quot; provides support for deeply nested tree or graph structures. &quot;Data::Grove&quot; is intended primarily for Perl module authors writing modules with many types or classes of objects that need to be manipulated and extended in a consistent and flexible way.</p>
<p>&quot;Data::Grove&quot; is best used by creating a core set of ``data'' classes and then incrementally adding functionality to the core data classes by using ``extension'' modules. One reason for this design is so that the data classes can be swapped out and the extension modules can work with new data sources. For example, these other data sources could be disk-based, network-based or built on top of a relational database.</p>
<p>Two extension modules that come with &quot;Data::Grove&quot; are &quot;Data::Grove::Parent&quot; and &quot;Data::Grove::Visitor&quot;. &quot;Data::Grove::Parent&quot; adds a `&quot;Parent&quot;' property to grove objects and implements a `&quot;root&quot;' method to grove objects to return the root node of the tree from anywhere in the tree and a `&quot;rootpath&quot;' method to return a list of nodes between the root node and ``this'' node. &quot;Data::Grove::Visitor&quot; adds callback methods `&quot;accept&quot;' and `&quot;accept_name&quot;' that call your handler or receiver module back by object type name or the object's name.</p>
<p>&quot;Data::Grove&quot; objects do not contain parent references, Perl garbage collection will delete them when no longer referenced and sub-structures can be shared among several structures. &quot;Data::Grove::Parent&quot; is used to create temporary objects with parent pointers.</p>
<p>Properties of data classes are accessed directly using Perl's hash functions (i.e. `&quot;$object-&gt;{Property}&quot;'). Extension modules may also define properties that they support or use, for example Data::Grove::Parent adds `&quot;Parent&quot;' and `&quot;Raw&quot;' properties and Visitor depends on `&quot;Name&quot;' and `&quot;Content&quot;' properties.</p>
<p>See the module &quot;XML::Grove&quot; for an example implementation of &quot;Data::Grove&quot;.</p> <h2>METHODS</h2>
<dl> 
<dt>new( PROPERTIES )</dt> 
<dd>Return a new object blessed into the SubClass, with the given properties. PROPERTIES may either be a list of key/value pairs, a single hash containing key/value pairs, or an existing &quot;Data::Grove&quot; object. If an existing &quot;Data::Grove&quot; is passed to `&quot;new()&quot;', a shallow copy of that object will be returned. A shallow copy means that you are returned a new object, but all of the objects underneath still refer to the original objects.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ken MacLeod, ken@bitsko.slc.ut.us</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>
