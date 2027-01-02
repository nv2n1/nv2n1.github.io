---
title: "UR::Role::PrototypeWithParams(3)"
name: "ur-role-prototypewithparams"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-role-prototypewithparams/"
description: "UR::Role::PrototypeWithParams – Binds a set of params to a role"
---

<p>UR::Role::PrototypeWithParams – Binds a set of params to a role</p> <h2>DESCRIPTION</h2>
<p>Objects of this class are returned when calling create() on a role's class. They exist temporarily as a class is being defined as a means of binding a set of role params to a UR::Role::Prototype to use in the &quot;roles&quot; section of a class description. See the &quot;Parameterized Roles&quot; section in UR::Role.</p> <h3>Methods</h3>
<dl> 
<dt>create(prototype =&gt; $role_proto, role_params =&gt; $hashref)</dt> 
<dd>The constructor. Both arguments are required.</dd> 
<dt>__role__()</dt> 
<dd>Returns itself. Used by the role composition mechanism to trigger autoloading the role's module when role names are given as strings in a class definition.</dd> 
<dt>instantiate_role_instance($class_name)</dt> 
<dd>Return a UR::Role::Instance object.</dd>
</dl> <h2>SEE ALSO</h2>
<p>UR::Role, UR::Role::Prototype, UR::Role::Instance</p>
