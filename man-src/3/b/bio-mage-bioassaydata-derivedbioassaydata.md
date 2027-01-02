---
title: "Bio::MAGE::BioAssayData::DerivedBioAssayData(3)"
name: "bio-mage-bioassaydata-derivedbioassaydata"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-mage-bioassaydata-derivedbioassaydata/"
description: "Bio::MAGE::BioAssayData::DerivedBioAssayData – Class for the MAGE-OM API"
---

<p>Bio::MAGE::BioAssayData::DerivedBioAssayData – Class for the MAGE-OM API</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::MAGE::BioAssayData::DerivedBioAssayData
  # creating an empty instance
  my $derivedbioassaydata = Bio::MAGE::BioAssayData::DerivedBioAssayData-&gt;new();
  # creating an instance with existing data
  my $derivedbioassaydata = Bio::MAGE::BioAssayData::DerivedBioAssayData-&gt;new(
        name=&gt;$name_val,
        identifier=&gt;$identifier_val,
        producerTransformation=&gt;$transformation_ref,
        bioAssayDimension=&gt;$bioassaydimension_ref,
        auditTrail=&gt;\@audit_list,
        propertySets=&gt;\@namevaluetype_list,
        summaryStatistics=&gt;\@namevaluetype_list,
        descriptions=&gt;\@description_list,
        designElementDimension=&gt;$designelementdimension_ref,
        quantitationTypeDimension=&gt;$quantitationtypedimension_ref,
        security=&gt;$security_ref,
        bioDataValues=&gt;$biodatavalues_ref,
  );
  # 'name' attribute
  my $name_val = $derivedbioassaydata-&gt;name(); # getter
  $derivedbioassaydata-&gt;name($value); # setter
  # 'identifier' attribute
  my $identifier_val = $derivedbioassaydata-&gt;identifier(); # getter
  $derivedbioassaydata-&gt;identifier($value); # setter
  # 'producerTransformation' association
  my $transformation_ref = $derivedbioassaydata-&gt;producerTransformation(); # getter
  $derivedbioassaydata-&gt;producerTransformation($transformation_ref); # setter
  # 'bioAssayDimension' association
  my $bioassaydimension_ref = $derivedbioassaydata-&gt;bioAssayDimension(); # getter
  $derivedbioassaydata-&gt;bioAssayDimension($bioassaydimension_ref); # setter
  # 'auditTrail' association
  my $audit_array_ref = $derivedbioassaydata-&gt;auditTrail(); # getter
  $derivedbioassaydata-&gt;auditTrail(\@audit_list); # setter
  # 'propertySets' association
  my $namevaluetype_array_ref = $derivedbioassaydata-&gt;propertySets(); # getter
  $derivedbioassaydata-&gt;propertySets(\@namevaluetype_list); # setter
  # 'summaryStatistics' association
  my $namevaluetype_array_ref = $derivedbioassaydata-&gt;summaryStatistics(); # getter
  $derivedbioassaydata-&gt;summaryStatistics(\@namevaluetype_list); # setter
  # 'descriptions' association
  my $description_array_ref = $derivedbioassaydata-&gt;descriptions(); # getter
  $derivedbioassaydata-&gt;descriptions(\@description_list); # setter
  # 'designElementDimension' association
  my $designelementdimension_ref = $derivedbioassaydata-&gt;designElementDimension(); # getter
  $derivedbioassaydata-&gt;designElementDimension($designelementdimension_ref); # setter
  # 'quantitationTypeDimension' association
  my $quantitationtypedimension_ref = $derivedbioassaydata-&gt;quantitationTypeDimension(); # getter
  $derivedbioassaydata-&gt;quantitationTypeDimension($quantitationtypedimension_ref); # setter
  # 'security' association
  my $security_ref = $derivedbioassaydata-&gt;security(); # getter
  $derivedbioassaydata-&gt;security($security_ref); # setter
  # 'bioDataValues' association
  my $biodatavalues_ref = $derivedbioassaydata-&gt;bioDataValues(); # getter
  $derivedbioassaydata-&gt;bioDataValues($biodatavalues_ref); # setter</code></pre><h2>DESCRIPTION</h2>
