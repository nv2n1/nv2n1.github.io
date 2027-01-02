---
title: "Bio::MAGE::Array::ManufactureLIMSBiomaterial(3)"
name: "bio-mage-array-manufacturelimsbiomaterial"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-mage-array-manufacturelimsbiomaterial/"
description: "Bio::MAGE::Array::ManufactureLIMSBiomaterial – Class for the MAGE-OM API"
---

<p>Bio::MAGE::Array::ManufactureLIMSBiomaterial – Class for the MAGE-OM API</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::MAGE::Array::ManufactureLIMSBiomaterial
  # creating an empty instance
  my $manufacturelimsbiomaterial = Bio::MAGE::Array::ManufactureLIMSBiomaterial-&gt;new();
  # creating an instance with existing data
  my $manufacturelimsbiomaterial = Bio::MAGE::Array::ManufactureLIMSBiomaterial-&gt;new(
        bioMaterialPlateCol=&gt;$biomaterialplatecol_val,
        bioMaterialPlateRow=&gt;$biomaterialplaterow_val,
        bioMaterialPlateIdentifier=&gt;$biomaterialplateidentifier_val,
        quality=&gt;$quality_val,
        bioMaterial=&gt;$biomaterial_ref,
        auditTrail=&gt;\@audit_list,
        propertySets=&gt;\@namevaluetype_list,
        feature=&gt;$feature_ref,
        identifierLIMS=&gt;$databaseentry_ref,
        descriptions=&gt;\@description_list,
        security=&gt;$security_ref,
  );
  # 'bioMaterialPlateCol' attribute
  my $bioMaterialPlateCol_val = $manufacturelimsbiomaterial-&gt;bioMaterialPlateCol(); # getter
  $manufacturelimsbiomaterial-&gt;bioMaterialPlateCol($value); # setter
  # 'bioMaterialPlateRow' attribute
  my $bioMaterialPlateRow_val = $manufacturelimsbiomaterial-&gt;bioMaterialPlateRow(); # getter
  $manufacturelimsbiomaterial-&gt;bioMaterialPlateRow($value); # setter
  # 'bioMaterialPlateIdentifier' attribute
  my $bioMaterialPlateIdentifier_val = $manufacturelimsbiomaterial-&gt;bioMaterialPlateIdentifier(); # getter
  $manufacturelimsbiomaterial-&gt;bioMaterialPlateIdentifier($value); # setter
  # 'quality' attribute
  my $quality_val = $manufacturelimsbiomaterial-&gt;quality(); # getter
  $manufacturelimsbiomaterial-&gt;quality($value); # setter
  # 'bioMaterial' association
  my $biomaterial_ref = $manufacturelimsbiomaterial-&gt;bioMaterial(); # getter
  $manufacturelimsbiomaterial-&gt;bioMaterial($biomaterial_ref); # setter
  # 'auditTrail' association
  my $audit_array_ref = $manufacturelimsbiomaterial-&gt;auditTrail(); # getter
  $manufacturelimsbiomaterial-&gt;auditTrail(\@audit_list); # setter
  # 'propertySets' association
  my $namevaluetype_array_ref = $manufacturelimsbiomaterial-&gt;propertySets(); # getter
  $manufacturelimsbiomaterial-&gt;propertySets(\@namevaluetype_list); # setter
  # 'feature' association
  my $feature_ref = $manufacturelimsbiomaterial-&gt;feature(); # getter
  $manufacturelimsbiomaterial-&gt;feature($feature_ref); # setter
  # 'identifierLIMS' association
  my $databaseentry_ref = $manufacturelimsbiomaterial-&gt;identifierLIMS(); # getter
  $manufacturelimsbiomaterial-&gt;identifierLIMS($databaseentry_ref); # setter
  # 'descriptions' association
  my $description_array_ref = $manufacturelimsbiomaterial-&gt;descriptions(); # getter
  $manufacturelimsbiomaterial-&gt;descriptions(\@description_list); # setter
  # 'security' association
  my $security_ref = $manufacturelimsbiomaterial-&gt;security(); # getter
  $manufacturelimsbiomaterial-&gt;security($security_ref); # setter</code></pre><h2>DESCRIPTION</h2>
