---
title: "UR::Role::Param(3)"
name: "ur-role-param"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-role-param/"
description: "UR::Role::Param – Role parameters as package variables"
---

<p>UR::Role::Param – Role parameters as package variables</p> <h2>SYNOPSIS</h2>
<pre><code>  package ProjectNamespace::LoggingRole;
  use ProjectNamespace;
  our $logging_object : RoleParam(logging_obejct);
  role ProjectNamespace::SomeParameterizedRole { };
  sub log {
      my($self, $message) = @_;
      $logging_object-&gt;log($message);
  }
  package ThingThatLogs;
  my $logger = create_a_logging_object();
  class ThingThatLogs {
      roles =&gt; [ ProjectNamespace::SomeParameterizedRole-&gt;create(logging_object =&gt; $logger) ],
  };</code></pre><h2>DESCRIPTION</h2>
<p>Roles can be configured by declaring variables with the &quot;RoleParam&quot; attribute. These variables acquire values by calling create() on the role's name and giving values for all the role's parameters. More information about declaring and using these parameters is described in the &quot;Parameterized Roles&quot; section of UR::Role.</p>
<p>When the variables are initially declared, their value is initialized to a reference to a UR::Role::Param. This represents a placeholder value to be filled in later. The value may be used in a role definition or in any subroutine.</p>
<p>When the role is composed into a class, the placeholder values are replaced with the actual values given in the create() call on the role's name. The original RoleParam variable is then tied to the UR::Role::Param class; it's &quot;FETCH&quot; method returns the proper value by searching the call stack for the first method whose invocant class has composed the role where the FETCH originated from. It returns the value given when the role was composed into the class.</p>
<p>These role param variables are read-only.</p>
<p>Each variable with the RoleParam attribute becomes a required argument when the role is instantiated .</p> <h2>SEE ALSO</h2>
<p>UR::Role, UR::Role::Prototype, UR::Role::Instance</p>
