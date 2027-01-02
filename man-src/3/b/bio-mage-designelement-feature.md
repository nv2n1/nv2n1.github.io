---
title: "Bio::MAGE::DesignElement::Feature(3)"
name: "bio-mage-designelement-feature"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-mage-designelement-feature/"
description: "Bio::MAGE::DesignElement::Feature – Class for the MAGE-OM API"
---

<p>Bio::MAGE::DesignElement::Feature – Class for the MAGE-OM API</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::MAGE::DesignElement::Feature
  # creating an empty instance
  my $feature = Bio::MAGE::DesignElement::Feature-&gt;new();
  # creating an instance with existing data
  my $feature = Bio::MAGE::DesignElement::Feature-&gt;new(
        name=&gt;$name_val,
        identifier=&gt;$identifier_val,
        controlType=&gt;$ontologyentry_ref,
        zone=&gt;$zone_ref,
        controlledFeatures=&gt;\@feature_list,
        position=&gt;$position_ref,
        auditTrail=&gt;\@audit_list,
        propertySets=&gt;\@namevaluetype_list,
        descriptions=&gt;\@description_list,
        security=&gt;$security_ref,
        featureGroup=&gt;$featuregroup_ref,
        featureLocation=&gt;$featurelocation_ref,
        controlFeatures=&gt;\@feature_list,
  );
  # 'name' attribute
  my $name_val = $feature-&gt;name(); # getter
  $feature-&gt;name($value); # setter
  # 'identifier' attribute
  my $identifier_val = $feature-&gt;identifier(); # getter
  $feature-&gt;identifier($value); # setter
  # 'controlType' association
  my $ontologyentry_ref = $feature-&gt;controlType(); # getter
  $feature-&gt;controlType($ontologyentry_ref); # setter
  # 'zone' association
  my $zone_ref = $feature-&gt;zone(); # getter
  $feature-&gt;zone($zone_ref); # setter
  # 'controlledFeatures' association
  my $feature_array_ref = $feature-&gt;controlledFeatures(); # getter
  $feature-&gt;controlledFeatures(\@feature_list); # setter
  # 'position' association
  my $position_ref = $feature-&gt;position(); # getter
  $feature-&gt;position($position_ref); # setter
  # 'auditTrail' association
  my $audit_array_ref = $feature-&gt;auditTrail(); # getter
  $feature-&gt;auditTrail(\@audit_list); # setter
  # 'propertySets' association
  my $namevaluetype_array_ref = $feature-&gt;propertySets(); # getter
  $feature-&gt;propertySets(\@namevaluetype_list); # setter
  # 'descriptions' association
  my $description_array_ref = $feature-&gt;descriptions(); # getter
  $feature-&gt;descriptions(\@description_list); # setter
  # 'security' association
  my $security_ref = $feature-&gt;security(); # getter
  $feature-&gt;security($security_ref); # setter
  # 'featureGroup' association
  my $featuregroup_ref = $feature-&gt;featureGroup(); # getter
  $feature-&gt;featureGroup($featuregroup_ref); # setter
  # 'featureLocation' association
  my $featurelocation_ref = $feature-&gt;featureLocation(); # getter
  $feature-&gt;featureLocation($featurelocation_ref); # setter
  # 'controlFeatures' association
  my $feature_array_ref = $feature-&gt;controlFeatures(); # getter
  $feature-&gt;controlFeatures(\@feature_list); # setter</code></pre><h2>DESCRIPTION</h2>
<p>From the MAGE-OM documentation for the &quot;Feature&quot; class:</p>
<p>An intended position on an array.</p> <h2>INHERITANCE</h2>
<p>Bio::MAGE::DesignElement::Feature has the following superclasses:</p>
<dl> 
<dt>•</dt> 
<dd>Bio::MAGE::DesignElement::DesignElement</dd>
</dl> <h2>CLASS METHODS</h2>
<p>The following methods can all be called without first having an instance of the class via the Bio::MAGE::DesignElement::Feature-&gt;<b>methodname()</b> syntax.</p>
<dl> 
<dt><b>new()</b></dt> 
 
