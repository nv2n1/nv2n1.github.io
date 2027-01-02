---
title: "UR::Role(3)"
name: "ur-role"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-role/"
description: "UR::Role – Roles in UR, an alternative to inheritance"
---

<p>UR::Role – Roles in UR, an alternative to inheritance</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Role;
  role My::Role {
      id_by =&gt; [
          role_id_property =&gt; { is =&gt; 'String' },
      ],
      has =&gt; [
          role_property =&gt; { is =&gt; 'String' },
          another_prop  =&gt; { is =&gt; 'Integer' },
      },
      requires =&gt; ['class_method'],
      excludes =&gt; ['Bad::Role'],
  };
  sub role_method { ... }
  package My::Class;
  class My::Class {
      has =&gt; [
          class_property =&gt; { is =&gt; 'Integer ' },
      ],
      roles =&gt; ['My::Role'],
  };
  sub class_method { ... }
  my $obj = My::Class-&gt;new();
  $obj-&gt;does('My::Role');  # true</code></pre><h2>DESCRIPTION</h2>
<p>Roles are used to encapsulate a piece of behavior to be used in other classes. They have properties and methods that get melded into any class that composes them. A Role can require any composing class to implement a list of methods or properties.</p>
<p>Roles are not classes. They can not be instantiated or inherited from. They are composed into a class by listing their names in the &quot;roles&quot; attribute of a class definition.</p> <h3>Defining a Role</h3>
<p>Roles are defined with the &quot;role&quot; keyword. Their definition looks very similar to a class definition as described in UR::Object::Type::Initializer. In particular, Roles have a &quot;has&quot; section to define properties, and accept many class-meta attributes such as 'id_generator', 'valid_signals', and 'doc'.</p>
<p>Roles may implement operator overloading via the 'use overload' mechanism.</p>
<p>Roles also have unique attributes to declare restrictions on their use.</p>
<dl> 
<dt>requires</dt> 
<dd>A listref of property and method names that must appear in any class composing the Role. Properties and methods defined in other roles or parent classes can satisfy a requirement.</dd> 
<dt>excludes</dt> 
<dd>A listref of Role names that may not be composed together with this Role. This is useful to declare incompatibilities between roles.</dd>
</dl> <h3>Composing a Role</h3>
<p>Compose one or more Roles into a class using the 'roles' attribute in a class definition.</p>

<pre>  class My::Class {
      roles =&gt; ['My::Role', 'Other::Role'],
      is =&gt; ['Parent::Class'],
      has =&gt; ['prop_a','prop_b'],
  };
</pre>
<p>Properties and meta-attributes from the Roles get copied into the composing class. Subroutines defined in the Roles' namespaces are imported into the class's namespace. Operator overloads defined in the Roles are applied to the class.</p>
<p><i>Property and meta-attribute conflicts</i></p>
<p>An exception is thrown if multiple Roles are composed together that define the same property, even if the composing class defines the same property in an attempt to override them.</p>
<p>A class may declare a property with the same name that a role also declares. The definition in the class overrides whatever appears in the role. An exception is thrown if a role declares an ID property in the 'id_by' section and the consuming class redeclares it in the 'has' section as a normal property.</p>
<p><i>Method conflicts</i></p>
<p>An exception is thrown if multiple Roles are composed together that define the same subroutine, or if the composing class (or any of its parent classes) defines the same subroutine as any of the roles.</p>
<p>If the class wants to override a subroutine defined in one of its roles, the override must be declared with the &quot;Overrides&quot; attribute.</p>

<pre>  sub overridden_method : Overrides(My::Role, Other::Role) { ... }
</pre>
<p>All the conflicting role names must be listed in the override, separated by commas. The class will probably implement whatever behavior is required, maybe by calling one role's method or the other, both methods, neither, or anything else.</p>
<p>To call a function in a role, the function's fully qualified name, including the role's package, must be used.</p>
<p><i>Overload conflicts</i></p>
<p>Like with method conflicts, an exception is thrown if multiple Roles are composed together that overload the same operator unless the composing class also overloads that same operator.</p>
<p>An exception is also thrown if composed roles define incompatible 'fallback' behavior. If a role does not specify 'fallback', or explicitly sets it to &quot;undef&quot;, it is compatible with other values. A Role that sets its 'fallback' value to true or false is only compatible with other roles' values of undef or the same true or false value.</p> <h3>__import__</h3>
<p>Each time a Role is composed into a class, its &quot;__import__()&quot; method is called. &quot;__import__()&quot; is passed two arguments:</p>
<ul> <li>The name of the role</li> <li>The class metadata object composing the role.</li>
</ul>
<p>This happens after the class is completely constructed.</p> <h3>Parameterized Roles</h3>
<p>Scalar variables with the &quot;RoleParam&quot; attribute are designated as role params. Values can be supplied when a role composes the role as a means to provide more flexibility and genericity for a role.</p>