<p>From the MAGE-OM documentation for the &quot;DerivedBioAssayData&quot; class:</p>
<p>The output of a transformation event.</p> <h2>INHERITANCE</h2>
<p>Bio::MAGE::BioAssayData::DerivedBioAssayData has the following superclasses:</p>
<dl> 
<dt>•</dt> 
<dd>Bio::MAGE::BioAssayData::BioAssayData</dd>
</dl> <h2>CLASS METHODS</h2>
<p>The following methods can all be called without first having an instance of the class via the Bio::MAGE::BioAssayData::DerivedBioAssayData-&gt;<b>methodname()</b> syntax.</p>
<dl> 
<dt><b>new()</b></dt> 
 
<dt>new(%args)</dt> 
<dd>The object constructor &quot;new()&quot; accepts the following optional named-value style arguments:</dd>
</dl> <ul> <li>name <p>Sets the value of the &quot;name&quot; attribute (this attribute was inherited from class &quot;Bio::MAGE::Identifiable&quot;).</p> </li> <li>identifier <p>Sets the value of the &quot;identifier&quot; attribute (this attribute was inherited from class &quot;Bio::MAGE::Identifiable&quot;).</p> </li> <li>producerTransformation <p>Sets the value of the &quot;producerTransformation&quot; association</p> <p>The value must be of type: instance of &quot;Bio::MAGE::BioAssayData::Transformation&quot;.</p> </li> <li>bioAssayDimension <p>Sets the value of the &quot;bioAssayDimension&quot; association (this association was inherited from class &quot;Bio::MAGE::BioAssayData::BioAssayData&quot;).</p> <p>The value must be of type: instance of &quot;Bio::MAGE::BioAssayData::BioAssayDimension&quot;.</p> </li> <li>auditTrail <p>Sets the value of the &quot;auditTrail&quot; association (this association was inherited from class &quot;Bio::MAGE::Describable&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;.</p> </li> <li>propertySets <p>Sets the value of the &quot;propertySets&quot; association (this association was inherited from class &quot;Bio::MAGE::Extendable&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::NameValueType&quot;.</p> </li> <li>summaryStatistics <p>Sets the value of the &quot;summaryStatistics&quot; association (this association was inherited from class &quot;Bio::MAGE::BioAssayData::BioAssayData&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::NameValueType&quot;.</p> </li> <li>designElementDimension <p>Sets the value of the &quot;designElementDimension&quot; association (this association was inherited from class &quot;Bio::MAGE::BioAssayData::BioAssayData&quot;).</p> <p>The value must be of type: instance of &quot;Bio::MAGE::BioAssayData::DesignElementDimension&quot;.</p> </li> <li>descriptions <p>Sets the value of the &quot;descriptions&quot; association (this association was inherited from class &quot;Bio::MAGE::Describable&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::Description::Description&quot;.</p> </li> <li>bioDataValues <p>Sets the value of the &quot;bioDataValues&quot; association (this association was inherited from class &quot;Bio::MAGE::BioAssayData::BioAssayData&quot;).</p> <p>The value must be of type: instance of &quot;Bio::MAGE::BioAssayData::BioDataValues&quot;.</p> </li> <li>security <p>Sets the value of the &quot;security&quot; association (this association was inherited from class &quot;Bio::MAGE::Describable&quot;).</p> <p>The value must be of type: instance of &quot;Bio::MAGE::AuditAndSecurity::Security&quot;.</p> </li> <li>quantitationTypeDimension <p>Sets the value of the &quot;quantitationTypeDimension&quot; association (this association was inherited from class &quot;Bio::MAGE::BioAssayData::BioAssayData&quot;).</p> <p>The value must be of type: instance of &quot;Bio::MAGE::BioAssayData::QuantitationTypeDimension&quot;.</p> </li>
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
<p>&quot;Bio::MAGE::BioAssayData::DerivedBioAssayData&quot; has the following attribute accessor methods:</p>
<dl> 
<dt>name</dt> 
<dd>Methods for the &quot;name&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>The potentially ambiguous common identifier.</p> </dd>
</dl> <dl> 
<dt>$val = $derivedbioassaydata-&gt;setName($val)</dt> 
<dd>The restricted setter method for the &quot;name&quot; attribute. <p>Input parameters: the value to which the &quot;name&quot; attribute will be set</p> <p>Return value: the current value of the &quot;name&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified</p> </dd> 
<dt>$val = $derivedbioassaydata-&gt;<b>getName()</b></dt> 
<dd>The restricted getter method for the &quot;name&quot; attribute. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;name&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>identifier</dt> 
<dd>Methods for the &quot;identifier&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>An identifier is an unambiguous string that is unique within the scope (i.e. a document, a set of related documents, or a repository) of its use.</p> </dd>
</dl> <dl> 
<dt>$val = $derivedbioassaydata-&gt;setIdentifier($val)</dt> 
<dd>The restricted setter method for the &quot;identifier&quot; attribute. <p>Input parameters: the value to which the &quot;identifier&quot; attribute will be set</p> <p>Return value: the current value of the &quot;identifier&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified</p> </dd> 
<dt>$val = $derivedbioassaydata-&gt;<b>getIdentifier()</b></dt> 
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
<p>Bio::MAGE::BioAssayData::DerivedBioAssayData has the following association accessor methods:</p>
<dl> 
<dt>producerTransformation</dt> 
<dd>Methods for the &quot;producerTransformation&quot; association. <p>From the MAGE-OM documentation:</p> <p>The association between the DerivedBioAssayData and the Transformation event that produced it.</p> </dd>
</dl> <dl> 
<dt>$val = $derivedbioassaydata-&gt;setProducerTransformation($val)</dt> 
<dd>The restricted setter method for the &quot;producerTransformation&quot; association. <p>Input parameters: the value to which the &quot;producerTransformation&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;producerTransformation&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::BioAssayData::Transformation&quot;</p> </dd> 
<dt>$val = $derivedbioassaydata-&gt;<b>getProducerTransformation()</b></dt> 
<dd>The restricted getter method for the &quot;producerTransformation&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;producerTransformation&quot; association : an instance of type &quot;Bio::MAGE::BioAssayData::Transformation&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>bioAssayDimension</dt> 
<dd>Methods for the &quot;bioAssayDimension&quot; association. <p>From the MAGE-OM documentation:</p> <p>The BioAssays of the BioAssayData.</p> </dd>
</dl> <dl> 
<dt>$val = $derivedbioassaydata-&gt;setBioAssayDimension($val)</dt> 
<dd>The restricted setter method for the &quot;bioAssayDimension&quot; association. <p>Input parameters: the value to which the &quot;bioAssayDimension&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;bioAssayDimension&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::BioAssayData::BioAssayDimension&quot;</p> </dd> 
<dt>$val = $derivedbioassaydata-&gt;<b>getBioAssayDimension()</b></dt> 
<dd>The restricted getter method for the &quot;bioAssayDimension&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;bioAssayDimension&quot; association : an instance of type &quot;Bio::MAGE::BioAssayData::BioAssayDimension&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>auditTrail</dt> 
<dd>Methods for the &quot;auditTrail&quot; association. <p>From the MAGE-OM documentation:</p> <p>A list of Audit instances that track changes to the instance of Describable.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $derivedbioassaydata-&gt;setAuditTrail($array_ref)</dt> 
<dd>The restricted setter method for the &quot;auditTrail&quot; association. <p>Input parameters: the value to which the &quot;auditTrail&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> <p>Return value: the current value of the &quot;auditTrail&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::AuditAndSecurity::Audit&quot; instances</p> </dd> 
<dt>$array_ref = $derivedbioassaydata-&gt;<b>getAuditTrail()</b></dt> 
<dd>The restricted getter method for the &quot;auditTrail&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;auditTrail&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $derivedbioassaydata-&gt;addAuditTrail(@vals)</dt> 
<dd>Because the auditTrail association has list cardinality, it may store more than one value. This method adds the current list of objects in the auditTrail association. <p>Input parameters: the list of values @vals to add to the auditTrail association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> </dd>
</dl> 
<dl> 
<dt>propertySets</dt> 
<dd>Methods for the &quot;propertySets&quot; association. <p>From the MAGE-OM documentation:</p> <p>Allows specification of name/value pairs. Meant to primarily help in-house, pipeline processing of instances by providing a place for values that aren't part of the specification proper.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $derivedbioassaydata-&gt;setPropertySets($array_ref)</dt> 
<dd>The restricted setter method for the &quot;propertySets&quot; association. <p>Input parameters: the value to which the &quot;propertySets&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::NameValueType&quot;</p> <p>Return value: the current value of the &quot;propertySets&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::NameValueType&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::NameValueType&quot; instances</p> </dd> 
<dt>$array_ref = $derivedbioassaydata-&gt;<b>getPropertySets()</b></dt> 
<dd>The restricted getter method for the &quot;propertySets&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;propertySets&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::NameValueType&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $derivedbioassaydata-&gt;addPropertySets(@vals)</dt> 
<dd>Because the propertySets association has list cardinality, it may store more than one value. This method adds the current list of objects in the propertySets association. <p>Input parameters: the list of values @vals to add to the propertySets association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::NameValueType&quot;</p> </dd>
</dl> 
<dl> 
<dt>summaryStatistics</dt> 
<dd>Methods for the &quot;summaryStatistics&quot; association. <p>From the MAGE-OM documentation:</p> <p>Statistics on the Quality of the BioAssayData.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $derivedbioassaydata-&gt;setSummaryStatistics($array_ref)</dt> 
<dd>The restricted setter method for the &quot;summaryStatistics&quot; association. <p>Input parameters: the value to which the &quot;summaryStatistics&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::NameValueType&quot;</p> <p>Return value: the current value of the &quot;summaryStatistics&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::NameValueType&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::NameValueType&quot; instances</p> </dd> 
<dt>$array_ref = $derivedbioassaydata-&gt;<b>getSummaryStatistics()</b></dt> 
<dd>The restricted getter method for the &quot;summaryStatistics&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;summaryStatistics&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::NameValueType&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $derivedbioassaydata-&gt;addSummaryStatistics(@vals)</dt> 
<dd>Because the summaryStatistics association has list cardinality, it may store more than one value. This method adds the current list of objects in the summaryStatistics association. <p>Input parameters: the list of values @vals to add to the summaryStatistics association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::NameValueType&quot;</p> </dd>
</dl> 
<dl> 
<dt>designElementDimension</dt> 
<dd>Methods for the &quot;designElementDimension&quot; association. <p>From the MAGE-OM documentation:</p> <p>The DesignElements of the BioAssayData.</p> </dd>
</dl> <dl> 
<dt>$val = $derivedbioassaydata-&gt;setDesignElementDimension($val)</dt> 
<dd>The restricted setter method for the &quot;designElementDimension&quot; association. <p>Input parameters: the value to which the &quot;designElementDimension&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;designElementDimension&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::BioAssayData::DesignElementDimension&quot;</p> </dd> 
<dt>$val = $derivedbioassaydata-&gt;<b>getDesignElementDimension()</b></dt> 
<dd>The restricted getter method for the &quot;designElementDimension&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;designElementDimension&quot; association : an instance of type &quot;Bio::MAGE::BioAssayData::DesignElementDimension&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>descriptions</dt> 
<dd>Methods for the &quot;descriptions&quot; association. <p>From the MAGE-OM documentation:</p> <p>Free hand text descriptions. Makes available the associations of Description to an instance of Describable.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $derivedbioassaydata-&gt;setDescriptions($array_ref)</dt> 
<dd>The restricted setter method for the &quot;descriptions&quot; association. <p>Input parameters: the value to which the &quot;descriptions&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::Description::Description&quot;</p> <p>Return value: the current value of the &quot;descriptions&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Description::Description&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::Description::Description&quot; instances</p> </dd> 
<dt>$array_ref = $derivedbioassaydata-&gt;<b>getDescriptions()</b></dt> 
<dd>The restricted getter method for the &quot;descriptions&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;descriptions&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Description::Description&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $derivedbioassaydata-&gt;addDescriptions(@vals)</dt> 
<dd>Because the descriptions association has list cardinality, it may store more than one value. This method adds the current list of objects in the descriptions association. <p>Input parameters: the list of values @vals to add to the descriptions association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::Description::Description&quot;</p> </dd>
</dl> 
<dl> 
<dt>bioDataValues</dt> 
<dd>Methods for the &quot;bioDataValues&quot; association. <p>From the MAGE-OM documentation:</p> <p>The data values of the BioAssayData.</p> </dd>
</dl> <dl> 
<dt>$val = $derivedbioassaydata-&gt;setBioDataValues($val)</dt> 
<dd>The restricted setter method for the &quot;bioDataValues&quot; association. <p>Input parameters: the value to which the &quot;bioDataValues&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;bioDataValues&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::BioAssayData::BioDataValues&quot;</p> </dd> 
<dt>$val = $derivedbioassaydata-&gt;<b>getBioDataValues()</b></dt> 
<dd>The restricted getter method for the &quot;bioDataValues&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;bioDataValues&quot; association : an instance of type &quot;Bio::MAGE::BioAssayData::BioDataValues&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>security</dt> 
<dd>Methods for the &quot;security&quot; association. <p>From the MAGE-OM documentation:</p> <p>Information on the security for the instance of the class.</p> </dd>
</dl> <dl> 
<dt>$val = $derivedbioassaydata-&gt;setSecurity($val)</dt> 
<dd>The restricted setter method for the &quot;security&quot; association. <p>Input parameters: the value to which the &quot;security&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;security&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::AuditAndSecurity::Security&quot;</p> </dd> 
<dt>$val = $derivedbioassaydata-&gt;<b>getSecurity()</b></dt> 
<dd>The restricted getter method for the &quot;security&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;security&quot; association : an instance of type &quot;Bio::MAGE::AuditAndSecurity::Security&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>quantitationTypeDimension</dt> 
<dd>Methods for the &quot;quantitationTypeDimension&quot; association. <p>From the MAGE-OM documentation:</p> <p>The QuantitationTypes of the BioAssayData.</p> </dd>
</dl> <dl> 
<dt>$val = $derivedbioassaydata-&gt;setQuantitationTypeDimension($val)</dt> 
<dd>The restricted setter method for the &quot;quantitationTypeDimension&quot; association. <p>Input parameters: the value to which the &quot;quantitationTypeDimension&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;quantitationTypeDimension&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::BioAssayData::QuantitationTypeDimension&quot;</p> </dd> 
<dt>$val = $derivedbioassaydata-&gt;<b>getQuantitationTypeDimension()</b></dt> 
<dd>The restricted getter method for the &quot;quantitationTypeDimension&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;quantitationTypeDimension&quot; association : an instance of type &quot;Bio::MAGE::BioAssayData::QuantitationTypeDimension&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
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
<dt>Around line 414:</dt> 
<dd>'=item' outside of any '=over'</dd> 
<dt>Around line 499:</dt> 
<dd>You forgot a '=back' before '=head2'</dd> 
<dt>Around line 671:</dt> 
<dd>Expected '=item 2'</dd> 
<dt>Around line 676:</dt> 
<dd>Expected '=item 3'</dd> 
<dt>Around line 681:</dt> 
<dd>Expected '=item 4'</dd>
</dl>
