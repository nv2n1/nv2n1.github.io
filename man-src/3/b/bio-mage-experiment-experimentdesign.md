---
title: "Bio::MAGE::Experiment::ExperimentDesign(3)"
name: "bio-mage-experiment-experimentdesign"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-mage-experiment-experimentdesign/"
description: "Bio::MAGE::Experiment::ExperimentDesign – Class for the MAGE-OM API"
---

<p>Bio::MAGE::Experiment::ExperimentDesign – Class for the MAGE-OM API</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::MAGE::Experiment::ExperimentDesign
  # creating an empty instance
  my $experimentdesign = Bio::MAGE::Experiment::ExperimentDesign-&gt;new();
  # creating an instance with existing data
  my $experimentdesign = Bio::MAGE::Experiment::ExperimentDesign-&gt;new(
        replicateDescription=&gt;$description_ref,
        experimentalFactors=&gt;\@experimentalfactor_list,
        types=&gt;\@ontologyentry_list,
        qualityControlDescription=&gt;$description_ref,
        normalizationDescription=&gt;$description_ref,
        auditTrail=&gt;\@audit_list,
        propertySets=&gt;\@namevaluetype_list,
        topLevelBioAssays=&gt;\@bioassay_list,
        descriptions=&gt;\@description_list,
        security=&gt;$security_ref,
  );
  # 'replicateDescription' association
  my $description_ref = $experimentdesign-&gt;replicateDescription(); # getter
  $experimentdesign-&gt;replicateDescription($description_ref); # setter
  # 'experimentalFactors' association
  my $experimentalfactor_array_ref = $experimentdesign-&gt;experimentalFactors(); # getter
  $experimentdesign-&gt;experimentalFactors(\@experimentalfactor_list); # setter
  # 'types' association
  my $ontologyentry_array_ref = $experimentdesign-&gt;types(); # getter
  $experimentdesign-&gt;types(\@ontologyentry_list); # setter
  # 'qualityControlDescription' association
  my $description_ref = $experimentdesign-&gt;qualityControlDescription(); # getter
  $experimentdesign-&gt;qualityControlDescription($description_ref); # setter
  # 'normalizationDescription' association
  my $description_ref = $experimentdesign-&gt;normalizationDescription(); # getter
  $experimentdesign-&gt;normalizationDescription($description_ref); # setter
  # 'auditTrail' association
  my $audit_array_ref = $experimentdesign-&gt;auditTrail(); # getter
  $experimentdesign-&gt;auditTrail(\@audit_list); # setter
  # 'propertySets' association
  my $namevaluetype_array_ref = $experimentdesign-&gt;propertySets(); # getter
  $experimentdesign-&gt;propertySets(\@namevaluetype_list); # setter
  # 'topLevelBioAssays' association
  my $bioassay_array_ref = $experimentdesign-&gt;topLevelBioAssays(); # getter
  $experimentdesign-&gt;topLevelBioAssays(\@bioassay_list); # setter
  # 'descriptions' association
  my $description_array_ref = $experimentdesign-&gt;descriptions(); # getter
  $experimentdesign-&gt;descriptions(\@description_list); # setter
  # 'security' association
  my $security_ref = $experimentdesign-&gt;security(); # getter
  $experimentdesign-&gt;security($security_ref); # setter</code></pre><h2>DESCRIPTION</h2>
<p>From the MAGE-OM documentation for the &quot;ExperimentDesign&quot; class:</p>
<p>The ExperimentDesign is the description and collection of ExperimentalFactors and the hierarchy of BioAssays to which they pertain.</p> <h2>INHERITANCE</h2>
<p>Bio::MAGE::Experiment::ExperimentDesign has the following superclasses:</p>
<dl> 
<dt>•</dt> 
<dd>Bio::MAGE::Describable</dd>
</dl> <h2>CLASS METHODS</h2>
<p>The following methods can all be called without first having an instance of the class via the Bio::MAGE::Experiment::ExperimentDesign-&gt;<b>methodname()</b> syntax.</p>
<dl> 
<dt><b>new()</b></dt> 
 
