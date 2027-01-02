---
title: "Bio::MAGE::DesignElement(3)"
name: "bio-mage-designelement"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-mage-designelement/"
description: "Bio::MAGE::DesignElement – Container module for classes in the MAGE package: DesignElement"
---

<p>Bio::MAGE::DesignElement – Container module for classes in the MAGE package: DesignElement</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::MAGE::DesignElement;</code></pre><h2>DESCRIPTION</h2>
<p>This is a <i>package</i> module that encapsulates a number of classes in the Bio::MAGE hierarchy. These classes belong to the DesignElement package of the MAGE-OM object model.</p> <h2>CLASSES</h2>
<p>The Bio::MAGE::DesignElement module contains the following Bio::MAGE classes:</p>
<ul> <li>DesignElement</li> <li>Position</li> <li>Reporter</li> <li>ReporterPosition</li> <li>CompositePosition</li> <li>CompositeSequence</li> <li>Feature</li> <li>MismatchInformation</li> <li>FeatureInformation</li> <li>CompositeCompositeMap</li> <li>FeatureReporterMap</li> <li>ReporterCompositeMap</li> <li>FeatureLocation</li>
</ul> <h2>CLASS METHODS</h2>
<dl> 
<dt>@class_list = <b>Bio::MAGE::DesignElement::classes()</b>;</dt> 
<dd>This method returns a list of non-fully qualified class names (i.e. they do not have 'Bio::MAGE::' as a prefix) in this package.</dd> 
<dt>$obj = class-&gt;new(%parameters)</dt> 
<dd>The &quot;new()&quot; method is the class constructor. <p><b>Parameters</b>: if given a list of name/value parameters the corresponding slots, attributes, or associations will have their initial values set by the constructor.</p> <p><b>Return value</b>: It returns a reference to an object of the class.</p> <p><b>Side effects</b>: It invokes the &quot;initialize()&quot; method if it is defined by the class.</p> </dd> 
<dt>@names = class-&gt;<b>get_slot_names()</b></dt> 
<dd>The &quot;get_slot_names()&quot; method is used to retrieve the name of all slots defined in a given class. <p><b>NOTE</b>: the list of names does not include attribute or association names.</p> <p><b>Return value</b>: A list of the names of all slots defined for this class.</p> <p><b>Side effects</b>: none</p> </dd> 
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
<dl> 
<dt>$obj_copy = $obj-&gt;<b>new()</b></dt> 
<dd>When invoked with an existing object reference and not a class name, the &quot;new()&quot; method acts as a copy constructor - with the new object's initial values set to be those of the existing object. <p><b>Parameters</b>: No input parameters are used in the copy constructor, the initial values are taken directly from the object to be copied.</p> <p><b>Return value</b>: It returns a reference to an object of the class.</p> <p><b>Side effects</b>: It invokes the &quot;initialize()&quot; method if it is defined by the class.</p> </dd> 
<dt>$obj-&gt;set_slots(%parameters)</dt> 
 
<dt>$obj-&gt;set_slots(\@name_list, \@value_list)</dt> 
<dd>The &quot;set_slots()&quot; method is used to set a number of slots at the same time. It has two different invocation methods. The first takes a named parameter list, and the second takes two array references. <p><b>Return value</b>: none</p> <p><b>Side effects</b>: will call &quot;croak()&quot; if a slot_name is used that the class does not define.</p> </dd> 
<dt>@obj_list = $obj-&gt;get_slots(@name_list)</dt> 
<dd>The &quot;get_slots()&quot; method is used to get the values of a number of slots at the same time. <p><b>Return value</b>: a list of instance objects</p> <p><b>Side effects</b>: none</p> </dd> 
<dt>$val = $obj-&gt;set_slot($name,$val)</dt> 
<dd>The &quot;set_slot()&quot; method sets the slot $name to the value $val <p><b>Return value</b>: the new value of the slot, i.e. $val</p> <p><b>Side effects</b>: none</p> </dd> 
<dt>$val = $obj-&gt;get_slot($name)</dt> 
<dd>The &quot;get_slot()&quot; method is used to get the values of a number of slots at the same time. <p><b>Return value</b>: a single slot value, or undef if the slot has not been initialized.</p> <p><b>Side effects</b>: none</p> </dd> 
<dt>$val = $designelement-&gt;<b>xml_lists()</b></dt> 
 
