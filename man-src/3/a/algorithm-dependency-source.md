---
title: "Algorithm::Dependency::Source(3)"
name: "algorithm-dependency-source"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-dependency-source/"
description: "Algorithm::Dependency::Source – Implements a source of hierarchy items"
---

<p>Algorithm::Dependency::Source – Implements a source of hierarchy items</p> <h2>VERSION</h2>
<p>version 1.112</p> <h2>DESCRIPTION</h2>
<p>The Algorithm::Dependency::Source class provides an abstract parent class for implementing sources for the hierarchy data the algorithm will use. For an example of an implementation of this, see Algorithm::Dependency::Source::File, which is bundled with the main Algorithm::Dependency package.</p> <h2>METHODS</h2> <h3>new @arguments</h3>
<p>Although you cannot directly use the &quot;new&quot; constructor for &quot;Algorithm::Dependency::Source&quot;, it will work the same in all subclasses.</p>
<p>The constructor takes zero or more subclass specific arguments to define the location of the source of the items, and returns a new object. Although it may check that the arguments you passed are valid, the source will usually NOT actually load the items from the source, instead deferring the loading until you need to use the items.</p>
<p>Returns a new object on success, or &quot;undef&quot; on error.</p> <h3>load</h3>
<p>The &quot;load&quot; method is the public method used to actually load the items from their storage location into the the source object. The method will automatically called, as needed, in most circumstances. You would generally only want to use &quot;load&quot; manually if you think there may be some uncertainty that the source will load correctly, and want to check it will work.</p>
<p>Returns true if the items are loaded successfully, or &quot;undef&quot; on error.</p> <h3>item $name</h3>
<p>The &quot;item&quot; method fetches and returns the item object specified by the name argument.</p>
<p>Returns an Algorithm::Dependency::Item object on success, or &quot;undef&quot; if the named item does not exist in the source.</p> <h3>items</h3>
<p>The &quot;items&quot; method returns, as a list of objects, all of the items contained in the source. The item objects will be returned in the same order as that in the storage location.</p>
<p>Returns a list of Algorithm::Dependency::Item objects on success, or &quot;undef&quot; on error.</p> <h3>missing_dependencies</h3>
<p>By default, we are lenient with missing dependencies if the item is never used. For systems where having a missing dependency can be very bad, the &quot;missing_dependencies&quot; method checks all Items to make sure their dependencies exist.</p>
<p>If there are any missing dependencies, returns a reference to an array of their ids. If there are no missing dependencies, returns 0. Returns &quot;undef&quot; on error.</p> <h2>EXTENDING</h2>
<p>&quot;Algorithm::Dependency::Source&quot; itself is a fairly thin module, and it is intended that you will probably need to extend it to be able to extract item data from whatever location you have stored them.</p>
<p>This is usually a fairly simple two step process.</p>
<dl> 
<dt>Overload the &quot;new&quot; method.</dt> 
<dd>Assuming your subclass takes some form or argument on creation, you will need to overload the &quot;new&quot; method to accept the arguments, validate them, and store them in the source object.</dd> 
<dt>Define the method &quot;_load_item_list&quot;.</dt> 
<dd>Leaving our parent's &quot;load&quot; method to take care of conflict, errors, and whatever, the &quot;_load_item_list&quot; method is used to simply create a list of Algorithm::Dependency::Item objects from wherever you store the item, and return them as a list.</dd>
</dl>
<p>Having completed these two things, your subclass should be completed. For an example of the code, have a look at the source for the simple subclass Algorithm::Dependency::Source::File.</p> <h2>SEE ALSO</h2>
<p>Algorithm::Dependency, Algorithm::Dependency::Source::File</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Algorithm-Dependency&gt; (or bug-Algorithm-Dependency@rt.cpan.org &lt;mailto:bug-Algorithm-Dependency@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