<dt>new(%args)</dt> 
<dd>The object constructor &quot;new()&quot; accepts the following optional named-value style arguments:</dd>
</dl> <ul> <li>replicateDescription <p>Sets the value of the &quot;replicateDescription&quot; association</p> <p>The value must be of type: instance of &quot;Bio::MAGE::Description::Description&quot;.</p> </li> <li>types <p>Sets the value of the &quot;types&quot; association</p> <p>The value must be of type: array of &quot;Bio::MAGE::Description::OntologyEntry&quot;.</p> </li> <li>experimentalFactors <p>Sets the value of the &quot;experimentalFactors&quot; association</p> <p>The value must be of type: array of &quot;Bio::MAGE::Experiment::ExperimentalFactor&quot;.</p> </li> <li>qualityControlDescription <p>Sets the value of the &quot;qualityControlDescription&quot; association</p> <p>The value must be of type: instance of &quot;Bio::MAGE::Description::Description&quot;.</p> </li> <li>auditTrail <p>Sets the value of the &quot;auditTrail&quot; association (this association was inherited from class &quot;Bio::MAGE::Describable&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;.</p> </li> <li>normalizationDescription <p>Sets the value of the &quot;normalizationDescription&quot; association</p> <p>The value must be of type: instance of &quot;Bio::MAGE::Description::Description&quot;.</p> </li> <li>propertySets <p>Sets the value of the &quot;propertySets&quot; association (this association was inherited from class &quot;Bio::MAGE::Extendable&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::NameValueType&quot;.</p> </li> <li>descriptions <p>Sets the value of the &quot;descriptions&quot; association (this association was inherited from class &quot;Bio::MAGE::Describable&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::Description::Description&quot;.</p> </li> <li>topLevelBioAssays <p>Sets the value of the &quot;topLevelBioAssays&quot; association</p> <p>The value must be of type: array of &quot;Bio::MAGE::BioAssay::BioAssay&quot;.</p> </li> <li>security <p>Sets the value of the &quot;security&quot; association (this association was inherited from class &quot;Bio::MAGE::Describable&quot;).</p> <p>The value must be of type: instance of &quot;Bio::MAGE::AuditAndSecurity::Security&quot;.</p> </li>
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
<p>&quot;Bio::MAGE::Experiment::ExperimentDesign&quot; has the following attribute accessor methods:</p> <h3>ASSOCIATIONS</h3>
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
<p>Bio::MAGE::Experiment::ExperimentDesign has the following association accessor methods:</p>
<dl> 
<dt>replicateDescription</dt> 
<dd>Methods for the &quot;replicateDescription&quot; association. <p>From the MAGE-OM documentation:</p> <p>Description of the replicate strategy of the Experiment.</p> </dd>
</dl> <dl> 
<dt>$val = $experimentdesign-&gt;setReplicateDescription($val)</dt> 
<dd>The restricted setter method for the &quot;replicateDescription&quot; association. <p>Input parameters: the value to which the &quot;replicateDescription&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;replicateDescription&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::Description::Description&quot;</p> </dd> 
<dt>$val = $experimentdesign-&gt;<b>getReplicateDescription()</b></dt> 
<dd>The restricted getter method for the &quot;replicateDescription&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;replicateDescription&quot; association : an instance of type &quot;Bio::MAGE::Description::Description&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>types</dt> 
<dd>Methods for the &quot;types&quot; association. <p>From the MAGE-OM documentation:</p> <p>Classification of an experiment. For example 'normal vs. diseased', 'treated vs. untreated', 'time course', 'tiling', etc.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $experimentdesign-&gt;setTypes($array_ref)</dt> 
<dd>The restricted setter method for the &quot;types&quot; association. <p>Input parameters: the value to which the &quot;types&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::Description::OntologyEntry&quot;</p> <p>Return value: the current value of the &quot;types&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Description::OntologyEntry&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::Description::OntologyEntry&quot; instances</p> </dd> 
<dt>$array_ref = $experimentdesign-&gt;<b>getTypes()</b></dt> 
<dd>The restricted getter method for the &quot;types&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;types&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Description::OntologyEntry&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $experimentdesign-&gt;addTypes(@vals)</dt> 
<dd>Because the types association has list cardinality, it may store more than one value. This method adds the current list of objects in the types association. <p>Input parameters: the list of values @vals to add to the types association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::Description::OntologyEntry&quot;</p> </dd>
</dl> 
<dl> 
<dt>experimentalFactors</dt> 
<dd>Methods for the &quot;experimentalFactors&quot; association. <p>From the MAGE-OM documentation:</p> <p>The description of the factors (TimeCourse, Dosage, etc.) that group the BioAssays.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $experimentdesign-&gt;setExperimentalFactors($array_ref)</dt> 
<dd>The restricted setter method for the &quot;experimentalFactors&quot; association. <p>Input parameters: the value to which the &quot;experimentalFactors&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::Experiment::ExperimentalFactor&quot;</p> <p>Return value: the current value of the &quot;experimentalFactors&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Experiment::ExperimentalFactor&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::Experiment::ExperimentalFactor&quot; instances</p> </dd> 
<dt>$array_ref = $experimentdesign-&gt;<b>getExperimentalFactors()</b></dt> 
<dd>The restricted getter method for the &quot;experimentalFactors&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;experimentalFactors&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Experiment::ExperimentalFactor&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $experimentdesign-&gt;addExperimentalFactors(@vals)</dt> 
<dd>Because the experimentalFactors association has list cardinality, it may store more than one value. This method adds the current list of objects in the experimentalFactors association. <p>Input parameters: the list of values @vals to add to the experimentalFactors association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::Experiment::ExperimentalFactor&quot;</p> </dd>
</dl> 
<dl> 
<dt>qualityControlDescription</dt> 
<dd>Methods for the &quot;qualityControlDescription&quot; association. <p>From the MAGE-OM documentation:</p> <p>Description of the quality control aspects of the Experiment.</p> </dd>
</dl> <dl> 
<dt>$val = $experimentdesign-&gt;setQualityControlDescription($val)</dt> 
<dd>The restricted setter method for the &quot;qualityControlDescription&quot; association. <p>Input parameters: the value to which the &quot;qualityControlDescription&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;qualityControlDescription&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::Description::Description&quot;</p> </dd> 
<dt>$val = $experimentdesign-&gt;<b>getQualityControlDescription()</b></dt> 
<dd>The restricted getter method for the &quot;qualityControlDescription&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;qualityControlDescription&quot; association : an instance of type &quot;Bio::MAGE::Description::Description&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>auditTrail</dt> 
<dd>Methods for the &quot;auditTrail&quot; association. <p>From the MAGE-OM documentation:</p> <p>A list of Audit instances that track changes to the instance of Describable.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $experimentdesign-&gt;setAuditTrail($array_ref)</dt> 
<dd>The restricted setter method for the &quot;auditTrail&quot; association. <p>Input parameters: the value to which the &quot;auditTrail&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> <p>Return value: the current value of the &quot;auditTrail&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::AuditAndSecurity::Audit&quot; instances</p> </dd> 
<dt>$array_ref = $experimentdesign-&gt;<b>getAuditTrail()</b></dt> 
<dd>The restricted getter method for the &quot;auditTrail&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;auditTrail&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $experimentdesign-&gt;addAuditTrail(@vals)</dt> 
<dd>Because the auditTrail association has list cardinality, it may store more than one value. This method adds the current list of objects in the auditTrail association. <p>Input parameters: the list of values @vals to add to the auditTrail association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> </dd>
</dl> 
<dl> 
<dt>normalizationDescription</dt> 
<dd>Methods for the &quot;normalizationDescription&quot; association. <p>From the MAGE-OM documentation:</p> <p>Description of the normalization strategy of the Experiment.</p> </dd>
</dl> <dl> 
<dt>$val = $experimentdesign-&gt;setNormalizationDescription($val)</dt> 
<dd>The restricted setter method for the &quot;normalizationDescription&quot; association. <p>Input parameters: the value to which the &quot;normalizationDescription&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;normalizationDescription&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::Description::Description&quot;</p> </dd> 
<dt>$val = $experimentdesign-&gt;<b>getNormalizationDescription()</b></dt> 
<dd>The restricted getter method for the &quot;normalizationDescription&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;normalizationDescription&quot; association : an instance of type &quot;Bio::MAGE::Description::Description&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>propertySets</dt> 
<dd>Methods for the &quot;propertySets&quot; association. <p>From the MAGE-OM documentation:</p> <p>Allows specification of name/value pairs. Meant to primarily help in-house, pipeline processing of instances by providing a place for values that aren't part of the specification proper.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $experimentdesign-&gt;setPropertySets($array_ref)</dt> 
<dd>The restricted setter method for the &quot;propertySets&quot; association. <p>Input parameters: the value to which the &quot;propertySets&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::NameValueType&quot;</p> <p>Return value: the current value of the &quot;propertySets&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::NameValueType&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::NameValueType&quot; instances</p> </dd> 
<dt>$array_ref = $experimentdesign-&gt;<b>getPropertySets()</b></dt> 
<dd>The restricted getter method for the &quot;propertySets&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;propertySets&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::NameValueType&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $experimentdesign-&gt;addPropertySets(@vals)</dt> 
<dd>Because the propertySets association has list cardinality, it may store more than one value. This method adds the current list of objects in the propertySets association. <p>Input parameters: the list of values @vals to add to the propertySets association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::NameValueType&quot;</p> </dd>
</dl> 
<dl> 
<dt>descriptions</dt> 
<dd>Methods for the &quot;descriptions&quot; association. <p>From the MAGE-OM documentation:</p> <p>Free hand text descriptions. Makes available the associations of Description to an instance of Describable.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $experimentdesign-&gt;setDescriptions($array_ref)</dt> 
<dd>The restricted setter method for the &quot;descriptions&quot; association. <p>Input parameters: the value to which the &quot;descriptions&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::Description::Description&quot;</p> <p>Return value: the current value of the &quot;descriptions&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Description::Description&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::Description::Description&quot; instances</p> </dd> 
<dt>$array_ref = $experimentdesign-&gt;<b>getDescriptions()</b></dt> 
<dd>The restricted getter method for the &quot;descriptions&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;descriptions&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Description::Description&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $experimentdesign-&gt;addDescriptions(@vals)</dt> 
<dd>Because the descriptions association has list cardinality, it may store more than one value. This method adds the current list of objects in the descriptions association. <p>Input parameters: the list of values @vals to add to the descriptions association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::Description::Description&quot;</p> </dd>
</dl> 
<dl> 
<dt>topLevelBioAssays</dt> 
<dd>Methods for the &quot;topLevelBioAssays&quot; association. <p>From the MAGE-OM documentation:</p> <p>The organization of the BioAssays as specified by the ExperimentDesign (TimeCourse, Dosage, etc.)</p> </dd>
</dl> <dl> 
<dt>$array_ref = $experimentdesign-&gt;setTopLevelBioAssays($array_ref)</dt> 
<dd>The restricted setter method for the &quot;topLevelBioAssays&quot; association. <p>Input parameters: the value to which the &quot;topLevelBioAssays&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::BioAssay::BioAssay&quot;</p> <p>Return value: the current value of the &quot;topLevelBioAssays&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::BioAssay::BioAssay&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::BioAssay::BioAssay&quot; instances</p> </dd> 
<dt>$array_ref = $experimentdesign-&gt;<b>getTopLevelBioAssays()</b></dt> 
<dd>The restricted getter method for the &quot;topLevelBioAssays&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;topLevelBioAssays&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::BioAssay::BioAssay&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $experimentdesign-&gt;addTopLevelBioAssays(@vals)</dt> 
<dd>Because the topLevelBioAssays association has list cardinality, it may store more than one value. This method adds the current list of objects in the topLevelBioAssays association. <p>Input parameters: the list of values @vals to add to the topLevelBioAssays association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::BioAssay::BioAssay&quot;</p> </dd>
</dl> 
<dl> 
<dt>security</dt> 
<dd>Methods for the &quot;security&quot; association. <p>From the MAGE-OM documentation:</p> <p>Information on the security for the instance of the class.</p> </dd>
</dl> <dl> 
<dt>$val = $experimentdesign-&gt;setSecurity($val)</dt> 
<dd>The restricted setter method for the &quot;security&quot; association. <p>Input parameters: the value to which the &quot;security&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;security&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::AuditAndSecurity::Security&quot;</p> </dd> 
<dt>$val = $experimentdesign-&gt;<b>getSecurity()</b></dt> 
<dd>The restricted getter method for the &quot;security&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;security&quot; association : an instance of type &quot;Bio::MAGE::AuditAndSecurity::Security&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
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
<dt>Around line 494:</dt> 
<dd>'=item' outside of any '=over'</dd> 
<dt>Around line 579:</dt> 
<dd>You forgot a '=back' before '=head2'</dd> 
<dt>Around line 607:</dt> 
<dd>Expected '=item 2'</dd> 
<dt>Around line 612:</dt> 
<dd>Expected '=item 3'</dd> 
<dt>Around line 617:</dt> 
<dd>Expected '=item 4'</dd>
</dl>