<pre>  package ObjectDisplayer;
  use ProjectNamespace;
  our $target_type : RoleParam(target_type);
  role ObjectDisplayer {
      has =&gt; [
          target_object =&gt; { is =&gt; $target_type },
      ],
  };
  package ShowCars;
  class ShowCars {
      roles =&gt; [ ObjectDisplayer-&gt;create(target_type =&gt; 'Car' ],
  };
</pre>
<p>When the role is composed, the call to create() in the class definition creates a UR::Role::Instance to represent the ObjectDisplayer role being composed into the ShowCars class with the params &quot;{ target_type =&quot; 'car' }&gt;. Values for the role param values in the role definition are swapped out with the provided values as the role's properties are composed into the class.</p>
<p>At run-time, these role param variables are tied with the UR::Role::Param class. Its &quot;FETCH&quot; method searches the call stack for the first function whose invocant composes the role where the variable's value is being fetched from. The proper param value is returned.</p>
<p>An exception is thrown if a class composes a role and either provides unknown role params or omits values for existing params.</p> <h3>Method Modifiers</h3>
<p>Roles can hook into methods defined in consuming classes by using the &quot;before&quot;, &quot;after&quot; and &quot;around&quot; method modifiers.</p>

<pre>  use UR;
  package RoleWithModifiers;
  use UR::Role qw(before after around);
  role RoleWithModifiers { };
  before 'do_something' =&gt; sub {
      my($self, @params) = @_;
      print &quot;Calling do_something with params &quot;,join(',',@params),&quot;\n&quot;;
  };
  after 'do_something' =&gt; sub {
      my($rv, $self, @params) = @_;
      print &quot;Result from do_something: $rv\n&quot;;
  };
  around 'do_something' =&gt; sub {
      my($orig, $self, @params) = @_;
      print &quot;Wrapped call to do_something params &quot;,join(',',@params),&quot;\n&quot;;
      my $rv = $self-&gt;$orig(@params);
      print &quot;The wrapped call to do_something returned $rv\n&quot;;
      return 123;
  };
  package ClassUsingRole;
  class ClassUsingRole { roles =&gt; 'RoleWithModifiers' };
  sub do_something {
      print &quot;In original do_something\n&quot;;
      return 'abc';
  }
  my $rv = ClassUsingRole-&gt;create()-&gt;do_something();
  print &quot;The call to do_something returned $rv\n&quot;;
</pre>
<p>Running this code will generate the following output:</p>

<pre>  Wrapped call to do_something params
  Calling do_something with params
  In original do_something
  Result from do_something: abc
  The wrapped call to do_something returned abc
  The call to do_something returned 123
</pre>
<p>Method modifiers are applied in the order they appear in the role's implementation.</p>
<dl> 
<dt>before(@params)</dt> 
<dd>A &quot;before&quot; modifier runs before the named method. It receives all the arguments and &quot;wantarray&quot; context as the original method call. It cannot affect the parameters to the original method call, and its return value is ignored.</dd> 
<dt>after($rv, @params)</dt> 
<dd>The first argument to an &quot;after&quot; modifier is the return value of the original method call, the remaining arguments and &quot;wantarray&quot; context are the same as the original method call. If the original method was called in list context, then $rv will be an arrayref containing the list of return values. This modifier's return value is ignored.</dd> 
<dt>around($orig, @params)</dt> 
<dd>An &quot;around&quot; modifier is run in place of the original method, and receives a coderef of the original method as its first argument. Around modifiers can munge arguments and return values, and control when and whether the original method is called.</dd>
</dl> <h2>SEE ALSO</h2>
<p>UR, UR::Object::Type::Initializer, UR::Role::Instance, UR::Role::Param</p>