<dt>new(%args)</dt> 
<dd>The object constructor &quot;new()&quot; accepts the following optional named-value style arguments:</dd>
</dl> <ul> <li>name <p>Sets the value of the &quot;name&quot; attribute (this attribute was inherited from class &quot;Bio::MAGE::Identifiable&quot;).</p> </li> <li>identifier <p>Sets the value of the &quot;identifier&quot; attribute (this attribute was inherited from class &quot;Bio::MAGE::Identifiable&quot;).</p> </li> <li>controlType <p>Sets the value of the &quot;controlType&quot; association (this association was inherited from class &quot;Bio::MAGE::DesignElement::DesignElement&quot;).</p> <p>The value must be of type: instance of &quot;Bio::MAGE::Description::OntologyEntry&quot;.</p> </li> <li>controlledFeatures <p>Sets the value of the &quot;controlledFeatures&quot; association</p> <p>The value must be of type: array of &quot;Bio::MAGE::DesignElement::Feature&quot;.</p> </li> <li>zone <p>Sets the value of the &quot;zone&quot; association</p> <p>The value must be of type: instance of &quot;Bio::MAGE::ArrayDesign::Zone&quot;.</p> </li> <li>auditTrail <p>Sets the value of the &quot;auditTrail&quot; association (this association was inherited from class &quot;Bio::MAGE::Describable&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;.</p> </li> <li>position <p>Sets the value of the &quot;position&quot; association</p> <p>The value must be of type: instance of &quot;Bio::MAGE::DesignElement::Position&quot;.</p> </li> <li>propertySets <p>Sets the value of the &quot;propertySets&quot; association (this association was inherited from class &quot;Bio::MAGE::Extendable&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::NameValueType&quot;.</p> </li> <li>descriptions <p>Sets the value of the &quot;descriptions&quot; association (this association was inherited from class &quot;Bio::MAGE::Describable&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::Description::Description&quot;.</p> </li> <li>security <p>Sets the value of the &quot;security&quot; association (this association was inherited from class &quot;Bio::MAGE::Describable&quot;).</p> <p>The value must be of type: instance of &quot;Bio::MAGE::AuditAndSecurity::Security&quot;.</p> </li> <li>featureGroup <p>Sets the value of the &quot;featureGroup&quot; association</p> <p>The value must be of type: instance of &quot;Bio::MAGE::ArrayDesign::FeatureGroup&quot;.</p> </li> <li>featureLocation <p>Sets the value of the &quot;featureLocation&quot; association</p> <p>The value must be of type: instance of &quot;Bio::MAGE::DesignElement::FeatureLocation&quot;.</p> </li> <li>controlFeatures <p>Sets the value of the &quot;controlFeatures&quot; association</p> <p>The value must be of type: array of &quot;Bio::MAGE::DesignElement::Feature&quot;.</p> </li>
</ul> 
<dl> 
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
</dl> <h3>ATTRIBUTES</h3>
<p>Attributes are simple data types that belong to a single instance of a class. In the Perl implementation of the MAGE-OM classes, the interface to attributes is implemented using separate setter and getter methods for each attribute.</p>
<p>&quot;Bio::MAGE::DesignElement::Feature&quot; has the following attribute accessor methods:</p>
<dl> 
<dt>name</dt> 
<dd>Methods for the &quot;name&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>The potentially ambiguous common identifier.</p> </dd>
</dl> <dl> 
<dt>$val = $feature-&gt;setName($val)</dt> 
<dd>The restricted setter method for the &quot;name&quot; attribute. <p>Input parameters: the value to which the &quot;name&quot; attribute will be set</p> <p>Return value: the current value of the &quot;name&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified</p> </dd> 
<dt>$val = $feature-&gt;<b>getName()</b></dt> 
<dd>The restricted getter method for the &quot;name&quot; attribute. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;name&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>identifier</dt> 
<dd>Methods for the &quot;identifier&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>An identifier is an unambiguous string that is unique within the scope (i.e. a document, a set of related documents, or a repository) of its use.</p> </dd>
</dl> <dl> 
<dt>$val = $feature-&gt;setIdentifier($val)</dt> 
<dd>The restricted setter method for the &quot;identifier&quot; attribute. <p>Input parameters: the value to which the &quot;identifier&quot; attribute will be set</p> <p>Return value: the current value of the &quot;identifier&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified</p> </dd> 
<dt>$val = $feature-&gt;<b>getIdentifier()</b></dt> 
<dd>The restricted getter method for the &quot;identifier&quot; attribute. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;identifier&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl>  <h3>ASSOCIATIONS</h3>
<p>Associations are references to other classes. Associations in MAGE-OM have a cardinality that determines the minimum and maximum number of instances of the 'other' class that maybe included in the association:</p>
<dl> 
<dt>1.</dt> 
<dd>There <b>must</b> be exactly one item in the association, i.e. this is a mandatory data field.</dd> 
<dt>2.</dt> 
<dd>0..1 <p>There <b>may</b> be one item in the association, i.e. this is an optional data field.</p> </dd> 
<dt>3.</dt> 
<dd>1..N <p>There <b>must</b> be one or more items in the association, i.e. this is a mandatory data field, with list cardinality.</p> </dd> 
<dt>4.</dt> 
<dd>0..N <p>There <b>may</b> be one or more items in the association, i.e. this is an optional data field, with list cardinality.</p> </dd>
</dl>
<p>Bio::MAGE::DesignElement::Feature has the following association accessor methods:</p>
<dl> 
<dt>controlType</dt> 
<dd>Methods for the &quot;controlType&quot; association. <p>From the MAGE-OM documentation:</p> <p>If the design element represents a control, the type of control it is (normalization, deletion, negative, positive, etc.)</p> </dd>
</dl> <dl> 
<dt>$val = $feature-&gt;setControlType($val)</dt> 
<dd>The restricted setter method for the &quot;controlType&quot; association. <p>Input parameters: the value to which the &quot;controlType&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;controlType&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::Description::OntologyEntry&quot;</p> </dd> 
<dt>$val = $feature-&gt;<b>getControlType()</b></dt> 
<dd>The restricted getter method for the &quot;controlType&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;controlType&quot; association : an instance of type &quot;Bio::MAGE::Description::OntologyEntry&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>controlledFeatures</dt> 
<dd>Methods for the &quot;controlledFeatures&quot; association. <p>From the MAGE-OM documentation:</p> <p>Associates features with their control features.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $feature-&gt;setControlledFeatures($array_ref)</dt> 
<dd>The restricted setter method for the &quot;controlledFeatures&quot; association. <p>Input parameters: the value to which the &quot;controlledFeatures&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::DesignElement::Feature&quot;</p> <p>Return value: the current value of the &quot;controlledFeatures&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::DesignElement::Feature&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::DesignElement::Feature&quot; instances</p> </dd> 
<dt>$array_ref = $feature-&gt;<b>getControlledFeatures()</b></dt> 
<dd>The restricted getter method for the &quot;controlledFeatures&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;controlledFeatures&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::DesignElement::Feature&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $feature-&gt;addControlledFeatures(@vals)</dt> 
<dd>Because the controlledFeatures association has list cardinality, it may store more than one value. This method adds the current list of objects in the controlledFeatures association. <p>Input parameters: the list of values @vals to add to the controlledFeatures association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::DesignElement::Feature&quot;</p> </dd>
</dl> 
<dl> 
<dt>zone</dt> 
<dd>Methods for the &quot;zone&quot; association. <p>From the MAGE-OM documentation:</p> <p>A reference to the zone this feature is in.</p> </dd>
</dl> <dl> 
<dt>$val = $feature-&gt;setZone($val)</dt> 
<dd>The restricted setter method for the &quot;zone&quot; association. <p>Input parameters: the value to which the &quot;zone&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;zone&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::ArrayDesign::Zone&quot;</p> </dd> 
<dt>$val = $feature-&gt;<b>getZone()</b></dt> 
<dd>The restricted getter method for the &quot;zone&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;zone&quot; association : an instance of type &quot;Bio::MAGE::ArrayDesign::Zone&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>auditTrail</dt> 
<dd>Methods for the &quot;auditTrail&quot; association. <p>From the MAGE-OM documentation:</p> <p>A list of Audit instances that track changes to the instance of Describable.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $feature-&gt;setAuditTrail($array_ref)</dt> 
<dd>The restricted setter method for the &quot;auditTrail&quot; association. <p>Input parameters: the value to which the &quot;auditTrail&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> <p>Return value: the current value of the &quot;auditTrail&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::AuditAndSecurity::Audit&quot; instances</p> </dd> 
<dt>$array_ref = $feature-&gt;<b>getAuditTrail()</b></dt> 
<dd>The restricted getter method for the &quot;auditTrail&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;auditTrail&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $feature-&gt;addAuditTrail(@vals)</dt> 
<dd>Because the auditTrail association has list cardinality, it may store more than one value. This method adds the current list of objects in the auditTrail association. <p>Input parameters: the list of values @vals to add to the auditTrail association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> </dd>
</dl> 
<dl> 
<dt>position</dt> 
<dd>Methods for the &quot;position&quot; association. <p>From the MAGE-OM documentation:</p> <p>The position of the feature on the array, relative to the top, left corner.</p> </dd>
</dl> <dl> 
<dt>$val = $feature-&gt;setPosition($val)</dt> 
<dd>The restricted setter method for the &quot;position&quot; association. <p>Input parameters: the value to which the &quot;position&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;position&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::DesignElement::Position&quot;</p> </dd> 
<dt>$val = $feature-&gt;<b>getPosition()</b></dt> 
<dd>The restricted getter method for the &quot;position&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;position&quot; association : an instance of type &quot;Bio::MAGE::DesignElement::Position&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>propertySets</dt> 
<dd>Methods for the &quot;propertySets&quot; association. <p>From the MAGE-OM documentation:</p> <p>Allows specification of name/value pairs. Meant to primarily help in-house, pipeline processing of instances by providing a place for values that aren't part of the specification proper.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $feature-&gt;setPropertySets($array_ref)</dt> 
<dd>The restricted setter method for the &quot;propertySets&quot; association. <p>Input parameters: the value to which the &quot;propertySets&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::NameValueType&quot;</p> <p>Return value: the current value of the &quot;propertySets&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::NameValueType&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::NameValueType&quot; instances</p> </dd> 
<dt>$array_ref = $feature-&gt;<b>getPropertySets()</b></dt> 
<dd>The restricted getter method for the &quot;propertySets&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;propertySets&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::NameValueType&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $feature-&gt;addPropertySets(@vals)</dt> 
<dd>Because the propertySets association has list cardinality, it may store more than one value. This method adds the current list of objects in the propertySets association. <p>Input parameters: the list of values @vals to add to the propertySets association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::NameValueType&quot;</p> </dd>
</dl> 
<dl> 
<dt>descriptions</dt> 
<dd>Methods for the &quot;descriptions&quot; association. <p>From the MAGE-OM documentation:</p> <p>Free hand text descriptions. Makes available the associations of Description to an instance of Describable.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $feature-&gt;setDescriptions($array_ref)</dt> 
<dd>The restricted setter method for the &quot;descriptions&quot; association. <p>Input parameters: the value to which the &quot;descriptions&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::Description::Description&quot;</p> <p>Return value: the current value of the &quot;descriptions&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Description::Description&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::Description::Description&quot; instances</p> </dd> 
<dt>$array_ref = $feature-&gt;<b>getDescriptions()</b></dt> 
<dd>The restricted getter method for the &quot;descriptions&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;descriptions&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Description::Description&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $feature-&gt;addDescriptions(@vals)</dt> 
<dd>Because the descriptions association has list cardinality, it may store more than one value. This method adds the current list of objects in the descriptions association. <p>Input parameters: the list of values @vals to add to the descriptions association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::Description::Description&quot;</p> </dd>
</dl> 
<dl> 
<dt>security</dt> 
<dd>Methods for the &quot;security&quot; association. <p>From the MAGE-OM documentation:</p> <p>Information on the security for the instance of the class.</p> </dd>
</dl> <dl> 
<dt>$val = $feature-&gt;setSecurity($val)</dt> 
<dd>The restricted setter method for the &quot;security&quot; association. <p>Input parameters: the value to which the &quot;security&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;security&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::AuditAndSecurity::Security&quot;</p> </dd> 
<dt>$val = $feature-&gt;<b>getSecurity()</b></dt> 
<dd>The restricted getter method for the &quot;security&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;security&quot; association : an instance of type &quot;Bio::MAGE::AuditAndSecurity::Security&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>featureGroup</dt> 
<dd>Methods for the &quot;featureGroup&quot; association. <p>From the MAGE-OM documentation:</p> <p>The features that belong to this group.</p> </dd>
</dl> <dl> 
<dt>$val = $feature-&gt;setFeatureGroup($val)</dt> 
<dd>The restricted setter method for the &quot;featureGroup&quot; association. <p>Input parameters: the value to which the &quot;featureGroup&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;featureGroup&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::ArrayDesign::FeatureGroup&quot;</p> </dd> 
<dt>$val = $feature-&gt;<b>getFeatureGroup()</b></dt> 
<dd>The restricted getter method for the &quot;featureGroup&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;featureGroup&quot; association : an instance of type &quot;Bio::MAGE::ArrayDesign::FeatureGroup&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>featureLocation</dt> 
<dd>Methods for the &quot;featureLocation&quot; association. <p>From the MAGE-OM documentation:</p> <p>Location of this feature relative to a grid.</p> </dd>
</dl> <dl> 
<dt>$val = $feature-&gt;setFeatureLocation($val)</dt> 
<dd>The restricted setter method for the &quot;featureLocation&quot; association. <p>Input parameters: the value to which the &quot;featureLocation&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;featureLocation&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::DesignElement::FeatureLocation&quot;</p> </dd> 
<dt>$val = $feature-&gt;<b>getFeatureLocation()</b></dt> 
<dd>The restricted getter method for the &quot;featureLocation&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;featureLocation&quot; association : an instance of type &quot;Bio::MAGE::DesignElement::FeatureLocation&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>controlFeatures</dt> 
<dd>Methods for the &quot;controlFeatures&quot; association. <p>From the MAGE-OM documentation:</p> <p>Associates features with their control features.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $feature-&gt;setControlFeatures($array_ref)</dt> 
<dd>The restricted setter method for the &quot;controlFeatures&quot; association. <p>Input parameters: the value to which the &quot;controlFeatures&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::DesignElement::Feature&quot;</p> <p>Return value: the current value of the &quot;controlFeatures&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::DesignElement::Feature&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::DesignElement::Feature&quot; instances</p> </dd> 
<dt>$array_ref = $feature-&gt;<b>getControlFeatures()</b></dt> 
<dd>The restricted getter method for the &quot;controlFeatures&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;controlFeatures&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::DesignElement::Feature&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $feature-&gt;addControlFeatures(@vals)</dt> 
<dd>Because the controlFeatures association has list cardinality, it may store more than one value. This method adds the current list of objects in the controlFeatures association. <p>Input parameters: the list of values @vals to add to the controlFeatures association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::DesignElement::Feature&quot;</p> </dd>
</dl> <p>sub initialize {</p>

<pre>  my $self = shift;
  return 1;
</pre>
<p>}</p> <h2>SLOTS, ATTRIBUTES, AND ASSOCIATIONS</h2>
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
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 528:</dt> 
<dd>'=item' outside of any '=over'</dd> 
<dt>Around line 613:</dt> 
<dd>You forgot a '=back' before '=head2'</dd> 
<dt>Around line 785:</dt> 
<dd>Expected '=item 2'</dd> 
<dt>Around line 790:</dt> 
<dd>Expected '=item 3'</dd> 
<dt>Around line 795:</dt> 
<dd>Expected '=item 4'</dd>
</dl>
