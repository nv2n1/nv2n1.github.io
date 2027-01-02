---
title: "Bio::MAGE::BioMaterial::Treatment(3)"
name: "bio-mage-biomaterial-treatment"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-mage-biomaterial-treatment/"
description: "Bio::MAGE::BioMaterial::Treatment – Class for the MAGE-OM API"
---

<p>Bio::MAGE::BioMaterial::Treatment – Class for the MAGE-OM API</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::MAGE::BioMaterial::Treatment
  # creating an empty instance
  my $treatment = Bio::MAGE::BioMaterial::Treatment-&gt;new();
  # creating an instance with existing data
  my $treatment = Bio::MAGE::BioMaterial::Treatment-&gt;new(
        identifier=&gt;$identifier_val,
        order=&gt;$order_val,
        name=&gt;$name_val,
        sourceBioMaterialMeasurements=&gt;\@biomaterialmeasurement_list,
        auditTrail=&gt;\@audit_list,
        propertySets=&gt;\@namevaluetype_list,
        protocolApplications=&gt;\@protocolapplication_list,
        descriptions=&gt;\@description_list,
        security=&gt;$security_ref,
        action=&gt;$ontologyentry_ref,
        actionMeasurement=&gt;$measurement_ref,
        compoundMeasurements=&gt;\@compoundmeasurement_list,
  );
  # 'identifier' attribute
  my $identifier_val = $treatment-&gt;identifier(); # getter
  $treatment-&gt;identifier($value); # setter
  # 'order' attribute
  my $order_val = $treatment-&gt;order(); # getter
  $treatment-&gt;order($value); # setter
  # 'name' attribute
  my $name_val = $treatment-&gt;name(); # getter
  $treatment-&gt;name($value); # setter
  # 'sourceBioMaterialMeasurements' association
  my $biomaterialmeasurement_array_ref = $treatment-&gt;sourceBioMaterialMeasurements(); # getter
  $treatment-&gt;sourceBioMaterialMeasurements(\@biomaterialmeasurement_list); # setter
  # 'auditTrail' association
  my $audit_array_ref = $treatment-&gt;auditTrail(); # getter
  $treatment-&gt;auditTrail(\@audit_list); # setter
  # 'propertySets' association
  my $namevaluetype_array_ref = $treatment-&gt;propertySets(); # getter
  $treatment-&gt;propertySets(\@namevaluetype_list); # setter
  # 'protocolApplications' association
  my $protocolapplication_array_ref = $treatment-&gt;protocolApplications(); # getter
  $treatment-&gt;protocolApplications(\@protocolapplication_list); # setter
  # 'descriptions' association
  my $description_array_ref = $treatment-&gt;descriptions(); # getter
  $treatment-&gt;descriptions(\@description_list); # setter
  # 'security' association
  my $security_ref = $treatment-&gt;security(); # getter
  $treatment-&gt;security($security_ref); # setter
  # 'action' association
  my $ontologyentry_ref = $treatment-&gt;action(); # getter
  $treatment-&gt;action($ontologyentry_ref); # setter
  # 'actionMeasurement' association
  my $measurement_ref = $treatment-&gt;actionMeasurement(); # getter
  $treatment-&gt;actionMeasurement($measurement_ref); # setter
  # 'compoundMeasurements' association
  my $compoundmeasurement_array_ref = $treatment-&gt;compoundMeasurements(); # getter
  $treatment-&gt;compoundMeasurements(\@compoundmeasurement_list); # setter</code></pre><h2>DESCRIPTION</h2>
<p>From the MAGE-OM documentation for the &quot;Treatment&quot; class:</p>
<p>The process by which a biomaterial is created (from source biomaterials). Treatments have an order and an action.</p> <h2>INHERITANCE</h2>
<p>Bio::MAGE::BioMaterial::Treatment has the following superclasses:</p>
<dl> 
<dt>•</dt> 
<dd>Bio::MAGE::BioEvent::BioEvent</dd>
</dl> <h2>CLASS METHODS</h2>
<p>The following methods can all be called without first having an instance of the class via the Bio::MAGE::BioMaterial::Treatment-&gt;<b>methodname()</b> syntax.</p>
<dl> 
<dt><b>new()</b></dt> 
 
