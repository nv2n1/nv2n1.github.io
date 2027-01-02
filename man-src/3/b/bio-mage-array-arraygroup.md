---
title: "Bio::MAGE::Array::ArrayGroup(3)"
name: "bio-mage-array-arraygroup"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-mage-array-arraygroup/"
description: "Bio::MAGE::Array::ArrayGroup – Class for the MAGE-OM API"
---

<p>Bio::MAGE::Array::ArrayGroup – Class for the MAGE-OM API</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::MAGE::Array::ArrayGroup
  # creating an empty instance
  my $arraygroup = Bio::MAGE::Array::ArrayGroup-&gt;new();
  # creating an instance with existing data
  my $arraygroup = Bio::MAGE::Array::ArrayGroup-&gt;new(
        width=&gt;$width_val,
        numArrays=&gt;$numarrays_val,
        arraySpacingY=&gt;$arrayspacingy_val,
        orientationMarkPosition=&gt;$orientationmarkposition_val,
        arraySpacingX=&gt;$arrayspacingx_val,
        name=&gt;$name_val,
        barcode=&gt;$barcode_val,
        orientationMark=&gt;$orientationmark_val,
        length=&gt;$length_val,
        identifier=&gt;$identifier_val,
        arrays=&gt;\@array_list,
        substrateType=&gt;$ontologyentry_ref,
        auditTrail=&gt;\@audit_list,
        propertySets=&gt;\@namevaluetype_list,
        fiducials=&gt;\@fiducial_list,
        distanceUnit=&gt;$distanceunit_ref,
        descriptions=&gt;\@description_list,
        security=&gt;$security_ref,
  );
  # 'width' attribute
  my $width_val = $arraygroup-&gt;width(); # getter
  $arraygroup-&gt;width($value); # setter
  # 'numArrays' attribute
  my $numArrays_val = $arraygroup-&gt;numArrays(); # getter
  $arraygroup-&gt;numArrays($value); # setter
  # 'arraySpacingY' attribute
  my $arraySpacingY_val = $arraygroup-&gt;arraySpacingY(); # getter
  $arraygroup-&gt;arraySpacingY($value); # setter
  # 'orientationMarkPosition' attribute
  my $orientationMarkPosition_val = $arraygroup-&gt;orientationMarkPosition(); # getter
  $arraygroup-&gt;orientationMarkPosition($value); # setter
  # 'arraySpacingX' attribute
  my $arraySpacingX_val = $arraygroup-&gt;arraySpacingX(); # getter
  $arraygroup-&gt;arraySpacingX($value); # setter
  # 'name' attribute
  my $name_val = $arraygroup-&gt;name(); # getter
  $arraygroup-&gt;name($value); # setter
  # 'barcode' attribute
  my $barcode_val = $arraygroup-&gt;barcode(); # getter
  $arraygroup-&gt;barcode($value); # setter
  # 'orientationMark' attribute
  my $orientationMark_val = $arraygroup-&gt;orientationMark(); # getter
  $arraygroup-&gt;orientationMark($value); # setter
  # 'length' attribute
  my $length_val = $arraygroup-&gt;length(); # getter
  $arraygroup-&gt;length($value); # setter
  # 'identifier' attribute
  my $identifier_val = $arraygroup-&gt;identifier(); # getter
  $arraygroup-&gt;identifier($value); # setter
  # 'arrays' association
  my $array_array_ref = $arraygroup-&gt;arrays(); # getter
  $arraygroup-&gt;arrays(\@array_list); # setter
  # 'substrateType' association
  my $ontologyentry_ref = $arraygroup-&gt;substrateType(); # getter
  $arraygroup-&gt;substrateType($ontologyentry_ref); # setter
  # 'auditTrail' association
  my $audit_array_ref = $arraygroup-&gt;auditTrail(); # getter
  $arraygroup-&gt;auditTrail(\@audit_list); # setter
  # 'propertySets' association
  my $namevaluetype_array_ref = $arraygroup-&gt;propertySets(); # getter
  $arraygroup-&gt;propertySets(\@namevaluetype_list); # setter
  # 'fiducials' association
  my $fiducial_array_ref = $arraygroup-&gt;fiducials(); # getter
  $arraygroup-&gt;fiducials(\@fiducial_list); # setter
  # 'distanceUnit' association
  my $distanceunit_ref = $arraygroup-&gt;distanceUnit(); # getter
  $arraygroup-&gt;distanceUnit($distanceunit_ref); # setter
  # 'descriptions' association
  my $description_array_ref = $arraygroup-&gt;descriptions(); # getter
  $arraygroup-&gt;descriptions(\@description_list); # setter
  # 'security' association
  my $security_ref = $arraygroup-&gt;security(); # getter
  $arraygroup-&gt;security($security_ref); # setter</code></pre><h2>DESCRIPTION</h2>
