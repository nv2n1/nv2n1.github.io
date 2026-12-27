---
title: "Dpkg::Control::FieldsCore(3)"
name: "dpkg-control-fieldscore"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-control-fieldscore/"
description: "Dpkg::Control::FieldsCore – manage (list of official) control fields"
---

<p>Dpkg::Control::FieldsCore – manage (list of official) control fields</p> <h2>DESCRIPTION</h2>
<p>The modules contains a list of field names with associated meta-data explaining in which type of control information they are allowed. The types are the CTRL_* constants exported by Dpkg::Control.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>$f = field_capitalize($field_name)</dt> 
<dd>Returns the field name properly capitalized. All characters are lowercase, except the first of each word (words are separated by a hyphen in field names).</dd> 
<dt>$bool = field_is_official($fname)</dt> 
<dd>Returns true if the field is official and known.</dd> 
<dt>$bool = field_is_allowed_in($fname, @types)</dt> 
<dd>Returns true (1) if the field $fname is allowed in all the types listed in the list. Note that you can use type sets instead of individual types (ex: CTRL_FILE_CHANGES | CTRL_CHANGELOG). <p>field_allowed_in(A|B, C) returns true only if the field is allowed in C and either A or B.</p> <p>Undef is returned for non-official fields.</p> </dd> 
<dt>$new_field = field_transfer_single($from, $to, $field)</dt> 
<dd>If appropriate, copy the value of the field named $field taken from the $from Dpkg::Control object to the $to Dpkg::Control object. <p>Official fields are copied only if the field is allowed in both types of objects. Custom fields are treated in a specific manner. When the target is not among CTRL_DSC, CTRL_DEB or CTRL_FILE_CHANGES, then they are always copied as is (the X- prefix is kept). Otherwise they are not copied except if the target object matches the target destination encoded in the field name. The initial X denoting custom fields can be followed by one or more letters among &quot;S&quot; (Source: corresponds to CTRL_DSC), &quot;B&quot; (Binary: corresponds to CTRL_DEB) or &quot;C&quot; (Changes: corresponds to CTRL_FILE_CHANGES).</p> <p>Returns undef if nothing has been copied or the name of the new field added to $to otherwise.</p> </dd> 
<dt>@field_list = field_transfer_all($from, $to)</dt> 
<dd>Transfer all appropriate fields from $from to $to. Calls <b>field_transfer_single()</b> on all fields available in $from. <p>Returns the list of fields that have been added to $to.</p> </dd> 
<dt>@field_list = field_ordered_list($type)</dt> 
<dd>Returns an ordered list of fields for a given type of control information. This list can be used to output the fields in a predictable order. The list might be empty for types where the order does not matter much.</dd> 
<dt>$email = field_parse_maintainer($ctrl)</dt> 
<dd>Parses the &quot;Maintainer&quot; field from the Dpkg::Control $ctrl object, and returns a Dpkg::Email::Address object.</dd> 
<dt>$email_list = field_parse_uploaders($ctrl)</dt> 
<dd>Parses the &quot;Uploaders&quot; field from the Dpkg::Control $ctrl object, and returns a Dpkg::Email::AddressList object, containing the list of Dpkg::Email::Address for each uploader.</dd> 
<dt>($source, $version) = field_parse_binary_source($ctrl)</dt> 
<dd>Parse the <b>Source</b> field in a binary package control stanza. The field contains the source package name where it was built from, and optionally a space and the source version enclosed in parenthesis if it is different from the binary version. <p>Returns a list with the $source name, and the source $version, or undef or an empty list when $ctrl does not contain a binary package control stanza. Neither $source nor $version are validated, but that can be done with <b>Dpkg::Package::pkg_name_is_invalid()</b> and <b>Dpkg::Version::version_check()</b>.</p> </dd> 
<dt>@field_list = <b>field_list_src_dep()</b></dt> 
<dd>List of fields that contains dependencies-like information in a source Debian package.</dd> 
<dt>@field_list = <b>field_list_pkg_dep()</b></dt> 
<dd>List of fields that contains dependencies-like information in a binary Debian package. The fields that express real dependencies are sorted from the stronger to the weaker.</dd> 
<dt>$dep_type = field_get_dep_type($field)</dt> 
<dd>Return the type of the dependency expressed by the given field. Can either be &quot;normal&quot; for a real dependency field (Pre-Depends, Depends, ...) or &quot;union&quot; for other relation fields sharing the same syntax (Conflicts, Breaks, ...). Returns undef for fields which are not dependencies.</dd> 
<dt>$sep_type = field_get_sep_type($field)</dt> 
<dd>Return the type of the field value separator. Can be one of FIELD_SEP_UNKNOWN, FIELD_SEP_SPACE, FIELD_SEP_COMMA or FIELD_SEP_LINE.</dd> 
<dt>$value = field_get_default_value($field)</dt> 
<dd>Return the default value (if any) for the field. If there is no default value then it returns &quot;undef&quot;.</dd> 
<dt>field_register($field, $allowed_types, %opts)</dt> 
<dd>Register a new field as being allowed in control information of specified types. %opts is optional.</dd> 
<dt>$bool = field_insert_after($type, $ref, @fields)</dt> 
<dd>Place field after another one ($ref) in output of control information of type $type. <p>Return true if the field was inserted, otherwise false.</p> </dd> 
<dt>$bool = field_insert_before($type, $ref, @fields)</dt> 
<dd>Place field before another one ($ref) in output of control information of type $type. <p>Return true if the field was inserted, otherwise false.</p> </dd>
</dl> <h2>CHANGES</h2> <h3>Version 1.05 (dpkg 1.23.4)</h3>
<p>New functions: <b>field_parse_maintainer()</b>, <b>field_parse_uploaders()</b>.</p> <h3>Version 1.04 (dpkg 1.23.0)</h3>
<p>Remove argument: <b>field_transfer_single()</b> implicit argument usage.</p> <h3>Version 1.03 (dpkg 1.22.12)</h3>
<p>New function: <b>field_get_default_value()</b>.</p> <h3>Version 1.02 (dpkg 1.22.0)</h3>
<p>Deprecate argument: <b>field_transfer_single()</b> implicit argument usage.</p> <h3>Version 1.01 (dpkg 1.21.0)</h3>
<p>New function: <b>field_parse_binary_source()</b>.</p> <h3>Version 1.00 (dpkg 1.17.0)</h3>
<p>Mark the module as public.</p>
