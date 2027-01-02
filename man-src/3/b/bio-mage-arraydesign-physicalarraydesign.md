---
title: "Bio::MAGE::ArrayDesign::PhysicalArrayDesign(3)"
name: "bio-mage-arraydesign-physicalarraydesign"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-mage-arraydesign-physicalarraydesign/"
description: "Bio::MAGE::ArrayDesign::PhysicalArrayDesign – Class for the MAGE-OM API"
---

<p>Bio::MAGE::ArrayDesign::PhysicalArrayDesign – Class for the MAGE-OM API</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::MAGE::ArrayDesign::PhysicalArrayDesign
  # creating an empty instance
  my $physicalarraydesign = Bio::MAGE::ArrayDesign::PhysicalArrayDesign-&gt;new();
  # creating an instance with existing data
  my $physicalarraydesign = Bio::MAGE::ArrayDesign::PhysicalArrayDesign-&gt;new(
        numberOfFeatures=&gt;$numberoffeatures_val,
        version=&gt;$version_val,
        name=&gt;$name_val,
        identifier=&gt;$identifier_val,
        auditTrail=&gt;\@audit_list,
        propertySets=&gt;\@namevaluetype_list,
        surfaceType=&gt;$ontologyentry_ref,
        designProviders=&gt;\@contact_list,
        protocolApplications=&gt;\@protocolapplication_list,
        reporterGroups=&gt;\@reportergroup_list,
        zoneGroups=&gt;\@zonegroup_list,
        featureGroups=&gt;\@featuregroup_list,
        descriptions=&gt;\@description_list,
        security=&gt;$security_ref,
        compositeGroups=&gt;\@compositegroup_list,
  );
  # 'numberOfFeatures' attribute
  my $numberOfFeatures_val = $physicalarraydesign-&gt;numberOfFeatures(); # getter
  $physicalarraydesign-&gt;numberOfFeatures($value); # setter
  # 'version' attribute
  my $version_val = $physicalarraydesign-&gt;version(); # getter
  $physicalarraydesign-&gt;version($value); # setter
  # 'name' attribute
  my $name_val = $physicalarraydesign-&gt;name(); # getter
  $physicalarraydesign-&gt;name($value); # setter
  # 'identifier' attribute
  my $identifier_val = $physicalarraydesign-&gt;identifier(); # getter
  $physicalarraydesign-&gt;identifier($value); # setter
  # 'auditTrail' association
  my $audit_array_ref = $physicalarraydesign-&gt;auditTrail(); # getter
  $physicalarraydesign-&gt;auditTrail(\@audit_list); # setter
  # 'propertySets' association
  my $namevaluetype_array_ref = $physicalarraydesign-&gt;propertySets(); # getter
  $physicalarraydesign-&gt;propertySets(\@namevaluetype_list); # setter
  # 'surfaceType' association
  my $ontologyentry_ref = $physicalarraydesign-&gt;surfaceType(); # getter
  $physicalarraydesign-&gt;surfaceType($ontologyentry_ref); # setter
  # 'designProviders' association
  my $contact_array_ref = $physicalarraydesign-&gt;designProviders(); # getter
  $physicalarraydesign-&gt;designProviders(\@contact_list); # setter
  # 'protocolApplications' association
  my $protocolapplication_array_ref = $physicalarraydesign-&gt;protocolApplications(); # getter
  $physicalarraydesign-&gt;protocolApplications(\@protocolapplication_list); # setter
  # 'reporterGroups' association
  my $reportergroup_array_ref = $physicalarraydesign-&gt;reporterGroups(); # getter
  $physicalarraydesign-&gt;reporterGroups(\@reportergroup_list); # setter
  # 'zoneGroups' association
  my $zonegroup_array_ref = $physicalarraydesign-&gt;zoneGroups(); # getter
  $physicalarraydesign-&gt;zoneGroups(\@zonegroup_list); # setter
  # 'featureGroups' association
  my $featuregroup_array_ref = $physicalarraydesign-&gt;featureGroups(); # getter
  $physicalarraydesign-&gt;featureGroups(\@featuregroup_list); # setter
  # 'descriptions' association
  my $description_array_ref = $physicalarraydesign-&gt;descriptions(); # getter
  $physicalarraydesign-&gt;descriptions(\@description_list); # setter
  # 'security' association
  my $security_ref = $physicalarraydesign-&gt;security(); # getter
  $physicalarraydesign-&gt;security($security_ref); # setter
  # 'compositeGroups' association
  my $compositegroup_array_ref = $physicalarraydesign-&gt;compositeGroups(); # getter
  $physicalarraydesign-&gt;compositeGroups(\@compositegroup_list); # setter</code></pre><h2>DESCRIPTION</h2>
