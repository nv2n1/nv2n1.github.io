---
title: "UR::Role::Instance(3)"
name: "ur-role-instance"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-role-instance/"
description: "UR::Role::Instance – Represents a role composed with a class with a set of params"
---

<p>UR::Role::Instance – Represents a role composed with a class with a set of params</p> <h2>DESCRIPTION</h2>
<p>When a class composes one or more roles, the role names given in the class description are converted to UR::Role::Instance objects as the class is constructed. These are returned by the class' roles() method.</p> <h3>Methods</h3>
<dl> 
<dt><b>role_name()</b></dt> 
<dd>Returns the name of the role</dd> 
<dt><b>class_name()</b></dt> 
<dd>Returns the name of the class composing the role</dd> 
<dt><b>role_params()</b></dt> 
<dd>Returns a hashref of role params used when the class composed the role</dd>
</dl> <h2>SEE ALSO</h2>
<p>UR::Role, UR::Role::Prototype</p>