<dt>new(%args)</dt> 
<dd>The object constructor &quot;new()&quot; accepts the following optional named-value style arguments:</dd>
</dl> <ul> <li>identifier <p>Sets the value of the &quot;identifier&quot; attribute (this attribute was inherited from class &quot;Bio::MAGE::Identifiable&quot;).</p> </li> <li>order <p>Sets the value of the &quot;order&quot; attribute</p> </li> <li>name <p>Sets the value of the &quot;name&quot; attribute (this attribute was inherited from class &quot;Bio::MAGE::Identifiable&quot;).</p> </li> <li>sourceBioMaterialMeasurements <p>Sets the value of the &quot;sourceBioMaterialMeasurements&quot; association</p> <p>The value must be of type: array of &quot;Bio::MAGE::BioMaterial::BioMaterialMeasurement&quot;.</p> </li> <li>auditTrail <p>Sets the value of the &quot;auditTrail&quot; association (this association was inherited from class &quot;Bio::MAGE::Describable&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;.</p> </li> <li>propertySets <p>Sets the value of the &quot;propertySets&quot; association (this association was inherited from class &quot;Bio::MAGE::Extendable&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::NameValueType&quot;.</p> </li> <li>protocolApplications <p>Sets the value of the &quot;protocolApplications&quot; association (this association was inherited from class &quot;Bio::MAGE::BioEvent::BioEvent&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::Protocol::ProtocolApplication&quot;.</p> </li> <li>descriptions <p>Sets the value of the &quot;descriptions&quot; association (this association was inherited from class &quot;Bio::MAGE::Describable&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::Description::Description&quot;.</p> </li> <li>action <p>Sets the value of the &quot;action&quot; association</p> <p>The value must be of type: instance of &quot;Bio::MAGE::Description::OntologyEntry&quot;.</p> </li> <li>security <p>Sets the value of the &quot;security&quot; association (this association was inherited from class &quot;Bio::MAGE::Describable&quot;).</p> <p>The value must be of type: instance of &quot;Bio::MAGE::AuditAndSecurity::Security&quot;.</p> </li> <li>compoundMeasurements <p>Sets the value of the &quot;compoundMeasurements&quot; association</p> <p>The value must be of type: array of &quot;Bio::MAGE::BioMaterial::CompoundMeasurement&quot;.</p> </li> <li>actionMeasurement <p>Sets the value of the &quot;actionMeasurement&quot; association</p> <p>The value must be of type: instance of &quot;Bio::MAGE::Measurement::Measurement&quot;.</p> </li>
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
<p>&quot;Bio::MAGE::BioMaterial::Treatment&quot; has the following attribute accessor methods:</p>
<dl> 
<dt>identifier</dt> 
<dd>Methods for the &quot;identifier&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>An identifier is an unambiguous string that is unique within the scope (i.e. a document, a set of related documents, or a repository) of its use.</p> </dd>
</dl> <dl> 
<dt>$val = $treatment-&gt;setIdentifier($val)</dt> 
<dd>The restricted setter method for the &quot;identifier&quot; attribute. <p>Input parameters: the value to which the &quot;identifier&quot; attribute will be set</p> <p>Return value: the current value of the &quot;identifier&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified</p> </dd> 
<dt>$val = $treatment-&gt;<b>getIdentifier()</b></dt> 
<dd>The restricted getter method for the &quot;identifier&quot; attribute. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;identifier&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>order</dt> 
<dd>Methods for the &quot;order&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>The chronological order in which a treatment occurred (in relation to other treatments). More than one treatment can have the same chronological order indicating that they happened (or were caused to happen) simultaneously.</p> </dd>
</dl> <dl> 
<dt>$val = $treatment-&gt;setOrder($val)</dt> 
<dd>The restricted setter method for the &quot;order&quot; attribute. <p>Input parameters: the value to which the &quot;order&quot; attribute will be set</p> <p>Return value: the current value of the &quot;order&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified</p> </dd> 
<dt>$val = $treatment-&gt;<b>getOrder()</b></dt> 
<dd>The restricted getter method for the &quot;order&quot; attribute. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;order&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>name</dt> 
<dd>Methods for the &quot;name&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>The potentially ambiguous common identifier.</p> </dd>
</dl> <dl> 
<dt>$val = $treatment-&gt;setName($val)</dt> 
<dd>The restricted setter method for the &quot;name&quot; attribute. <p>Input parameters: the value to which the &quot;name&quot; attribute will be set</p> <p>Return value: the current value of the &quot;name&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified</p> </dd> 
<dt>$val = $treatment-&gt;<b>getName()</b></dt> 
<dd>The restricted getter method for the &quot;name&quot; attribute. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;name&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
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
<p>Bio::MAGE::BioMaterial::Treatment has the following association accessor methods:</p>
<dl> 
<dt>sourceBioMaterialMeasurements</dt> 
<dd>Methods for the &quot;sourceBioMaterialMeasurements&quot; association. <p>From the MAGE-OM documentation:</p> <p>The BioMaterials and the amounts used in the treatment</p> </dd>
</dl> <dl> 
<dt>$array_ref = $treatment-&gt;setSourceBioMaterialMeasurements($array_ref)</dt> 
<dd>The restricted setter method for the &quot;sourceBioMaterialMeasurements&quot; association. <p>Input parameters: the value to which the &quot;sourceBioMaterialMeasurements&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::BioMaterial::BioMaterialMeasurement&quot;</p> <p>Return value: the current value of the &quot;sourceBioMaterialMeasurements&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::BioMaterial::BioMaterialMeasurement&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::BioMaterial::BioMaterialMeasurement&quot; instances</p> </dd> 
<dt>$array_ref = $treatment-&gt;<b>getSourceBioMaterialMeasurements()</b></dt> 
<dd>The restricted getter method for the &quot;sourceBioMaterialMeasurements&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;sourceBioMaterialMeasurements&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::BioMaterial::BioMaterialMeasurement&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $treatment-&gt;addSourceBioMaterialMeasurements(@vals)</dt> 
<dd>Because the sourceBioMaterialMeasurements association has list cardinality, it may store more than one value. This method adds the current list of objects in the sourceBioMaterialMeasurements association. <p>Input parameters: the list of values @vals to add to the sourceBioMaterialMeasurements association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::BioMaterial::BioMaterialMeasurement&quot;</p> </dd>
</dl> 
<dl> 
<dt>auditTrail</dt> 
<dd>Methods for the &quot;auditTrail&quot; association. <p>From the MAGE-OM documentation:</p> <p>A list of Audit instances that track changes to the instance of Describable.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $treatment-&gt;setAuditTrail($array_ref)</dt> 
<dd>The restricted setter method for the &quot;auditTrail&quot; association. <p>Input parameters: the value to which the &quot;auditTrail&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> <p>Return value: the current value of the &quot;auditTrail&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::AuditAndSecurity::Audit&quot; instances</p> </dd> 
<dt>$array_ref = $treatment-&gt;<b>getAuditTrail()</b></dt> 
<dd>The restricted getter method for the &quot;auditTrail&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;auditTrail&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $treatment-&gt;addAuditTrail(@vals)</dt> 
<dd>Because the auditTrail association has list cardinality, it may store more than one value. This method adds the current list of objects in the auditTrail association. <p>Input parameters: the list of values @vals to add to the auditTrail association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> </dd>
</dl> 
<dl> 
<dt>propertySets</dt> 
<dd>Methods for the &quot;propertySets&quot; association. <p>From the MAGE-OM documentation:</p> <p>Allows specification of name/value pairs. Meant to primarily help in-house, pipeline processing of instances by providing a place for values that aren't part of the specification proper.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $treatment-&gt;setPropertySets($array_ref)</dt> 
<dd>The restricted setter method for the &quot;propertySets&quot; association. <p>Input parameters: the value to which the &quot;propertySets&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::NameValueType&quot;</p> <p>Return value: the current value of the &quot;propertySets&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::NameValueType&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::NameValueType&quot; instances</p> </dd> 
<dt>$array_ref = $treatment-&gt;<b>getPropertySets()</b></dt> 
<dd>The restricted getter method for the &quot;propertySets&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;propertySets&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::NameValueType&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $treatment-&gt;addPropertySets(@vals)</dt> 
<dd>Because the propertySets association has list cardinality, it may store more than one value. This method adds the current list of objects in the propertySets association. <p>Input parameters: the list of values @vals to add to the propertySets association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::NameValueType&quot;</p> </dd>
</dl> 
<dl> 
<dt>protocolApplications</dt> 
<dd>Methods for the &quot;protocolApplications&quot; association. <p>From the MAGE-OM documentation:</p> <p>The applied protocols to the BioEvent.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $treatment-&gt;setProtocolApplications($array_ref)</dt> 
<dd>The restricted setter method for the &quot;protocolApplications&quot; association. <p>Input parameters: the value to which the &quot;protocolApplications&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::Protocol::ProtocolApplication&quot;</p> <p>Return value: the current value of the &quot;protocolApplications&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Protocol::ProtocolApplication&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::Protocol::ProtocolApplication&quot; instances</p> </dd> 
<dt>$array_ref = $treatment-&gt;<b>getProtocolApplications()</b></dt> 
<dd>The restricted getter method for the &quot;protocolApplications&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;protocolApplications&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Protocol::ProtocolApplication&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $treatment-&gt;addProtocolApplications(@vals)</dt> 
<dd>Because the protocolApplications association has list cardinality, it may store more than one value. This method adds the current list of objects in the protocolApplications association. <p>Input parameters: the list of values @vals to add to the protocolApplications association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::Protocol::ProtocolApplication&quot;</p> </dd>
</dl> 
<dl> 
<dt>descriptions</dt> 
<dd>Methods for the &quot;descriptions&quot; association. <p>From the MAGE-OM documentation:</p> <p>Free hand text descriptions. Makes available the associations of Description to an instance of Describable.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $treatment-&gt;setDescriptions($array_ref)</dt> 
<dd>The restricted setter method for the &quot;descriptions&quot; association. <p>Input parameters: the value to which the &quot;descriptions&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::Description::Description&quot;</p> <p>Return value: the current value of the &quot;descriptions&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Description::Description&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::Description::Description&quot; instances</p> </dd> 
<dt>$array_ref = $treatment-&gt;<b>getDescriptions()</b></dt> 
<dd>The restricted getter method for the &quot;descriptions&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;descriptions&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Description::Description&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $treatment-&gt;addDescriptions(@vals)</dt> 
<dd>Because the descriptions association has list cardinality, it may store more than one value. This method adds the current list of objects in the descriptions association. <p>Input parameters: the list of values @vals to add to the descriptions association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::Description::Description&quot;</p> </dd>
</dl> 
<dl> 
<dt>action</dt> 
<dd>Methods for the &quot;action&quot; association. <p>From the MAGE-OM documentation:</p> <p>The event that occurred (e.g. grow, wait, add, etc...). The actions should be a recommended vocabulary</p> </dd>
</dl> <dl> 
<dt>$val = $treatment-&gt;setAction($val)</dt> 
<dd>The restricted setter method for the &quot;action&quot; association. <p>Input parameters: the value to which the &quot;action&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;action&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::Description::OntologyEntry&quot;</p> </dd> 
<dt>$val = $treatment-&gt;<b>getAction()</b></dt> 
<dd>The restricted getter method for the &quot;action&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;action&quot; association : an instance of type &quot;Bio::MAGE::Description::OntologyEntry&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>security</dt> 
<dd>Methods for the &quot;security&quot; association. <p>From the MAGE-OM documentation:</p> <p>Information on the security for the instance of the class.</p> </dd>
</dl> <dl> 
<dt>$val = $treatment-&gt;setSecurity($val)</dt> 
<dd>The restricted setter method for the &quot;security&quot; association. <p>Input parameters: the value to which the &quot;security&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;security&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::AuditAndSecurity::Security&quot;</p> </dd> 
<dt>$val = $treatment-&gt;<b>getSecurity()</b></dt> 
<dd>The restricted getter method for the &quot;security&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;security&quot; association : an instance of type &quot;Bio::MAGE::AuditAndSecurity::Security&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>compoundMeasurements</dt> 
<dd>Methods for the &quot;compoundMeasurements&quot; association. <p>From the MAGE-OM documentation:</p> <p>The compounds and their amounts used in the treatment.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $treatment-&gt;setCompoundMeasurements($array_ref)</dt> 
<dd>The restricted setter method for the &quot;compoundMeasurements&quot; association. <p>Input parameters: the value to which the &quot;compoundMeasurements&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::BioMaterial::CompoundMeasurement&quot;</p> <p>Return value: the current value of the &quot;compoundMeasurements&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::BioMaterial::CompoundMeasurement&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::BioMaterial::CompoundMeasurement&quot; instances</p> </dd> 
<dt>$array_ref = $treatment-&gt;<b>getCompoundMeasurements()</b></dt> 
<dd>The restricted getter method for the &quot;compoundMeasurements&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;compoundMeasurements&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::BioMaterial::CompoundMeasurement&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $treatment-&gt;addCompoundMeasurements(@vals)</dt> 
<dd>Because the compoundMeasurements association has list cardinality, it may store more than one value. This method adds the current list of objects in the compoundMeasurements association. <p>Input parameters: the list of values @vals to add to the compoundMeasurements association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::BioMaterial::CompoundMeasurement&quot;</p> </dd>
</dl> 
<dl> 
<dt>actionMeasurement</dt> 
<dd>Methods for the &quot;actionMeasurement&quot; association. <p>From the MAGE-OM documentation:</p> <p>Measures events like duration, centrifuge speed, etc.</p> </dd>
</dl> <dl> 
<dt>$val = $treatment-&gt;setActionMeasurement($val)</dt> 
<dd>The restricted setter method for the &quot;actionMeasurement&quot; association. <p>Input parameters: the value to which the &quot;actionMeasurement&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;actionMeasurement&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::Measurement::Measurement&quot;</p> </dd> 
<dt>$val = $treatment-&gt;<b>getActionMeasurement()</b></dt> 
<dd>The restricted getter method for the &quot;actionMeasurement&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;actionMeasurement&quot; association : an instance of type &quot;Bio::MAGE::Measurement::Measurement&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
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
<dt>Around line 470:</dt> 
<dd>'=item' outside of any '=over'</dd> 
<dt>Around line 555:</dt> 
<dd>You forgot a '=back' before '=head2'</dd> 
<dt>Around line 799:</dt> 
<dd>Expected '=item 2'</dd> 
<dt>Around line 804:</dt> 
<dd>Expected '=item 3'</dd> 
<dt>Around line 809:</dt> 
<dd>Expected '=item 4'</dd>
</dl>
