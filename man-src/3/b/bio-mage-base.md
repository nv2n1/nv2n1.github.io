---
title: "Bio::MAGE::Base(3)"
name: "bio-mage-base"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-mage-base/"
description: "Bio::MAGE::Base – generic base class"
---

<p>Bio::MAGE::Base – generic base class</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::MAGE::Base;
  # create an empty instance
  my $obj = Bio::MAGE::Base-&gt;new();
  # create an instance and populate with data
  my $obj = Bio::MAGE::Base-&gt;new(attr1=&gt;$val1, attr2=&gt;$val2);
  # copy an existing instance
  my $obj_copy = $obj-&gt;new();</code></pre><h2>DESCRIPTION</h2>
<p>The base class for all other Bio::MAGE classes</p> <h2>CLASS METHODS</h2>
<p>The following methods can all be called without first having an instance of the class via the Namespace::Class-&gt;<b>methodname()</b> syntax, i.e. the class name <b>must</b> be given as an argument to the method.</p>
<dl> 
<dt>$obj = class-&gt;new(%params)</dt> 
<dd>The &quot;new()&quot; method is the class constructor. <p><b>Parameters</b>: if given a list of name/value parameters the corresponding slots, attributes, or associations will have their initial values set by the constructor.</p> <p><b>Return value</b>: It returns a reference to an object of the class.</p> <p><b>Side effects</b>: It invokes the &quot;initialize()&quot; method if it is defined by the class.</p> </dd>
</dl>
<p>The following methods can all be called with either the Namespace::Class-&gt;<b>methodname()</b> and $obj-&gt;<b>methodname()</b> syntaxes.</p>
<dl> 
<dt>@names = <b>get_slot_names()</b></dt> 
<dd>The &quot;get_slot_names()&quot; method is used to retrieve the name of all slots defined for a given object. <p><b>NOTE</b>: the list of names does not include attribute or association names.</p> <p><b>Return value</b>: A list of the names of all slots defined for this class.</p> <p><b>Side effects</b>: none</p> </dd> 
<dt>@name_list = <b>get_attribute_names()</b></dt> 
<dd>returns the list of attribute data members for this class.</dd> 
<dt>@name_list = <b>get_association_names()</b></dt> 
<dd>returns the list of association data members for this class.</dd> 
<dt>@class_list = <b>get_superclasses()</b></dt> 
<dd>returns the list of superclasses for this class.</dd> 
<dt>@class_list = <b>get_subclasses()</b></dt> 
<dd>returns the list of subclasses for this class.</dd> 
<dt>$name = <b>class_name()</b></dt> 
<dd>Returns the full class name for this class.</dd> 
<dt>$package_name = <b>package_name()</b></dt> 
<dd>Returns the base package name (i.e. no 'namespace::') of the package that contains this class.</dd> 
<dt>%assns = <b>associations()</b></dt> 
<dd>returns the association meta-information in a hash where the keys are the association names and the values are &quot;Association&quot; objects that provide the meta-information for the association.</dd>
</dl> <h2>INSTANCE METHODS</h2>
<p>These methods must be invoked with the direct object syntax using an existing instance, i.e. $object-&gt;<b>method_name()</b>.</p>
<dl> 
<dt>$obj_copy = $obj-&gt;<b>new()</b></dt> 
<dd>When invoked with an existing object reference and not a class name, the &quot;new()&quot; method acts as a copy constructor - with the new object's initial values set to be those of the existing object. <p><b>Parameters</b>: No input parameters are used in the copy constructor, the initial values are taken directly from the object to be copied.</p> <p><b>Return value</b>: It returns a reference to an object of the class.</p> <p><b>Side effects</b>: It invokes the &quot;initialize()&quot; method if it is defined by the class.</p> </dd> 
<dt>$obj-&gt;set_slots(%parameters)</dt> 
 
<dt>$obj-&gt;set_slots(\@name_list, \@value_list)</dt> 
<dd>The &quot;set_slots()&quot; method is used to set a number of slots at the same time. It has two different invocation methods. The first takes a named parameter list, and the second takes two array references. <p><b>Return value</b>: none</p> <p><b>Side effects</b>: will call &quot;croak()&quot; if a slot_name is used that the class does not define.</p> </dd> 
<dt>$obj-&gt;get_slots(@name_list)</dt> 
<dd>The &quot;get_slots()&quot; method is used to get the values of a number of slots at the same time. <p><b>Return value</b>: a list of instance objects</p> <p><b>Side effects</b>: none</p> </dd> 
<dt>$val = $obj-&gt;set_slot($name,$val)</dt> 
<dd>The &quot;set_slot()&quot; method sets the slot $name to the value $val <p><b>Return value</b>: the new value of the slot, i.e. $val</p> <p><b>Side effects</b>: none</p> </dd> 
<dt>$val = $obj-&gt;get_slot($name)</dt> 
<dd>The &quot;get_slot()&quot; method is used to get the values of a number of slots at the same time. <p><b>Return value</b>: a single slot value, or undef if the slot has not been initialized.</p> <p><b>Side effects</b>: none</p> </dd> 
<dt>throw</dt> 
<dd> <pre> Title   : throw
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
    </pre> </dd> 
<dt>throw_not_implemented</dt> 
<dd> <pre> Title   : throw_not_implemented
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>Please send bug reports to the project mailing list: ()</p>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
