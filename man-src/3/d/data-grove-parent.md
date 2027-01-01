---
title: "Data::Grove::Parent(3)"
name: "data-grove-parent"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-grove-parent/"
description: "Data::Grove::Parent – provide parent properties to Data::Grove objects"
---

<p>Data::Grove::Parent – provide parent properties to Data::Grove objects</p> <h2>SYNOPSIS</h2>
<pre><code> use Data::Grove::Parent;
 $root = $object-&gt;root;
 $rootpath = $object-&gt;rootpath;
 $tied = $object-&gt;add_magic([ $parent ]);
 $node = Data::Grove::Parent-&gt;new($hash [, $parent]);
 $node_list = Data::Grove::ParentList-&gt;new($array [, $parent]);</code></pre><h2>DESCRIPTION</h2>
<p>Data::Grove::Parent is an extension to Data::Grove that adds `&quot;Parent&quot;' and `&quot;Raw&quot;' properties to Data::Grove objects and methods for returning the root node of a grove, a list of nodes between and including the root node and the current node, and a method that creates parented nodes.</p>
<p>Data::Grove::Parent works by creating a Perl ``tied'' object that contains a parent reference (`&quot;Parent&quot;') and a reference to the original Data::Grove object (`&quot;Raw&quot;'). Tying-magic is used so that every time you reference the Data::Grove::Parent object it actually references the underlying raw object.</p>
<p>When you retrieve a list or a property of the Raw object, Data::Grove::Parent automatically adds magic to the returned list or node. This means you only call `<b>add_magic()</b>' once to create the first Data::Grove::Parent object and then use the grove objects like you normally would.</p>
<p>The most obvious use of this is so you don't have to call a `&quot;delete&quot;' method when you want to release a grove or part of a grove; since Data::Grove and Data::Grove::Parent objects have no cyclic references, Perl can garbage collect them normally.</p>
<p>A secondary use is to allow you to reuse grove or property set fragments in multiple trees. WARNING: Data::Grove currently does not protect you from creating your <b>own</b> cyclic references! This could lead to infinite loops if you don't take care to avoid them.</p> <h2>METHODS</h2>
<dl> 
<dt>$object-&gt;<b>root()</b></dt> 
 
<dt>$object-&gt;<b>rootpath()</b></dt> 
<dd>`&quot;root()&quot;' returns the root node if `$object' is a `&quot;Data::Grove::Parent&quot;' object. `&quot;rootpath()&quot;' returns an array of all the nodes between and including the root node and `$object'.</dd> 
<dt>$tied = $object-&gt;add_magic([ $parent ])</dt> 
<dd>`&quot;add_magic()&quot;' returns a &quot;Data::Grove::Parent&quot; object with `$object' as it's `&quot;Raw&quot;' object. If `$parent' is given, that becomes the tied object's parent object.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ken MacLeod, ken@bitsko.slc.ut.us</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>Data::Grove</b>(3)</p>
