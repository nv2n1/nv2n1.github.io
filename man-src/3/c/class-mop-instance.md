---
title: "Class::MOP::Instance(3)"
name: "class-mop-instance"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-mop-instance/"
description: "Class::MOP::Instance – Instance Meta Object"
---

<p>Class::MOP::Instance – Instance Meta Object</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>The Instance Protocol controls the creation of object instances, and the storage of attribute values in those instances.</p>
<p>Using this API directly in your own code violates encapsulation, and we recommend that you use the appropriate APIs in Class::MOP::Class and Class::MOP::Attribute instead. Those APIs in turn call the methods in this class as appropriate.</p>
<p>This class also participates in generating inlined code by providing snippets of code to access an object instance.</p> <h2>METHODS</h2> <h3>Object construction</h3>
<dl> 
<dt><b>Class::MOP::Instance-&gt;new(%options)</b></dt> 
<dd>This method creates a new meta-instance object. <p>It accepts the following keys in %options:</p> </dd>
</dl> <ul> <li>associated_metaclass <p>The Class::MOP::Class object for which instances will be created.</p> </li> <li>attributes <p>An array reference of Class::MOP::Attribute objects. These are the attributes which can be stored in each instance.</p> </li>
</ul>  <h3>Creating and altering instances</h3>
<dl> 
<dt><b>$metainstance</b><b>-&gt;create_instance</b></dt> 
<dd>This method returns a reference blessed into the associated metaclass's class. <p>The default is to use a hash reference. Subclasses can override this.</p> </dd> 
<dt><b>$metainstance</b><b>-&gt;clone_instance($instance)</b></dt> 
<dd>Given an instance, this method creates a new object by making <i>shallow</i> clone of the original.</dd>
</dl> <h3>Introspection</h3>
<dl> 
<dt><b>$metainstance</b><b>-&gt;associated_metaclass</b></dt> 
<dd>This returns the Class::MOP::Class object associated with the meta-instance object.</dd> 
<dt><b>$metainstance</b><b>-&gt;get_all_slots</b></dt> 
<dd>This returns a list of slot names stored in object instances. In almost all cases, slot names correspond directly attribute names.</dd> 
<dt><b>$metainstance</b><b>-&gt;is_valid_slot($slot_name)</b></dt> 
<dd>This will return true if $slot_name is a valid slot name.</dd> 
<dt><b>$metainstance</b><b>-&gt;get_all_attributes</b></dt> 
<dd>This returns a list of attributes corresponding to the attributes passed to the constructor.</dd>
</dl> <h3>Operations on Instance Structures</h3>
<p>It's important to understand that the meta-instance object is a different entity from the actual instances it creates. For this reason, any operations on the $instance_structure always require that the object instance be passed to the method.</p>
<dl> 
<dt><b>$metainstance</b><b>-&gt;get_slot_value($instance_structure, </b><b>$slot_name</b><b>)</b></dt> 
 
<dt><b>$metainstance</b><b>-&gt;set_slot_value($instance_structure, </b><b>$slot_name</b><b>, </b><b>$value</b><b>)</b></dt> 
 
<dt><b>$metainstance</b><b>-&gt;initialize_slot($instance_structure, </b><b>$slot_name</b><b>)</b></dt> 
 
<dt><b>$metainstance</b><b>-&gt;deinitialize_slot($instance_structure, </b><b>$slot_name</b><b>)</b></dt> 
 
<dt><b>$metainstance</b><b>-&gt;initialize_all_slots($instance_structure)</b></dt> 
 
<dt><b>$metainstance</b><b>-&gt;deinitialize_all_slots($instance_structure)</b></dt> 
 
<dt><b>$metainstance</b><b>-&gt;is_slot_initialized($instance_structure, </b><b>$slot_name</b><b>)</b></dt> 
 
<dt><b>$metainstance</b><b>-&gt;weaken_slot_value($instance_structure, </b><b>$slot_name</b><b>)</b></dt> 
 
<dt><b>$metainstance</b><b>-&gt;slot_value_is_weak($instance_structure, </b><b>$slot_name</b><b>)</b></dt> 
 
<dt><b>$metainstance</b><b>-&gt;strengthen_slot_value($instance_structure, </b><b>$slot_name</b><b>)</b></dt> 
 
<dt><b>$metainstance</b><b>-&gt;rebless_instance_structure($instance_structure, </b><b>$new_metaclass</b><b>)</b></dt> 
<dd>The exact details of what each method does should be fairly obvious from the method name.</dd>
</dl> <h3>Inlinable Instance Operations</h3>
<dl> 
<dt><b>$metainstance</b><b>-&gt;is_inlinable</b></dt> 
<dd>This is a boolean that indicates whether or not slot access operations can be inlined. By default it is true, but subclasses can override this.</dd> 
<dt><b>$metainstance</b><b>-&gt;inline_create_instance($class_variable)</b></dt> 
<dd>This method expects a string that, <i>when inlined</i>, will become a class name. This would literally be something like '$class', not an actual class name. <p>It returns a snippet of code that creates a new object for the class. This is something like &quot; bless {}, $class_name &quot;.</p> </dd> 
<dt><b>$metainstance</b><b>-&gt;inline_get_is_lvalue</b></dt> 
<dd>Returns whether or not &quot;inline_get_slot_value&quot; is a valid lvalue. This can be used to do extra optimizations when generating inlined methods.</dd> 
<dt><b>$metainstance</b><b>-&gt;inline_slot_access($instance_variable, </b><b>$slot_name</b><b>)</b></dt> 
 
<dt><b>$metainstance</b><b>-&gt;inline_get_slot_value($instance_variable, </b><b>$slot_name</b><b>)</b></dt> 
 
<dt><b>$metainstance</b><b>-&gt;inline_set_slot_value($instance_variable, </b><b>$slot_name</b><b>, </b><b>$value</b><b>)</b></dt> 
 
<dt><b>$metainstance</b><b>-&gt;inline_initialize_slot($instance_variable, </b><b>$slot_name</b><b>)</b></dt> 
 
<dt><b>$metainstance</b><b>-&gt;inline_deinitialize_slot($instance_variable, </b><b>$slot_name</b><b>)</b></dt> 
 
<dt><b>$metainstance</b><b>-&gt;inline_is_slot_initialized($instance_variable, </b><b>$slot_name</b><b>)</b></dt> 
 
<dt><b>$metainstance</b><b>-&gt;inline_weaken_slot_value($instance_variable, </b><b>$slot_name</b><b>)</b></dt> 
 
<dt><b>$metainstance</b><b>-&gt;inline_strengthen_slot_value($instance_variable, </b><b>$slot_name</b><b>)</b></dt> 
<dd>These methods all expect two arguments. The first is the name of a variable, than when inlined, will represent the object instance. Typically this will be a literal string like '$_[0]'. <p>The second argument is a slot name.</p> <p>The method returns a snippet of code that, when inlined, performs some operation on the instance.</p> </dd> 
<dt><b>$metainstance</b><b>-&gt;inline_rebless_instance_structure($instance_variable, </b><b>$class_variable</b><b>)</b></dt> 
<dd>This takes the name of a variable that will, when inlined, represent the object instance, and the name of a variable that will represent the class to rebless into, and returns code to rebless an instance into a class.</dd>
</dl> <h3>Introspection</h3>
<dl> 
<dt><b>Class::MOP::Instance-&gt;meta</b></dt> 
<dd>This will return a Class::MOP::Class instance for this class. <p>It should also be noted that Class::MOP will actually bootstrap this module by installing a number of attribute meta-objects into its metaclass.</p> </dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
