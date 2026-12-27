---
title: "Test2::Compare::Object(3)"
name: "test2-compare-object"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-compare-object/"
description: "Test2::Compare::Object – Representation of an object during deep comparison."
---

<p>Test2::Compare::Object – Representation of an object during deep comparison.</p> <h2>DESCRIPTION</h2>
<p>This class lets you specify an expected object in a deep comparison. You can check the fields/elements of the underlying reference, call methods to verify results, and do meta checks for object type and ref type.</p> <h2>METHODS</h2>
<dl> 
<dt>$class = $obj-&gt;meta_class</dt> 
<dd>The meta-class to be used when checking the object type. This is mainly listed because it is useful to override for specialized object subclasses. <p>This normally just returns Test2::Compare::Meta.</p> </dd> 
<dt>$class = $obj-&gt;object_base</dt> 
<dd>The base-class to be expected when checking the object type. This is mainly listed because it is useful to override for specialized object subclasses. <p>This normally just returns 'UNIVERSAL'.</p> </dd> 
<dt>$obj-&gt;add_prop(...)</dt> 
<dd>Add a meta-property to check, see Test2::Compare::Meta. This method just delegates.</dd> 
<dt>$obj-&gt;add_field(...)</dt> 
<dd>Add a hash-field to check, see Test2::Compare::Hash. This method just delegates.</dd> 
<dt>$obj-&gt;add_item(...)</dt> 
<dd>Add an array item to check, see Test2::Compare::Array. This method just delegates.</dd> 
<dt>$obj-&gt;add_call($method, $check)</dt> 
 
<dt>$obj-&gt;add_call($method, $check, $name)</dt> 
 
<dt>$obj-&gt;add_call($method, $check, $name, $context)</dt> 
<dd>Add a method call check. This will call the specified method on your object and verify the result. $method may be a method name, an array ref, or a coderef. <p>If it's an arrayref, the first element must be the method name, and the rest are arguments that will be passed to it.</p> <p>In the case of a coderef it can be helpful to provide an alternate name. When no name is provided the name is either $method or the string '\&amp;CODE'.</p> <p>If $context is 'list', the method will be invoked in list context, and the result will be an arrayref.</p> <p>If $context is 'hash', the method will be invoked in list context, and the result will be a hashref (this will warn if the method returns an odd number of values).</p> </dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Suite can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