<p>From the MAGE-OM documentation for the &quot;ArrayGroup&quot; class:</p>
<p>An array package is a physical platform that contains one or more arrays that are separately addressable (e.g. several arrays that can be hybridized on a single microscope slide) or a virtual grouping together of arrays.</p>
<p>The array package that has been manufactured has information about where certain artifacts about the array are located for scanning and feature extraction purposes.</p> <h2>INHERITANCE</h2>
<p>Bio::MAGE::Array::ArrayGroup has the following superclasses:</p>
<dl> 
<dt>•</dt> 
<dd>Bio::MAGE::Identifiable</dd>
</dl> <h2>CLASS METHODS</h2>
<p>The following methods can all be called without first having an instance of the class via the Bio::MAGE::Array::ArrayGroup-&gt;<b>methodname()</b> syntax.</p>
<dl> 
<dt><b>new()</b></dt> 
 
<dt>new(%args)</dt> 
<dd>The object constructor &quot;new()&quot; accepts the following optional named-value style arguments:</dd>
</dl> <ul> <li>width <p>Sets the value of the &quot;width&quot; attribute</p> </li> <li>numArrays <p>Sets the value of the &quot;numArrays&quot; attribute</p> </li> <li>arraySpacingY <p>Sets the value of the &quot;arraySpacingY&quot; attribute</p> </li> <li>orientationMarkPosition <p>Sets the value of the &quot;orientationMarkPosition&quot; attribute</p> </li> <li>arraySpacingX <p>Sets the value of the &quot;arraySpacingX&quot; attribute</p> </li> <li>name <p>Sets the value of the &quot;name&quot; attribute (this attribute was inherited from class &quot;Bio::MAGE::Identifiable&quot;).</p> </li> <li>barcode <p>Sets the value of the &quot;barcode&quot; attribute</p> </li> <li>orientationMark <p>Sets the value of the &quot;orientationMark&quot; attribute</p> </li> <li>length <p>Sets the value of the &quot;length&quot; attribute</p> </li> <li>identifier <p>Sets the value of the &quot;identifier&quot; attribute (this attribute was inherited from class &quot;Bio::MAGE::Identifiable&quot;).</p> </li> <li>arrays <p>Sets the value of the &quot;arrays&quot; association</p> <p>The value must be of type: array of &quot;Bio::MAGE::Array::Array&quot;.</p> </li> <li>auditTrail <p>Sets the value of the &quot;auditTrail&quot; association (this association was inherited from class &quot;Bio::MAGE::Describable&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;.</p> </li> <li>substrateType <p>Sets the value of the &quot;substrateType&quot; association</p> <p>The value must be of type: instance of &quot;Bio::MAGE::Description::OntologyEntry&quot;.</p> </li> <li>propertySets <p>Sets the value of the &quot;propertySets&quot; association (this association was inherited from class &quot;Bio::MAGE::Extendable&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::NameValueType&quot;.</p> </li> <li>fiducials <p>Sets the value of the &quot;fiducials&quot; association</p> <p>The value must be of type: array of &quot;Bio::MAGE::Array::Fiducial&quot;.</p> </li> <li>descriptions <p>Sets the value of the &quot;descriptions&quot; association (this association was inherited from class &quot;Bio::MAGE::Describable&quot;).</p> <p>The value must be of type: array of &quot;Bio::MAGE::Description::Description&quot;.</p> </li> <li>distanceUnit <p>Sets the value of the &quot;distanceUnit&quot; association</p> <p>The value must be of type: instance of &quot;Bio::MAGE::Measurement::DistanceUnit&quot;.</p> </li> <li>security <p>Sets the value of the &quot;security&quot; association (this association was inherited from class &quot;Bio::MAGE::Describable&quot;).</p> <p>The value must be of type: instance of &quot;Bio::MAGE::AuditAndSecurity::Security&quot;.</p> </li>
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
<p>&quot;Bio::MAGE::Array::ArrayGroup&quot; has the following attribute accessor methods:</p>
<dl> 
<dt>width</dt> 
<dd>Methods for the &quot;width&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>The width of the platform</p> </dd>
</dl> <dl> 
<dt>$val = $arraygroup-&gt;setWidth($val)</dt> 
<dd>The restricted setter method for the &quot;width&quot; attribute. <p>Input parameters: the value to which the &quot;width&quot; attribute will be set</p> <p>Return value: the current value of the &quot;width&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified</p> </dd> 
<dt>$val = $arraygroup-&gt;<b>getWidth()</b></dt> 
<dd>The restricted getter method for the &quot;width&quot; attribute. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;width&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>numArrays</dt> 
<dd>Methods for the &quot;numArrays&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>This attribute defines the number of arrays on a chip or a slide.</p> </dd>
</dl> <dl> 
<dt>$val = $arraygroup-&gt;setNumArrays($val)</dt> 
<dd>The restricted setter method for the &quot;numArrays&quot; attribute. <p>Input parameters: the value to which the &quot;numArrays&quot; attribute will be set</p> <p>Return value: the current value of the &quot;numArrays&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified</p> </dd> 
<dt>$val = $arraygroup-&gt;<b>getNumArrays()</b></dt> 
<dd>The restricted getter method for the &quot;numArrays&quot; attribute. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;numArrays&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>arraySpacingY</dt> 
<dd>Methods for the &quot;arraySpacingY&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>If there exist more than one array on a slide or a chip, then the spacing between the arrays is useful so that scanning / feature extraction software can crop images representing 1 unique bioassay.</p> </dd>
</dl> <dl> 
<dt>$val = $arraygroup-&gt;setArraySpacingY($val)</dt> 
<dd>The restricted setter method for the &quot;arraySpacingY&quot; attribute. <p>Input parameters: the value to which the &quot;arraySpacingY&quot; attribute will be set</p> <p>Return value: the current value of the &quot;arraySpacingY&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified</p> </dd> 
<dt>$val = $arraygroup-&gt;<b>getArraySpacingY()</b></dt> 
<dd>The restricted getter method for the &quot;arraySpacingY&quot; attribute. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;arraySpacingY&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>orientationMarkPosition</dt> 
<dd>Methods for the &quot;orientationMarkPosition&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>One of top, bottom, left or right.</p> </dd>
</dl> <dl> 
<dt>$val = $arraygroup-&gt;setOrientationMarkPosition($val)</dt> 
<dd>The restricted setter method for the &quot;orientationMarkPosition&quot; attribute. <p>&quot;orientationMarkPosition&quot; is an <b>enumerated</b> attribute - it can only be set to &quot;undef&quot; or one of the following values: top bottom left right</p> <p>Input parameters: the value to which the &quot;orientationMarkPosition&quot; attribute will be set</p> <p>Return value: the current value of the &quot;orientationMarkPosition&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not one of the accepted enumeration values: top bottom left right</p> </dd> 
<dt>$val = $arraygroup-&gt;<b>getOrientationMarkPosition()</b></dt> 
<dd>The restricted getter method for the &quot;orientationMarkPosition&quot; attribute. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;orientationMarkPosition&quot; attribute : an instance of type &quot;top bottom left right&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>arraySpacingX</dt> 
<dd>Methods for the &quot;arraySpacingX&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>If there exist more than one array on a slide or a chip, then the spacing between the arrays is useful so that scanning / feature extraction software can crop images representing 1 unique bioassay.</p> </dd>
</dl> <dl> 
<dt>$val = $arraygroup-&gt;setArraySpacingX($val)</dt> 
<dd>The restricted setter method for the &quot;arraySpacingX&quot; attribute. <p>Input parameters: the value to which the &quot;arraySpacingX&quot; attribute will be set</p> <p>Return value: the current value of the &quot;arraySpacingX&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified</p> </dd> 
<dt>$val = $arraygroup-&gt;<b>getArraySpacingX()</b></dt> 
<dd>The restricted getter method for the &quot;arraySpacingX&quot; attribute. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;arraySpacingX&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>name</dt> 
<dd>Methods for the &quot;name&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>The potentially ambiguous common identifier.</p> </dd>
</dl> <dl> 
<dt>$val = $arraygroup-&gt;setName($val)</dt> 
<dd>The restricted setter method for the &quot;name&quot; attribute. <p>Input parameters: the value to which the &quot;name&quot; attribute will be set</p> <p>Return value: the current value of the &quot;name&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified</p> </dd> 
<dt>$val = $arraygroup-&gt;<b>getName()</b></dt> 
<dd>The restricted getter method for the &quot;name&quot; attribute. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;name&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>barcode</dt> 
<dd>Methods for the &quot;barcode&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>Identifier for the ArrayGroup.</p> </dd>
</dl> <dl> 
<dt>$val = $arraygroup-&gt;setBarcode($val)</dt> 
<dd>The restricted setter method for the &quot;barcode&quot; attribute. <p>Input parameters: the value to which the &quot;barcode&quot; attribute will be set</p> <p>Return value: the current value of the &quot;barcode&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified</p> </dd> 
<dt>$val = $arraygroup-&gt;<b>getBarcode()</b></dt> 
<dd>The restricted getter method for the &quot;barcode&quot; attribute. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;barcode&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>orientationMark</dt> 
<dd>Methods for the &quot;orientationMark&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>For a human to determine where the top left side of the array is, such as a barcode or frosted side of the glass, etc.</p> </dd>
</dl> <dl> 
<dt>$val = $arraygroup-&gt;setOrientationMark($val)</dt> 
<dd>The restricted setter method for the &quot;orientationMark&quot; attribute. <p>Input parameters: the value to which the &quot;orientationMark&quot; attribute will be set</p> <p>Return value: the current value of the &quot;orientationMark&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified</p> </dd> 
<dt>$val = $arraygroup-&gt;<b>getOrientationMark()</b></dt> 
<dd>The restricted getter method for the &quot;orientationMark&quot; attribute. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;orientationMark&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>length</dt> 
<dd>Methods for the &quot;length&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>The length of the platform.</p> </dd>
</dl> <dl> 
<dt>$val = $arraygroup-&gt;setLength($val)</dt> 
<dd>The restricted setter method for the &quot;length&quot; attribute. <p>Input parameters: the value to which the &quot;length&quot; attribute will be set</p> <p>Return value: the current value of the &quot;length&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified</p> </dd> 
<dt>$val = $arraygroup-&gt;<b>getLength()</b></dt> 
<dd>The restricted getter method for the &quot;length&quot; attribute. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;length&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>identifier</dt> 
<dd>Methods for the &quot;identifier&quot; attribute. <p>From the MAGE-OM documentation:</p> <p>An identifier is an unambiguous string that is unique within the scope (i.e. a document, a set of related documents, or a repository) of its use.</p> </dd>
</dl> <dl> 
<dt>$val = $arraygroup-&gt;setIdentifier($val)</dt> 
<dd>The restricted setter method for the &quot;identifier&quot; attribute. <p>Input parameters: the value to which the &quot;identifier&quot; attribute will be set</p> <p>Return value: the current value of the &quot;identifier&quot; attribute</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified</p> </dd> 
<dt>$val = $arraygroup-&gt;<b>getIdentifier()</b></dt> 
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
<p>Bio::MAGE::Array::ArrayGroup has the following association accessor methods:</p>
<dl> 
<dt>arrays</dt> 
<dd>Methods for the &quot;arrays&quot; association. <p>From the MAGE-OM documentation:</p> <p>Association between an ArrayGroup and its Arrays, typically the ArrayGroup will represent a slide and the Arrays will be the manufactured so that they may be hybridized separately on that slide.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $arraygroup-&gt;setArrays($array_ref)</dt> 
<dd>The restricted setter method for the &quot;arrays&quot; association. <p>Input parameters: the value to which the &quot;arrays&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::Array::Array&quot;</p> <p>Return value: the current value of the &quot;arrays&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Array::Array&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::Array::Array&quot; instances</p> </dd> 
<dt>$array_ref = $arraygroup-&gt;<b>getArrays()</b></dt> 
<dd>The restricted getter method for the &quot;arrays&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;arrays&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Array::Array&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $arraygroup-&gt;addArrays(@vals)</dt> 
<dd>Because the arrays association has list cardinality, it may store more than one value. This method adds the current list of objects in the arrays association. <p>Input parameters: the list of values @vals to add to the arrays association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::Array::Array&quot;</p> </dd>
</dl> 
<dl> 
<dt>auditTrail</dt> 
<dd>Methods for the &quot;auditTrail&quot; association. <p>From the MAGE-OM documentation:</p> <p>A list of Audit instances that track changes to the instance of Describable.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $arraygroup-&gt;setAuditTrail($array_ref)</dt> 
<dd>The restricted setter method for the &quot;auditTrail&quot; association. <p>Input parameters: the value to which the &quot;auditTrail&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> <p>Return value: the current value of the &quot;auditTrail&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::AuditAndSecurity::Audit&quot; instances</p> </dd> 
<dt>$array_ref = $arraygroup-&gt;<b>getAuditTrail()</b></dt> 
<dd>The restricted getter method for the &quot;auditTrail&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;auditTrail&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $arraygroup-&gt;addAuditTrail(@vals)</dt> 
<dd>Because the auditTrail association has list cardinality, it may store more than one value. This method adds the current list of objects in the auditTrail association. <p>Input parameters: the list of values @vals to add to the auditTrail association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::AuditAndSecurity::Audit&quot;</p> </dd>
</dl> 
<dl> 
<dt>substrateType</dt> 
<dd>Methods for the &quot;substrateType&quot; association. <p>From the MAGE-OM documentation:</p> <p>Commonly, arrays will be spotted on 1x3 glass microscope slides but there is nothing that says this must be the case. This association is for scanners to inform them on the possible different formats of slides that can contain arrays.</p> </dd>
</dl> <dl> 
<dt>$val = $arraygroup-&gt;setSubstrateType($val)</dt> 
<dd>The restricted setter method for the &quot;substrateType&quot; association. <p>Input parameters: the value to which the &quot;substrateType&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;substrateType&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::Description::OntologyEntry&quot;</p> </dd> 
<dt>$val = $arraygroup-&gt;<b>getSubstrateType()</b></dt> 
<dd>The restricted getter method for the &quot;substrateType&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;substrateType&quot; association : an instance of type &quot;Bio::MAGE::Description::OntologyEntry&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>propertySets</dt> 
<dd>Methods for the &quot;propertySets&quot; association. <p>From the MAGE-OM documentation:</p> <p>Allows specification of name/value pairs. Meant to primarily help in-house, pipeline processing of instances by providing a place for values that aren't part of the specification proper.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $arraygroup-&gt;setPropertySets($array_ref)</dt> 
<dd>The restricted setter method for the &quot;propertySets&quot; association. <p>Input parameters: the value to which the &quot;propertySets&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::NameValueType&quot;</p> <p>Return value: the current value of the &quot;propertySets&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::NameValueType&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::NameValueType&quot; instances</p> </dd> 
<dt>$array_ref = $arraygroup-&gt;<b>getPropertySets()</b></dt> 
<dd>The restricted getter method for the &quot;propertySets&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;propertySets&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::NameValueType&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $arraygroup-&gt;addPropertySets(@vals)</dt> 
<dd>Because the propertySets association has list cardinality, it may store more than one value. This method adds the current list of objects in the propertySets association. <p>Input parameters: the list of values @vals to add to the propertySets association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::NameValueType&quot;</p> </dd>
</dl> 
<dl> 
<dt>fiducials</dt> 
<dd>Methods for the &quot;fiducials&quot; association. <p>From the MAGE-OM documentation:</p> <p>Association to the marks on the Array for alignment for the scanner.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $arraygroup-&gt;setFiducials($array_ref)</dt> 
<dd>The restricted setter method for the &quot;fiducials&quot; association. <p>Input parameters: the value to which the &quot;fiducials&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::Array::Fiducial&quot;</p> <p>Return value: the current value of the &quot;fiducials&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Array::Fiducial&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::Array::Fiducial&quot; instances</p> </dd> 
<dt>$array_ref = $arraygroup-&gt;<b>getFiducials()</b></dt> 
<dd>The restricted getter method for the &quot;fiducials&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;fiducials&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Array::Fiducial&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $arraygroup-&gt;addFiducials(@vals)</dt> 
<dd>Because the fiducials association has list cardinality, it may store more than one value. This method adds the current list of objects in the fiducials association. <p>Input parameters: the list of values @vals to add to the fiducials association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::Array::Fiducial&quot;</p> </dd>
</dl> 
<dl> 
<dt>descriptions</dt> 
<dd>Methods for the &quot;descriptions&quot; association. <p>From the MAGE-OM documentation:</p> <p>Free hand text descriptions. Makes available the associations of Description to an instance of Describable.</p> </dd>
</dl> <dl> 
<dt>$array_ref = $arraygroup-&gt;setDescriptions($array_ref)</dt> 
<dd>The restricted setter method for the &quot;descriptions&quot; association. <p>Input parameters: the value to which the &quot;descriptions&quot; association will be set : a reference to an array of objects of type &quot;Bio::MAGE::Description::Description&quot;</p> <p>Return value: the current value of the &quot;descriptions&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Description::Description&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $array_ref is not a reference to an array class &quot;Bio::MAGE::Description::Description&quot; instances</p> </dd> 
<dt>$array_ref = $arraygroup-&gt;<b>getDescriptions()</b></dt> 
<dd>The restricted getter method for the &quot;descriptions&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;descriptions&quot; association : a reference to an array of objects of type &quot;Bio::MAGE::Description::Description&quot;</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd> 
<dt>$val = $arraygroup-&gt;addDescriptions(@vals)</dt> 
<dd>Because the descriptions association has list cardinality, it may store more than one value. This method adds the current list of objects in the descriptions association. <p>Input parameters: the list of values @vals to add to the descriptions association. <b>NOTE</b>: submitting a single value is permitted.</p> <p>Return value: the number of items stored in the slot <b>after</b> adding @vals</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if any of the objects in @vals is not an instance of class &quot;Bio::MAGE::Description::Description&quot;</p> </dd>
</dl> 
<dl> 
<dt>distanceUnit</dt> 
<dd>Methods for the &quot;distanceUnit&quot; association. <p>From the MAGE-OM documentation:</p> <p>The unit of the measurement attributes.</p> </dd>
</dl> <dl> 
<dt>$val = $arraygroup-&gt;setDistanceUnit($val)</dt> 
<dd>The restricted setter method for the &quot;distanceUnit&quot; association. <p>Input parameters: the value to which the &quot;distanceUnit&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;distanceUnit&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::Measurement::DistanceUnit&quot;</p> </dd> 
<dt>$val = $arraygroup-&gt;<b>getDistanceUnit()</b></dt> 
<dd>The restricted getter method for the &quot;distanceUnit&quot; association. <p>Input parameters: none</p> <p>Return value: the current value of the &quot;distanceUnit&quot; association : an instance of type &quot;Bio::MAGE::Measurement::DistanceUnit&quot;.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if any input parameters are specified</p> </dd>
</dl> 
<dl> 
<dt>security</dt> 
<dd>Methods for the &quot;security&quot; association. <p>From the MAGE-OM documentation:</p> <p>Information on the security for the instance of the class.</p> </dd>
</dl> <dl> 
<dt>$val = $arraygroup-&gt;setSecurity($val)</dt> 
<dd>The restricted setter method for the &quot;security&quot; association. <p>Input parameters: the value to which the &quot;security&quot; association will be set : one of the accepted enumerated values.</p> <p>Return value: the current value of the &quot;security&quot; association : one of the accepted enumerated values.</p> <p>Side effects: none</p> <p>Exceptions: will call &quot;croak()&quot; if no input parameters are specified, or if too many input parameters are specified, or if $val is not an instance of class &quot;Bio::MAGE::AuditAndSecurity::Security&quot;</p> </dd> 
<dt>$val = $arraygroup-&gt;<b>getSecurity()</b></dt> 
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
<dt>Around line 526:</dt> 
<dd>'=item' outside of any '=over'</dd> 
<dt>Around line 611:</dt> 
<dd>You forgot a '=back' before '=head2'</dd> 
<dt>Around line 1363:</dt> 
<dd>Expected '=item 2'</dd> 
<dt>Around line 1368:</dt> 
<dd>Expected '=item 3'</dd> 
<dt>Around line 1373:</dt> 
<dd>Expected '=item 4'</dd>
</dl>
