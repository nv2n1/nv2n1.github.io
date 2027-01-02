---
title: "UR::Role::Prototype(3)"
name: "ur-role-prototype"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-role-prototype/"
description: "UR::Role::Prototype – Implementation for defining and composing roles"
---

<p>UR::Role::Prototype – Implementation for defining and composing roles</p> <h2>DESCRIPTION</h2>
<p>Basic info about using roles is described in the documentation for UR::Role.</p>
<p>When a role is defined using the &quot;role&quot; keyword, it creates a UR::Role::Prototype instance. Role prototypes represent an uncomposed role. They have most of the same properties as UR::Object::Type instances.</p> <h3>Methods</h3>
<dl> 
<dt>property_data($property_name)</dt> 
<dd>Returns a hashref of property data about the named property.</dd> 
<dt><b>has_property_names()</b></dt> 
<dd>Returns a list of all the properties named in the role's &quot;has&quot;.</dd> 
<dt><b>id_by_property_names()</b></dt> 
<dd>Returns a list of all the properties named in the roles's &quot;id_by&quot;.</dd> 
<dt><b>method_names()</b></dt> 
<dd>Returns a list of all the function names in the role's namespace.</dd> 
<dt>define(%role_definition)</dt> 
<dd>Define a role and return the role prototype.</dd> 
<dt><b>role_name()</b></dt> 
<dd>Return the name of the role.</dd> 
<dt><b>class_names()</b></dt> 
<dd>Returns a list of the names of the classes composing this role.</dd> 
<dt><b>requires()</b></dt> 
<dd>Returns an arrayref of strings. These strings must exist in composing classes, either as properties or methods.</dd> 
<dt><b>excludes()</b></dt> 
<dd>Returns an arrayref of role names that may not be composed with this role.</dd>
</dl> <h3>Role namespace methods</h3>
<p>When a role is defined, these methods are injected into the role's namespace</p>
<dl> 
<dt>create(%params)</dt> 
<dd>Return a UR::Role::PrototypeWithParams object representing this role with a set of params immediately before it is composed into a class. See the section on Parameterized Roles in UR::Role.</dd> 
<dt>__role__()</dt> 
<dd>Calls the above create() method with no arguments. This is used by the role composition mechanism to trigger autoloading the role's module when role names are given as strings in a class definition.</dd>
</dl> <h2>SEE ALSO</h2>
<p>UR, UR::Object::Type::Initializer, UR::Role::Instance, UR::Role::PrototypeWithParams</p>
