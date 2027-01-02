---
title: "Declare::Constraints::Simple::Library::Base(3)"
name: "declare-constraints-simple-library-base"
section: "3"
letter: "d"
url: "/docs/linux/man/3-declare-constraints-simple-library-base/"
description: "Declare::Constraints::Simple::Library::Base – Library Base Class"
---

<p>Declare::Constraints::Simple::Library::Base – Library Base Class</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Constraint::Library;
  use warnings;
  use strict;
  # this installs the base class and helper functions
  use Declare::Constraints::Simple-Library;
  # we can also automagically provide other libraries
  # to the importer
  use base 'Declare::Constraints::Simple::Library::Numericals';
  # with this we define a constraint to check a value
  # against a serial number regular expression
  constraint 'SomeSerial',
    sub {
      return sub {
        return _true if $_[0] =~ /\d{3}-\d{3}-\d{4}/;
        return _false('Not in SomeSerial format');
      };
    };
 
  1;</code></pre><h2>DESCRIPTION</h2>
<p>This base class contains the common library functionalities. This includes helper functions and install mechanisms.</p> <h2>METHODS</h2> <h3>install_into($target)</h3>
<p>Installs the base classes and helper functions into the $target namespace. The %CONSTRAINT_GENERATORS package variable of that class will be used as storage for it's constraints.</p> <h3><b>fetch_constraint_declarations()</b></h3>
<p>Class method. Returns all constraints registered to the class.</p> <h3>fetch_constraint_generator($name)</h3>
<p>Class method. Returns the constraint generator code reference registered under $name. The call will raise a &quot;croak&quot; if the generator could not be found.</p> <h3>prepare_generator($constraint_name, $generator)</h3>
<p>Class method. This wraps the $generator in a closure that provides stack and failure-collapsing decisions.</p> <h3>add_constraint_generator($name, $code)</h3>
<p>Class method. The actual registration method, used by &quot;constraint&quot;.</p> <h2>HELPER FUNCTIONS</h2>
<p>Note that some of the helper functions are prefixed with &quot;_&quot;. Although this means they are internal functions, it is ok to call them, as they have a fixed API. They are not distribution internal, but library internal, and only intended to be used from inside constraints.</p> <h3>constraint($name, $code)</h3>
<pre>  constraint 'Foo', sub { ... };
</pre>
<p>This registers a new constraint in the calling library. Note that constraints <b>have to</b> return result objects. To do this, you can use the helper functions &quot;_result($bool, $msg&quot;, <b>_true()</b> and _false($msg).</p> <h3>_result($bool, $msg)</h3>
<p>Returns a new result object. It's validity flag will depend on the $bool argument. The $msg argument is the error message to use on failure.</p> <h3>_false($msg)</h3>
<p>Returns a non-valid result object, with it's message set to $msg.</p> <h3><b>_true()</b></h3>
<p>Returns a valid result object.</p> <h3>_info($info)</h3>
<p>Sets the current failure info to use in the stack info part.</p> <h3>_apply_checks($value, \@constraints, [$info])</h3>
<p>This applies all constraints in the &quot;\@constraints&quot; array reference to the passed $value. You can optionally specify an $info string to be used in the stack of the newly created non-valid results.</p> <h3>_listify($value)</h3>
<p>Puts $value into an array reference and returns it, if it isn't already one.</p> <h3>_with_message($msg, $closure, @args)</h3>
<p>This is the internal version of the general &quot;Message&quot; constraint. It sets the current overridden message to $msg and executes the $closure with @args as arguments.</p> <h3>_with_scope($scope_name, $constraint, @args)</h3>
<p>Applies the $constraint to @args in a newly created scope named by $scope_name.</p> <h3>_set_result($scope, $name, $result)</h3>
<p>Stores the given $result unter the name $name in $scope.</p> <h3>_get_result($scope, $name)</h3>
<p>Returns the result named $name from $scope.</p> <h3>_has_result($scope, $name)</h3>
<p>Returns true only if such a result was registered already.</p> <h2>SEE ALSO</h2>
<p>Declare::Constraints::Simple, Declare::Constraints::Simple::Library</p> <h2>AUTHOR</h2>
<p>Robert 'phaylon' Sedlacek &quot;&lt;phaylon@dunkelheit.at&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is free software, you can redistribute it and/or modify it under the same terms as perl itself.</p>