<dt>$inval = $designelement-&gt;xml_lists($inval)</dt> 
<dd>This is the unified setter/getter method for the xml_lists slot. <p>If $inval is specified, the setter method is invoked, with no parameters, the getter method is invoked.</p> <p>Input parameters: the optional $inval will invoke the setter method.</p> <p>Return value: for both setter and getter the current value of the xml_lists slot</p> <p>Side effects: none</p> <p>Exceptions: none</p> </dd> 
<dt>$val = $designelement-&gt;<b>tagname()</b></dt> 
 
<dt>$inval = $designelement-&gt;tagname($inval)</dt> 
<dd>This is the unified setter/getter method for the tagname slot. <p>If $inval is specified, the setter method is invoked, with no parameters, the getter method is invoked.</p> <p>Input parameters: the optional $inval will invoke the setter method.</p> <p>Return value: for both setter and getter the current value of the tagname slot</p> <p>Side effects: none</p> <p>Exceptions: none</p> </dd> 
<dt>$val = $designelement-&gt;<b>compositesequence_list()</b></dt> 
 
<dt>$inval = $designelement-&gt;compositesequence_list($inval)</dt> 
<dd>This is the unified setter/getter method for the compositesequence_list slot. <p>If $inval is specified, the setter method is invoked, with no parameters, the getter method is invoked.</p> <p>Input parameters: the optional $inval will invoke the setter method.</p> <p>Return value: for both setter and getter the current value of the compositesequence_list slot</p> <p>Side effects: none</p> <p>Exceptions: none</p> </dd> 
<dt>$val = $designelement-&gt;<b>reporter_list()</b></dt> 
 
<dt>$inval = $designelement-&gt;reporter_list($inval)</dt> 
<dd>This is the unified setter/getter method for the reporter_list slot. <p>If $inval is specified, the setter method is invoked, with no parameters, the getter method is invoked.</p> <p>Input parameters: the optional $inval will invoke the setter method.</p> <p>Return value: for both setter and getter the current value of the reporter_list slot</p> <p>Side effects: none</p> <p>Exceptions: none</p> </dd> 
<dt>$val = $designelement-&gt;<b>compositecompositemap_list()</b></dt> 
 
<dt>$inval = $designelement-&gt;compositecompositemap_list($inval)</dt> 
<dd>This is the unified setter/getter method for the compositecompositemap_list slot. <p>If $inval is specified, the setter method is invoked, with no parameters, the getter method is invoked.</p> <p>Input parameters: the optional $inval will invoke the setter method.</p> <p>Return value: for both setter and getter the current value of the compositecompositemap_list slot</p> <p>Side effects: none</p> <p>Exceptions: none</p> </dd> 
<dt>$val = $designelement-&gt;<b>reportercompositemap_list()</b></dt> 
 
<dt>$inval = $designelement-&gt;reportercompositemap_list($inval)</dt> 
<dd>This is the unified setter/getter method for the reportercompositemap_list slot. <p>If $inval is specified, the setter method is invoked, with no parameters, the getter method is invoked.</p> <p>Input parameters: the optional $inval will invoke the setter method.</p> <p>Return value: for both setter and getter the current value of the reportercompositemap_list slot</p> <p>Side effects: none</p> <p>Exceptions: none</p> </dd> 
<dt>$val = $designelement-&gt;<b>featurereportermap_list()</b></dt> 
 