<p>From the MAGE-OM documentation for the &quot;PhysicalArrayDesign&quot; class:</p>
<p>A design that is expected to be used to manufacture physical arrays.</p> <h2>INHERITANCE</h2>
<p>Bio::MAGE::ArrayDesign::PhysicalArrayDesign has the following superclasses:</p>
<dl> 
<dt>•</dt> 
<dd>Bio::MAGE::ArrayDesign::ArrayDesign</dd>
</dl> <h2>CLASS METHODS</h2>
<p>The following methods can all be called without first having an instance of the class via the Bio::MAGE::ArrayDesign::PhysicalArrayDesign-&gt;<b>methodname()</b> syntax.</p>
<dl> 
<dt><b>new()</b></dt> 
 
<dt>new(%args)</dt> 
<dd>The object constructor &quot;new()&quot; accepts the following optional named-value style arguments:</dd>
</dl> <ul> <li>numberOfFeatures <p>Sets the value of the &quot;numberOfFeatures&quot; attribute (this attribute was inherited from class &quot;Bio::MAGE::ArrayDesign::ArrayDesign&quot;).</p> </li> <li>version <p>Sets the value of the &quot;version&quot; attribute (this attribute was inherited from class &quot;Bio::MAGE::ArrayDesign::ArrayDesign&quot;).</p> </li> <li>name <p>Sets the value of the &quot;name&quot; attribute (this attribute was inherited from class &quot;Bio::MAGE::Identifiable&quot;).</p> </li> <li>identifier <p>Sets the value of the &quot;identifier&quot; attribute (this attribute was inherited from class &quot;Bio::MAGE::Identifiable&quot;).</p> </li> <li>auditTrail <p>Sets the value of the &quot;auditTrail&quot; association (this association was inherited from class &quot;Bio::MAGE::Describable&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;.</p> </li> <li>propertySets <p>Sets the value of the &quot;propertySets&quot; association (this association was inherited from class &quot;Bio::MAGE::Extendable&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::NameValueType&quot;.</p> </li> <li>surfaceType <p>Sets the value of the &quot;surfaceType&quot; association</p> <p>The value must be of type: instance of &quot;Bio::MAGE::Description::OntologyEntry&quot;.</p> </li> <li>designProviders <p>Sets the value of the &quot;designProviders&quot; association (this association was inherited from class &quot;Bio::MAGE::ArrayDesign::ArrayDesign&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::AuditAndSecurity::Contact&quot;.</p> </li> <li>reporterGroups <p>Sets the value of the &quot;reporterGroups&quot; association (this association was inherited from class &quot;Bio::MAGE::ArrayDesign::ArrayDesign&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::ArrayDesign::ReporterGroup&quot;.</p> </li> <li>protocolApplications <p>Sets the value of the &quot;protocolApplications&quot; association (this association was inherited from class &quot;Bio::MAGE::ArrayDesign::ArrayDesign&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::Protocol::ProtocolApplication&quot;.</p> </li> <li>zoneGroups <p>Sets the value of the &quot;zoneGroups&quot; association</p> <p>The value must be of type: array of &quot;Bio::MAGE::ArrayDesign::ZoneGroup&quot;.</p> </li> <li>descriptions <p>Sets the value of the &quot;descriptions&quot; association (this association was inherited from class &quot;Bio::MAGE::Describable&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::Description::Description&quot;.</p> </li> <li>featureGroups <p>Sets the value of the &quot;featureGroups&quot; association (this association was inherited from class &quot;Bio::MAGE::ArrayDesign::ArrayDesign&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::ArrayDesign::FeatureGroup&quot;.</p> </li> <li>security <p>Sets the value of the &quot;security&quot; association (this association was inherited from class &quot;Bio::MAGE::Describable&quot;).</p> <p>The value must be of type: instance of &quot;Bio::MAGE::AuditAndSecurity::Security&quot;.</p> </li> <li>compositeGroups <p>Sets the value of the &quot;compositeGroups&quot; association (this association was inherited from class &quot;Bio::MAGE::ArrayDesign::ArrayDesign&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::ArrayDesign::CompositeGroup&quot;.</p> </li>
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
<p>&quot;Bio::MAGE::ArrayDesign::PhysicalArrayDesign&quot; has the following attribute accessor methods:</p>
<dl> 
<dt>numberOfFeatures</dt> 
<dd>Methods for the &quot;numberOfFeatures&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>The number of features for this array</p> </dd>
</dl> <dl> 
<dt>$val = $physicalarraydesign-&gt;setNumberOfFeatures($val)</dt> 
<dd>The restricted setter method for the &quot;numberOfFeatures&quot; attribute. <p>Input parameters: the value to which the &quot;numberOfFeatures&quot; attribute will be set</p> <p>Return value: the current value of the &quot;numberOfFeatures&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified</p> </dd> 
<dt>$val = $physicalarraydesign-&gt;<b>getNumberOfFeatures()</b></dt> 
<dd>The restricted getter method for the &quot;numberOfFeatures&quot; attribute. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;numberOfFeatures&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>version</dt> 
<dd>Methods for the &quot;version&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>The version of this design.</p> </dd>
</dl> <dl> 
<dt>$val = $physicalarraydesign-&gt;setVersion($val)</dt> 
<dd>The restricted setter method for the &quot;version&quot; attribute. <p>Input parameters: the value to which the &quot;version&quot; attribute will be set</p> <p>Return value: the current value of the &quot;version&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified</p> </dd> 
<dt>$val = $physicalarraydesign-&gt;<b>getVersion()</b></dt> 
<dd>The restricted getter method for the &quot;version&quot; attribute. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;version&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>name</dt> 
<dd>Methods for the &quot;name&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>The potentially ambiguous common identifier.</p> </dd>
</dl> <dl> 
<dt>$val = $physicalarraydesign-&gt;setName($val)</dt> 
<dd>The restricted setter method for the &quot;name&quot; attribute. <p>Input parameters: the value to which the &quot;name&quot; attribute will be set</p> <p>Return value: the current value of the &quot;name&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified</p> </dd> 
<dt>$val = $physicalarraydesign-&gt;<b>getName()</b></dt> 
<dd>The restricted getter method for the &quot;name&quot; attribute. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;name&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>identifier</dt> 
<dd>Methods for the &quot;identifier&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>An identifier is an unambiguous string that is unique within the scope (i.e. a document, a set of related documents, or a repository) of its use.</p> </dd>
</dl> <dl> 
<dt>$val = $physicalarraydesign-&gt;setIdentifier($val)</dt> 
<dd>The restricted setter method for the &quot;identifier&quot; attribute. <p>Input parameters: the value to which the &quot;identifier&quot; attribute will be set</p> <p>Return value: the current value of the &quot;identifier&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified</p> </dd> 
<dt>$val = $physicalarraydesign-&gt;<b>getIdentifier()</b></dt> 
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
<p>Bio::MAGE::ArrayDesign::PhysicalArrayDesign has the following association accessor methods:</p>
<dl> 
<dt>auditTrail</dt> 
<dd>Methods for the &quot;auditTrail&quot; association. <p>From the MAGE-OM documentation:</p> <p>A list of Audit instances that track changes to the instance of Describable.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $physicalarraydesign-&gt;setAuditTrail($array_ref)</dt> 
<dd>The restricted setter method for the &quot;auditTrail&quot; association. <p>Input parameters: the value to which the &quot;auditTrail&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> <p>Return value: the current value of the &quot;auditTrail&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::AuditAndSecurity::Audit&quot; instances</p> </dd> 
<dt>$array_ref = $physicalarraydesign-&gt;<b>getAuditTrail()</b></dt> 
<dd>The restricted getter method for the &quot;auditTrail&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;auditTrail&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $physicalarraydesign-&gt;addAuditTrail(@vals)</dt> 
<dd>Because the auditTrail association has list cardinality, it may store more than one value. This method adds the current list of objects in the auditTrail association. <p>Input parameters: the list of values @vals to add to the auditTrail association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> </dd>
</dl> 
<dl> 
<dt>propertySets</dt> 
<dd>Methods for the &quot;propertySets&quot; association. <p>From the MAGE-OM documentation:</p> <p>Allows specification of name/value pairs. Meant to primarily help in-house, pipeline processing of instances by providing a place for values that aren't part of the specification proper.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $physicalarraydesign-&gt;setPropertySets($array_ref)</dt> 
<dd>The restricted setter method for the &quot;propertySets&quot; association. <p>Input parameters: the value to which the &quot;propertySets&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::NameValueType&quot;</p> <p>Return value: the current value of the &quot;propertySets&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::NameValueType&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::NameValueType&quot; instances</p> </dd> 
<dt>$array_ref = $physicalarraydesign-&gt;<b>getPropertySets()</b></dt> 
<dd>The restricted getter method for the &quot;propertySets&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;propertySets&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::NameValueType&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $physicalarraydesign-&gt;addPropertySets(@vals)</dt> 
<dd>Because the propertySets association has list cardinality, it may store more than one value. This method adds the current list of objects in the propertySets association. <p>Input parameters: the list of values @vals to add to the propertySets association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::NameValueType&quot;</p> </dd>
</dl> 
<dl> 
<dt>surfaceType</dt> 
<dd>Methods for the &quot;surfaceType&quot; association. <p>From the MAGE-OM documentation:</p> <p>The type of surface from a controlled vocabulary that would include terms such as non-absorptive, absorptive, etc.</p> </dd>
</dl> <dl> 
<dt>$val = $physicalarraydesign-&gt;setSurfaceType($val)</dt> 
<dd>The restricted setter method for the &quot;surfaceType&quot; association. <p>Input parameters: the value to which the &quot;surfaceType&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;surfaceType&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::Description::OntologyEntry&quot;</p> </dd> 
<dt>$val = $physicalarraydesign-&gt;<b>getSurfaceType()</b></dt> 
<dd>The restricted getter method for the &quot;surfaceType&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;surfaceType&quot; association : an instance of type &quot;Bio::MAGE::Description::OntologyEntry&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>designProviders</dt> 
<dd>Methods for the &quot;designProviders&quot; association. <p>From the MAGE-OM documentation:</p> <p>The primary contact for information on the array design</p> </dd>
</dl> <dl> 
<dt>$array_ref = $physicalarraydesign-&gt;setDesignProviders($array_ref)</dt> 
<dd>The restricted setter method for the &quot;designProviders&quot; association. <p>Input parameters: the value to which the &quot;designProviders&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::AuditAndSecurity::Contact&quot;</p> <p>Return value: the current value of the &quot;designProviders&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::AuditAndSecurity::Contact&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::AuditAndSecurity::Contact&quot; instances</p> </dd> 
<dt>$array_ref = $physicalarraydesign-&gt;<b>getDesignProviders()</b></dt> 
<dd>The restricted getter method for the &quot;designProviders&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;designProviders&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::AuditAndSecurity::Contact&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $physicalarraydesign-&gt;addDesignProviders(@vals)</dt> 
<dd>Because the designProviders association has list cardinality, it may store more than one value. This method adds the current list of objects in the designProviders association. <p>Input parameters: the list of values @vals to add to the designProviders association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::AuditAndSecurity::Contact&quot;</p> </dd>
</dl> 
<dl> 
<dt>reporterGroups</dt> 
<dd>Methods for the &quot;reporterGroups&quot; association. <p>From the MAGE-OM documentation:</p> <p>The grouping of like Reporter together. If more than one technology type occurs on the array, such as the mixing of Cloned BioMaterial and Oligos, then there would be multiple ReporterGroups to segregate the technology types.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $physicalarraydesign-&gt;setReporterGroups($array_ref)</dt> 
<dd>The restricted setter method for the &quot;reporterGroups&quot; association. <p>Input parameters: the value to which the &quot;reporterGroups&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::ArrayDesign::ReporterGroup&quot;</p> <p>Return value: the current value of the &quot;reporterGroups&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::ArrayDesign::ReporterGroup&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::ArrayDesign::ReporterGroup&quot; instances</p> </dd> 
<dt>$array_ref = $physicalarraydesign-&gt;<b>getReporterGroups()</b></dt> 
<dd>The restricted getter method for the &quot;reporterGroups&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;reporterGroups&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::ArrayDesign::ReporterGroup&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $physicalarraydesign-&gt;addReporterGroups(@vals)</dt> 
<dd>Because the reporterGroups association has list cardinality, it may store more than one value. This method adds the current list of objects in the reporterGroups association. <p>Input parameters: the list of values @vals to add to the reporterGroups association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::ArrayDesign::ReporterGroup&quot;</p> </dd>
</dl> 
<dl> 
<dt>protocolApplications</dt> 
<dd>Methods for the &quot;protocolApplications&quot; association. <p>From the MAGE-OM documentation:</p> <p>Describes the application of any protocols, such as the methodology used to pick oligos, in the design of the array.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $physicalarraydesign-&gt;setProtocolApplications($array_ref)</dt> 
<dd>The restricted setter method for the &quot;protocolApplications&quot; association. <p>Input parameters: the value to which the &quot;protocolApplications&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::Protocol::ProtocolApplication&quot;</p> <p>Return value: the current value of the &quot;protocolApplications&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Protocol::ProtocolApplication&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::Protocol::ProtocolApplication&quot; instances</p> </dd> 
<dt>$array_ref = $physicalarraydesign-&gt;<b>getProtocolApplications()</b></dt> 
<dd>The restricted getter method for the &quot;protocolApplications&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;protocolApplications&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Protocol::ProtocolApplication&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $physicalarraydesign-&gt;addProtocolApplications(@vals)</dt> 
<dd>Because the protocolApplications association has list cardinality, it may store more than one value. This method adds the current list of objects in the protocolApplications association. <p>Input parameters: the list of values @vals to add to the protocolApplications association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::Protocol::ProtocolApplication&quot;</p> </dd>
</dl> 
<dl> 
<dt>zoneGroups</dt> 
<dd>Methods for the &quot;zoneGroups&quot; association. <p>From the MAGE-OM documentation:</p> <p>In the case where the array design is specified by one or more zones, allows specifying where those zones are located.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $physicalarraydesign-&gt;setZoneGroups($array_ref)</dt> 
<dd>The restricted setter method for the &quot;zoneGroups&quot; association. <p>Input parameters: the value to which the &quot;zoneGroups&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::ArrayDesign::ZoneGroup&quot;</p> <p>Return value: the current value of the &quot;zoneGroups&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::ArrayDesign::ZoneGroup&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::ArrayDesign::ZoneGroup&quot; instances</p> </dd> 
<dt>$array_ref = $physicalarraydesign-&gt;<b>getZoneGroups()</b></dt> 
<dd>The restricted getter method for the &quot;zoneGroups&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;zoneGroups&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::ArrayDesign::ZoneGroup&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $physicalarraydesign-&gt;addZoneGroups(@vals)</dt> 
<dd>Because the zoneGroups association has list cardinality, it may store more than one value. This method adds the current list of objects in the zoneGroups association. <p>Input parameters: the list of values @vals to add to the zoneGroups association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::ArrayDesign::ZoneGroup&quot;</p> </dd>
</dl> 
<dl> 
<dt>descriptions</dt> 
<dd>Methods for the &quot;descriptions&quot; association. <p>From the MAGE-OM documentation:</p> <p>Free hand text descriptions. Makes available the associations of Description to an instance of Describable.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $physicalarraydesign-&gt;setDescriptions($array_ref)</dt> 
<dd>The restricted setter method for the &quot;descriptions&quot; association. <p>Input parameters: the value to which the &quot;descriptions&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::Description::Description&quot;</p> <p>Return value: the current value of the &quot;descriptions&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Description::Description&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::Description::Description&quot; instances</p> </dd> 
<dt>$array_ref = $physicalarraydesign-&gt;<b>getDescriptions()</b></dt> 
<dd>The restricted getter method for the &quot;descriptions&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;descriptions&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Description::Description&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $physicalarraydesign-&gt;addDescriptions(@vals)</dt> 
<dd>Because the descriptions association has list cardinality, it may store more than one value. This method adds the current list of objects in the descriptions association. <p>Input parameters: the list of values @vals to add to the descriptions association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::Description::Description&quot;</p> </dd>
</dl> 
<dl> 
<dt>featureGroups</dt> 
<dd>Methods for the &quot;featureGroups&quot; association. <p>From the MAGE-OM documentation:</p> <p>The grouping of like Features together. Typically for a physical array design, this will be a single grouping of features whose type might be PCR Product or Oligo. If more than one technology type occurs on the array, such as the mixing of Cloned BioMaterial and Oligos, then there would be multiple FeatureGroups to segregate the technology types.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $physicalarraydesign-&gt;setFeatureGroups($array_ref)</dt> 
<dd>The restricted setter method for the &quot;featureGroups&quot; association. <p>Input parameters: the value to which the &quot;featureGroups&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::ArrayDesign::FeatureGroup&quot;</p> <p>Return value: the current value of the &quot;featureGroups&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::ArrayDesign::FeatureGroup&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::ArrayDesign::FeatureGroup&quot; instances</p> </dd> 
<dt>$array_ref = $physicalarraydesign-&gt;<b>getFeatureGroups()</b></dt> 
<dd>The restricted getter method for the &quot;featureGroups&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;featureGroups&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::ArrayDesign::FeatureGroup&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $physicalarraydesign-&gt;addFeatureGroups(@vals)</dt> 
<dd>Because the featureGroups association has list cardinality, it may store more than one value. This method adds the current list of objects in the featureGroups association. <p>Input parameters: the list of values @vals to add to the featureGroups association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::ArrayDesign::FeatureGroup&quot;</p> </dd>
</dl> 
<dl> 
<dt>security</dt> 
<dd>Methods for the &quot;security&quot; association. <p>From the MAGE-OM documentation:</p> <p>Information on the security for the instance of the class.</p> </dd>
</dl> <dl> 
<dt>$val = $physicalarraydesign-&gt;setSecurity($val)</dt> 
<dd>The restricted setter method for the &quot;security&quot; association. <p>Input parameters: the value to which the &quot;security&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;security&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::AuditAndSecurity::Security&quot;</p> </dd> 
<dt>$val = $physicalarraydesign-&gt;<b>getSecurity()</b></dt> 
<dd>The restricted getter method for the &quot;security&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;security&quot; association : an instance of type &quot;Bio::MAGE::AuditAndSecurity::Security&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>compositeGroups</dt> 
<dd>Methods for the &quot;compositeGroups&quot; association. <p>From the MAGE-OM documentation:</p> <p>The grouping of like CompositeSequence together. If more than one technology type occurs on the array, such as the mixing of Cloned BioMaterial and Oligos, then there would be multiple CompositeGroups to segregate the technology types.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $physicalarraydesign-&gt;setCompositeGroups($array_ref)</dt> 
<dd>The restricted setter method for the &quot;compositeGroups&quot; association. <p>Input parameters: the value to which the &quot;compositeGroups&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::ArrayDesign::CompositeGroup&quot;</p> <p>Return value: the current value of the &quot;compositeGroups&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::ArrayDesign::CompositeGroup&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::ArrayDesign::CompositeGroup&quot; instances</p> </dd> 
<dt>$array_ref = $physicalarraydesign-&gt;<b>getCompositeGroups()</b></dt> 
<dd>The restricted getter method for the &quot;compositeGroups&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;compositeGroups&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::ArrayDesign::CompositeGroup&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $physicalarraydesign-&gt;addCompositeGroups(@vals)</dt> 
<dd>Because the compositeGroups association has list cardinality, it may store more than one value. This method adds the current list of objects in the compositeGroups association. <p>Input parameters: the list of values @vals to add to the compositeGroups association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::ArrayDesign::CompositeGroup&quot;</p> </dd>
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
<dt>Around line 467:</dt> 
<dd>'=item' outside of any '=over'</dd> 
<dt>Around line 552:</dt> 
<dd>You forgot a '=back' before '=head2'</dd> 
<dt>Around line 868:</dt> 
<dd>Expected '=item 2'</dd> 
<dt>Around line 873:</dt> 
<dd>Expected '=item 3'</dd> 
<dt>Around line 878:</dt> 
<dd>Expected '=item 4'</dd>
</dl>