<p>From the MAGE-OM documentation for the &quot;ManufactureLIMSBiomaterial&quot; class:</p>
<p>Stores the location from which a biomaterial was obtained.</p> <h2>INHERITANCE</h2>
<p>Bio::MAGE::Array::ManufactureLIMSBiomaterial has the following superclasses:</p>
<dl> 
<dt>•</dt> 
<dd>Bio::MAGE::Array::ManufactureLIMS</dd>
</dl> <h2>CLASS METHODS</h2>
<p>The following methods can all be called without first having an instance of the class via the Bio::MAGE::Array::ManufactureLIMSBiomaterial-&gt;<b>methodname()</b> syntax.</p>
<dl> 
<dt><b>new()</b></dt> 
 
<dt>new(%args)</dt> 
<dd>The object constructor &quot;new()&quot; accepts the following optional named-value style arguments:</dd>
</dl> <ul> <li>bioMaterialPlateCol <p>Sets the value of the &quot;bioMaterialPlateCol&quot; attribute</p> </li> <li>bioMaterialPlateRow <p>Sets the value of the &quot;bioMaterialPlateRow&quot; attribute</p> </li> <li>bioMaterialPlateIdentifier <p>Sets the value of the &quot;bioMaterialPlateIdentifier&quot; attribute</p> </li> <li>quality <p>Sets the value of the &quot;quality&quot; attribute (this attribute was inherited from class &quot;Bio::MAGE::Array::ManufactureLIMS&quot;).</p> </li> <li>bioMaterial <p>Sets the value of the &quot;bioMaterial&quot; association (this association was inherited from class &quot;Bio::MAGE::Array::ManufactureLIMS&quot;).</p> <p>The value must be of type: instance of &quot;Bio::MAGE::BioMaterial::BioMaterial&quot;.</p> </li> <li>auditTrail <p>Sets the value of the &quot;auditTrail&quot; association (this association was inherited from class &quot;Bio::MAGE::Describable&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;.</p> </li> <li>propertySets <p>Sets the value of the &quot;propertySets&quot; association (this association was inherited from class &quot;Bio::MAGE::Extendable&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::NameValueType&quot;.</p> </li> <li>feature <p>Sets the value of the &quot;feature&quot; association (this association was inherited from class &quot;Bio::MAGE::Array::ManufactureLIMS&quot;).</p> <p>The value must be of type: instance of &quot;Bio::MAGE::DesignElement::Feature&quot;.</p> </li> <li>identifierLIMS <p>Sets the value of the &quot;identifierLIMS&quot; association (this association was inherited from class &quot;Bio::MAGE::Array::ManufactureLIMS&quot;).</p> <p>The value must be of type: instance of &quot;Bio::MAGE::Description::DatabaseEntry&quot;.</p> </li> <li>descriptions <p>Sets the value of the &quot;descriptions&quot; association (this association was inherited from class &quot;Bio::MAGE::Describable&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::Description::Description&quot;.</p> </li> <li>security <p>Sets the value of the &quot;security&quot; association (this association was inherited from class &quot;Bio::MAGE::Describable&quot;).</p> <p>The value must be of type: instance of &quot;Bio::MAGE::AuditAndSecurity::Security&quot;.</p> </li>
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
<p>&quot;Bio::MAGE::Array::ManufactureLIMSBiomaterial&quot; has the following attribute accessor methods:</p>
<dl> 
<dt>bioMaterialPlateCol</dt> 
<dd>Methods for the &quot;bioMaterialPlateCol&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>The plate column from which a biomaterial was obtained. Specified by a number.</p> </dd>
</dl> <dl> 
<dt>$val = $manufacturelimsbiomaterial-&gt;setBioMaterialPlateCol($val)</dt> 
<dd>The restricted setter method for the &quot;bioMaterialPlateCol&quot; attribute. <p>Input parameters: the value to which the &quot;bioMaterialPlateCol&quot; attribute will be set</p> <p>Return value: the current value of the &quot;bioMaterialPlateCol&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified</p> </dd> 
<dt>$val = $manufacturelimsbiomaterial-&gt;<b>getBioMaterialPlateCol()</b></dt> 
<dd>The restricted getter method for the &quot;bioMaterialPlateCol&quot; attribute. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;bioMaterialPlateCol&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>bioMaterialPlateRow</dt> 
<dd>Methods for the &quot;bioMaterialPlateRow&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>The plate row from which a biomaterial was obtained. Specified by a letter.</p> </dd>
</dl> <dl> 
<dt>$val = $manufacturelimsbiomaterial-&gt;setBioMaterialPlateRow($val)</dt> 
<dd>The restricted setter method for the &quot;bioMaterialPlateRow&quot; attribute. <p>Input parameters: the value to which the &quot;bioMaterialPlateRow&quot; attribute will be set</p> <p>Return value: the current value of the &quot;bioMaterialPlateRow&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified</p> </dd> 
<dt>$val = $manufacturelimsbiomaterial-&gt;<b>getBioMaterialPlateRow()</b></dt> 
<dd>The restricted getter method for the &quot;bioMaterialPlateRow&quot; attribute. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;bioMaterialPlateRow&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>bioMaterialPlateIdentifier</dt> 
<dd>Methods for the &quot;bioMaterialPlateIdentifier&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>The plate from which a biomaterial was obtained.</p> </dd>
</dl> <dl> 
<dt>$val = $manufacturelimsbiomaterial-&gt;setBioMaterialPlateIdentifier($val)</dt> 
<dd>The restricted setter method for the &quot;bioMaterialPlateIdentifier&quot; attribute. <p>Input parameters: the value to which the &quot;bioMaterialPlateIdentifier&quot; attribute will be set</p> <p>Return value: the current value of the &quot;bioMaterialPlateIdentifier&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified</p> </dd> 
<dt>$val = $manufacturelimsbiomaterial-&gt;<b>getBioMaterialPlateIdentifier()</b></dt> 
<dd>The restricted getter method for the &quot;bioMaterialPlateIdentifier&quot; attribute. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;bioMaterialPlateIdentifier&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>quality</dt> 
<dd>Methods for the &quot;quality&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>A brief description of the quality of the array manufacture process.</p> </dd>
</dl> <dl> 
<dt>$val = $manufacturelimsbiomaterial-&gt;setQuality($val)</dt> 
<dd>The restricted setter method for the &quot;quality&quot; attribute. <p>Input parameters: the value to which the &quot;quality&quot; attribute will be set</p> <p>Return value: the current value of the &quot;quality&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified</p> </dd> 
<dt>$val = $manufacturelimsbiomaterial-&gt;<b>getQuality()</b></dt> 
<dd>The restricted getter method for the &quot;quality&quot; attribute. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;quality&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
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
<p>Bio::MAGE::Array::ManufactureLIMSBiomaterial has the following association accessor methods:</p>
<dl> 
<dt>bioMaterial</dt> 
<dd>Methods for the &quot;bioMaterial&quot; association. <p>From the MAGE-OM documentation:</p> <p>The BioMaterial used for the feature.</p> </dd>
</dl> <dl> 
<dt>$val = $manufacturelimsbiomaterial-&gt;setBioMaterial($val)</dt> 
<dd>The restricted setter method for the &quot;bioMaterial&quot; association. <p>Input parameters: the value to which the &quot;bioMaterial&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;bioMaterial&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::BioMaterial::BioMaterial&quot;</p> </dd> 
<dt>$val = $manufacturelimsbiomaterial-&gt;<b>getBioMaterial()</b></dt> 
<dd>The restricted getter method for the &quot;bioMaterial&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;bioMaterial&quot; association : an instance of type &quot;Bio::MAGE::BioMaterial::BioMaterial&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>auditTrail</dt> 
<dd>Methods for the &quot;auditTrail&quot; association. <p>From the MAGE-OM documentation:</p> <p>A list of Audit instances that track changes to the instance of Describable.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $manufacturelimsbiomaterial-&gt;setAuditTrail($array_ref)</dt> 
<dd>The restricted setter method for the &quot;auditTrail&quot; association. <p>Input parameters: the value to which the &quot;auditTrail&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> <p>Return value: the current value of the &quot;auditTrail&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::AuditAndSecurity::Audit&quot; instances</p> </dd> 
<dt>$array_ref = $manufacturelimsbiomaterial-&gt;<b>getAuditTrail()</b></dt> 
<dd>The restricted getter method for the &quot;auditTrail&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;auditTrail&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $manufacturelimsbiomaterial-&gt;addAuditTrail(@vals)</dt> 
<dd>Because the auditTrail association has list cardinality, it may store more than one value. This method adds the current list of objects in the auditTrail association. <p>Input parameters: the list of values @vals to add to the auditTrail association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> </dd>
</dl> 
<dl> 
<dt>propertySets</dt> 
<dd>Methods for the &quot;propertySets&quot; association. <p>From the MAGE-OM documentation:</p> <p>Allows specification of name/value pairs. Meant to primarily help in-house, pipeline processing of instances by providing a place for values that aren't part of the specification proper.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $manufacturelimsbiomaterial-&gt;setPropertySets($array_ref)</dt> 
<dd>The restricted setter method for the &quot;propertySets&quot; association. <p>Input parameters: the value to which the &quot;propertySets&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::NameValueType&quot;</p> <p>Return value: the current value of the &quot;propertySets&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::NameValueType&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::NameValueType&quot; instances</p> </dd> 
<dt>$array_ref = $manufacturelimsbiomaterial-&gt;<b>getPropertySets()</b></dt> 
<dd>The restricted getter method for the &quot;propertySets&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;propertySets&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::NameValueType&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $manufacturelimsbiomaterial-&gt;addPropertySets(@vals)</dt> 
<dd>Because the propertySets association has list cardinality, it may store more than one value. This method adds the current list of objects in the propertySets association. <p>Input parameters: the list of values @vals to add to the propertySets association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::NameValueType&quot;</p> </dd>
</dl> 
<dl> 
<dt>feature</dt> 
<dd>Methods for the &quot;feature&quot; association. <p>From the MAGE-OM documentation:</p> <p>The feature whose LIMS information is being described.</p> </dd>
</dl> <dl> 
<dt>$val = $manufacturelimsbiomaterial-&gt;setFeature($val)</dt> 
<dd>The restricted setter method for the &quot;feature&quot; association. <p>Input parameters: the value to which the &quot;feature&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;feature&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::DesignElement::Feature&quot;</p> </dd> 
<dt>$val = $manufacturelimsbiomaterial-&gt;<b>getFeature()</b></dt> 
<dd>The restricted getter method for the &quot;feature&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;feature&quot; association : an instance of type &quot;Bio::MAGE::DesignElement::Feature&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>identifierLIMS</dt> 
<dd>Methods for the &quot;identifierLIMS&quot; association. <p>From the MAGE-OM documentation:</p> <p>Association to a LIMS data source for further information on the manufacturing process.</p> </dd>
</dl> <dl> 
<dt>$val = $manufacturelimsbiomaterial-&gt;setIdentifierLIMS($val)</dt> 
<dd>The restricted setter method for the &quot;identifierLIMS&quot; association. <p>Input parameters: the value to which the &quot;identifierLIMS&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;identifierLIMS&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::Description::DatabaseEntry&quot;</p> </dd> 
<dt>$val = $manufacturelimsbiomaterial-&gt;<b>getIdentifierLIMS()</b></dt> 
<dd>The restricted getter method for the &quot;identifierLIMS&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;identifierLIMS&quot; association : an instance of type &quot;Bio::MAGE::Description::DatabaseEntry&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>descriptions</dt> 
<dd>Methods for the &quot;descriptions&quot; association. <p>From the MAGE-OM documentation:</p> <p>Free hand text descriptions. Makes available the associations of Description to an instance of Describable.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $manufacturelimsbiomaterial-&gt;setDescriptions($array_ref)</dt> 
<dd>The restricted setter method for the &quot;descriptions&quot; association. <p>Input parameters: the value to which the &quot;descriptions&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::Description::Description&quot;</p> <p>Return value: the current value of the &quot;descriptions&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Description::Description&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::Description::Description&quot; instances</p> </dd> 
<dt>$array_ref = $manufacturelimsbiomaterial-&gt;<b>getDescriptions()</b></dt> 
<dd>The restricted getter method for the &quot;descriptions&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;descriptions&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Description::Description&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $manufacturelimsbiomaterial-&gt;addDescriptions(@vals)</dt> 
<dd>Because the descriptions association has list cardinality, it may store more than one value. This method adds the current list of objects in the descriptions association. <p>Input parameters: the list of values @vals to add to the descriptions association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::Description::Description&quot;</p> </dd>
</dl> 
<dl> 
<dt>security</dt> 
<dd>Methods for the &quot;security&quot; association. <p>From the MAGE-OM documentation:</p> <p>Information on the security for the instance of the class.</p> </dd>
</dl> <dl> 
<dt>$val = $manufacturelimsbiomaterial-&gt;setSecurity($val)</dt> 
<dd>The restricted setter method for the &quot;security&quot; association. <p>Input parameters: the value to which the &quot;security&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;security&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::AuditAndSecurity::Security&quot;</p> </dd> 
<dt>$val = $manufacturelimsbiomaterial-&gt;<b>getSecurity()</b></dt> 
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
<dt>Around line 371:</dt> 
<dd>'=item' outside of any '=over'</dd> 
<dt>Around line 456:</dt> 
<dd>You forgot a '=back' before '=head2'</dd> 
<dt>Around line 772:</dt> 
<dd>Expected '=item 2'</dd> 
<dt>Around line 777:</dt> 
<dd>Expected '=item 3'</dd> 
<dt>Around line 782:</dt> 
<dd>Expected '=item 4'</dd>
</dl>