<dt>$inval = $designelement-&gt;featurereportermap_list($inval)</dt> 
<dd>This is the unified setter/getter method for the featurereportermap_list slot. <p>If $inval is specified, the setter method is invoked, with no parameters, the getter method is invoked.</p> <p>Input parameters: the optional $inval will invoke the setter method.</p> <p>Return value: for both setter and getter the current value of the featurereportermap_list slot</p> <p>Side effects: none</p> <p>Exceptions: none</p> </dd> 
<dt>$array_ref = $designelement-&gt;<b>getCompositeSequence_list()</b></dt> 
<dd>This method handles the list for the &quot;Bio::MAGE::DesignElement::CompositeSequence&quot; class. It returns a reference to an array of the class objects that have been associated with the package instance. <p>This is useful when retrieving data from parsed MAGE-ML file.</p> </dd> 
<dt>$designelement-&gt;addCompositeSequence(@vals)</dt> 
<dd>This method is an interface for adding &quot;Bio::MAGE::DesignElement::CompositeSequence&quot; objects to the &quot;compositesequence_list&quot; list. It is generally used by generic methods such as those in the XMLWriter. <p>Input parameters: the list of values @vals to add to the owner association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: none</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified , or if any of the objects in @vals is not a subclass of class &quot;Bio::MAGE::DesignElement::CompositeSequence&quot;</p> </dd> 
<dt>$array_ref = $designelement-&gt;<b>getReporter_list()</b></dt> 
<dd>This method handles the list for the &quot;Bio::MAGE::DesignElement::Reporter&quot; class. It returns a reference to an array of the class objects that have been associated with the package instance. <p>This is useful when retrieving data from parsed MAGE-ML file.</p> </dd> 
<dt>$designelement-&gt;addReporter(@vals)</dt> 
<dd>This method is an interface for adding &quot;Bio::MAGE::DesignElement::Reporter&quot; objects to the &quot;reporter_list&quot; list. It is generally used by generic methods such as those in the XMLWriter. <p>Input parameters: the list of values @vals to add to the owner association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: none</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified , or if any of the objects in @vals is not a subclass of class &quot;Bio::MAGE::DesignElement::Reporter&quot;</p> </dd> 
<dt>$array_ref = $designelement-&gt;<b>getCompositeCompositeMap_list()</b></dt> 
<dd>This method handles the list for the &quot;Bio::MAGE::DesignElement::CompositeCompositeMap&quot; class. It returns a reference to an array of the class objects that have been associated with the package instance. <p>This is useful when retrieving data from parsed MAGE-ML file.</p> </dd> 
<dt>$designelement-&gt;addCompositeCompositeMap(@vals)</dt> 
<dd>This method is an interface for adding &quot;Bio::MAGE::DesignElement::CompositeCompositeMap&quot; objects to the &quot;compositecompositemap_list&quot; list. It is generally used by generic methods such as those in the XMLWriter. <p>Input parameters: the list of values @vals to add to the owner association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: none</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified , or if any of the objects in @vals is not a subclass of class &quot;Bio::MAGE::DesignElement::CompositeCompositeMap&quot;</p> </dd> 
<dt>$array_ref = $designelement-&gt;<b>getReporterCompositeMap_list()</b></dt> 
<dd>This method handles the list for the &quot;Bio::MAGE::DesignElement::ReporterCompositeMap&quot; class. It returns a reference to an array of the class objects that have been associated with the package instance. <p>This is useful when retrieving data from parsed MAGE-ML file.</p> </dd> 
<dt>$designelement-&gt;addReporterCompositeMap(@vals)</dt> 
<dd>This method is an interface for adding &quot;Bio::MAGE::DesignElement::ReporterCompositeMap&quot; objects to the &quot;reportercompositemap_list&quot; list. It is generally used by generic methods such as those in the XMLWriter. <p>Input parameters: the list of values @vals to add to the owner association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: none</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified , or if any of the objects in @vals is not a subclass of class &quot;Bio::MAGE::DesignElement::ReporterCompositeMap&quot;</p> </dd> 
<dt>$array_ref = $designelement-&gt;<b>getFeatureReporterMap_list()</b></dt> 
<dd>This method handles the list for the &quot;Bio::MAGE::DesignElement::FeatureReporterMap&quot; class. It returns a reference to an array of the class objects that have been associated with the package instance. <p>This is useful when retrieving data from parsed MAGE-ML file.</p> </dd> 
<dt>$designelement-&gt;addFeatureReporterMap(@vals)</dt> 
<dd>This method is an interface for adding &quot;Bio::MAGE::DesignElement::FeatureReporterMap&quot; objects to the &quot;featurereportermap_list&quot; list. It is generally used by generic methods such as those in the XMLWriter. <p>Input parameters: the list of values @vals to add to the owner association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: none</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified , or if any of the objects in @vals is not a subclass of class &quot;Bio::MAGE::DesignElement::FeatureReporterMap&quot;</p> </dd> 
<dt>$designelement-&gt;obj2xml($writer)</dt> 
<dd>Write out this object, and all sub-objects, as XML using the supplied $writer to actually do the XML formatting. <p>Input parameters: $writer must be an XML writer, e.g. an instance of Bio::MAGE::XML::Writer. It must have methods: <b>write_start_tag()</b>, <b>write_end_tag()</b>, and <b>obj2xml()</b>.</p> <p>Return value: none</p> <p>Side effects: all writing is delegated to the $writer - it's <b>write_start_tag()</b> and <b>write_end_tag()</b> methods are invoked with the appropriate data, and all class sub-objects of the &quot;Bio::MAGE::DesignElement&quot; instance will have their <b>obj2xml()</b> methods invoked in turn. By allowing the $writer to do the actual formatting of the output XML, it enables the user to precisely control the format.</p> <p>Exceptions: will call &quot;croak()&quot; if no identifier has been set for the &quot;Bio::MAGE::DesignElement&quot; instance.</p> </dd> 
<dt>$designelement-&gt;register($obj)</dt> 
<dd>Store an object for later writing as XML. <p>Input parameters: object to be added to the list of registered objects.</p> <p>Return value: none</p> <p>Side effects: if $obj needs to be stored by this class, a reference will be stored in the correct XML list for this class.</p> <p>Exceptions: none</p> </dd>
</dl> <h2>SLOTS, ATTRIBUTES, AND ASSOCIATIONS</h2>
<p>In the Perl implementation of MAGE-OM classes, there are three types of class data members: &quot;slots&quot;, &quot;attributes&quot;, and &quot;associations&quot;.</p> <h3>SLOTS</h3>
<p>This API uses the term &quot;slot&quot; to indicate a data member of the class that was not present in the UML model and is used for mainly internal purposes - use only if you understand the inner workings of the API. Most often slots are used by generic methods such as those in the XML writing and reading classes.</p>
<p>Slots are implemented using unified getter/setter methods:</p>
<dl> 
<dt>$var = $obj-&gt;<b>slot_name()</b>;</dt> 
<dd>Retrieves the current value of the slot.</dd> 
<dt>$new_var = $obj-&gt;slot_name($new_var);</dt> 
<dd>Store $new_var in the slot - the return value is also $new_var.</dd> 
<dt>@names = $obj-&gt;<b>get_slot_names()</b></dt> 
<dd>Returns the list of all slots in the class.</dd>
</dl>
<p><b>DATA CHECKING</b>: No data type checking is made for these methods.</p> <h3>ATTRIBUTES AND ASSOCIATIONS</h3>
<p>The terms &quot;attribute&quot; and &quot;association&quot; indicate data members of the class that were specified directly from the UML model.</p>
<p>In the Perl implementation of MAGE-OM classes, association and attribute accessors are implemented using three separate methods:</p>
<dl> 
<dt>get*</dt> 
<dd>Retrieves the current value. <p><b>NOTE</b>: For associations, if the association has list cardinality, an array reference is returned.</p> <p><b>DATA CHECKING</b>: Ensure that no argument is provided.</p> </dd> 
<dt>set*</dt> 
<dd>Sets the current value, <b>replacing</b> any existing value. <p><b>NOTE</b>: For associations, if the association has list cardinality, the argument must be an array reference. Because of this, you probably should be using the add* methods.</p> <p><b>DATA CHECKING</b>: For attributes, ensure that a single value is provided as the argument. For associations, if the association has list cardinality, ensure that the argument is a reference to an array of instances of the correct MAGE-OM class, otherwise ensure that there is a single argument of the correct MAGE-OM class.</p> </dd> 
<dt>add*</dt> 
<dd><b>NOTE</b>: Only present in associations with list cardinality. <p>Appends a list of objects to any values that may already be stored in the association.</p> <p><b>DATA CHECKING</b>: Ensure that all arguments are of the correct MAGE-OM class.</p> </dd>
</dl> <h3>GENERIC METHODS</h3>
<p>The unified base class of all MAGE-OM classes, &quot;Bio::MAGE::Base&quot;, provides a set of generic methods that will operate on slots, attributes, and associations:</p>
<dl> 
<dt>$val = $obj-&gt;get_slot($name)</dt> 
 
<dt>\@list_ref = $obj-&gt;get_slots(@name_list);</dt> 
 
<dt>$val = $obj-&gt;set_slot($name,$val)</dt> 
 
<dt>$obj-&gt;set_slots(%parameters)</dt> 
 
<dt>$obj-&gt;set_slots(\@name_list, \@value_list)</dt> 
<dd>See elsewhere in this page for a detailed description of these methods.</dd>
</dl> <h2>BUGS</h2>
<p>Please send bug reports to the project mailing list: (mged-mage 'at' lists 'dot' sf 'dot' net)</p> <h2>AUTHOR</h2>
<p>Jason E. Stewart (jasons 'at' cpan 'dot' org)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
