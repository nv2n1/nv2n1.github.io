---
title: "Autodia::Diagram(3)"
name: "autodia-diagram"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autodia-diagram/"
description: "Autodia::Diagram – Class to hold a collection of objects representing parts of a Dia Diagram."
---

<p>Autodia::Diagram – Class to hold a collection of objects representing parts of a Dia Diagram.</p> <h2>SYNOPSIS</h2>
<pre><code>use Autodia::Diagram;
my $Diagram = Autodia::Diagram-&gt;new;</code></pre><h3>Description</h3><p>Diagram is an object that contains a collection of diagram elements and the logic to generate the diagram layout as well as to output the diagram itself in Dia's XML format using template toolkit.</p><h2>METHODS</h2> <h3>Class Methods</h3>
<dl> 
<dt>new - constructor method</dt> 
<dd>creates and returns an unpopulated diagram object.</dd>
</dl> <h3>Object methods</h3>
<p>To get a collection of a objects of a certain type you use the method of the same name. ie $Diagram-&gt;<b>Classes()</b> returns an array of 'class' objects.</p>
<p>The methods available are <b>Classes()</b>, <b>Components()</b>, <b>Superclasses()</b>, <b>Inheritances()</b>, <b>Relations()</b>, and <b>Dependencies()</b>; These are all called in the template to get the collections of objects to loop through.</p>
<p>To add an object to the diagram. You call the add_&lt;object type&gt; method, for example $Diagram-&gt;add_class($class_name), passing the name of the object in the case of Class, Superclass and Component but not Inheritance or Dependency which have their names generated automagically.</p>
<p>Objects are not removed, they can only be superseded by another object; Component can be superseded by Superclass which can superseded by Class. This is handled by the object itself rather than the diagram.</p> <h3>Accessing and manipulating the Diagram</h3>
<p>Elements are added to the Diagram through the add_&lt;elementname&gt; method (ie <b>add_classes()</b> ).</p>
<p>Collections of elements are retrieved through the &lt;elementname&gt; method (ie <b>Classes()</b> ).</p>
<p>The diagram is laid out and output to a file using the <b>export_xml()</b> method.</p> <h3>See Also</h3>
<p>Autodia</p>
<p>Autodia::Diagram::Object</p>
<p>Autodia::Diagram::Class</p>
<p>Autodia::Diagram::Superclass</p>
<p>Autodia::Diagram::Component</p>
<p>Autodia::Diagram::Inheritance</p>
<p>Autodia::Diagram::Relation</p>
<p>Autodia::Diagram::Dependancy</p> <h2>AUTHOR</h2>
<p>Aaron Trevena, &lt;aaron.trevena@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2004 by Aaron Trevena</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.1 or, at your option, any later version of Perl 5 you may have available.</p>
