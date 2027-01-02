---
title: "Graphics::Primitive::ComponentList(3)"
name: "graphics-primitive-componentlist"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-primitive-componentlist/"
description: "Graphics::Primitive::ComponentList – List of Components"
---

<p>Graphics::Primitive::ComponentList – List of Components</p> <h2>DESCRIPTION</h2>
<p>Maintains a list of components and their constraints. This is implemented as a class to provide functionality above and beyond a simple array.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $c = Graphics::Primitive::ComponentList-&gt;new;
  $c-&gt;add_component($comp, $constraint);
  my $cindex = $c-&gt;find_component($comp-&gt;name);</code></pre><h2>METHODS</h2> <h3>Constructor</h3>
<dl> 
<dt><i>new</i></dt> 
<dd>Creates a new Container.</dd>
</dl> <h3>Instance Methods</h3>
<dl> 
<dt><i>add_component ($component, </i><i>$constraint</i><i>)</i></dt> 
<dd>Add a component to the list. Returns a true value if the component was added successfully. A second argument may be required, please consult the POD for your specific layout manager implementation. <p>Before the component is added, it is passed to the validate_component method. If validate_component does not return a true value, then the component is not added.</p> </dd> 
<dt><i>clear</i></dt> 
<dd>Reset components and constraints to empty arrayrefs.</dd> 
<dt><i>component_count</i></dt> 
<dd>Returns the number of components in this list.</dd> 
<dt><i>constraint_count</i></dt> 
<dd>Returns the number of constraints in this list.</dd> 
<dt><i>each</i></dt> 
<dd>Calls the supplied CODEREF for each component in this list, passing the component and it's constraints as arguments.  <pre>  my $flist = $list-&gt;each(
    sub{
        my ($component, $constraint) = @_; $comp-&gt;class('foo)
    }
  );
    </pre> </dd> 
<dt><i>find</i></dt> 
<dd>Returns a new ComponentList containing only the components for which the supplied CODEREF returns true. The coderef is called for each component and is passed the component and it's constraints. Undefined components (the ones left around after a remove_component) are automatically skipped.  <pre>  my $flist = $list-&gt;find(
    sub{
      my ($component, $constraint) = @_; return $comp-&gt;class eq 'foo'
    }
  );
    </pre> <p>If no matching components are found then a new list is returned so that simple calls liked $container-&gt;find(...)-&gt;each(...) don't explode.</p> </dd> 
<dt><i>find_component</i></dt> 
<dd>Returns the index of the first component with the supplied name. Returns undef if no component with that name is found.</dd> 
<dt><i>get_component</i></dt> 
<dd>Get the component at the specified index.</dd> 
<dt><i>get_constraint</i></dt> 
<dd>Get the constraint at the specified index.</dd> 
<dt><i>remove_component</i></dt> 
<dd>Removes a component and it's constraint. <b>Components must have names to be</b> <b>removed.</b> Returns an arrayref of Components that were removed.</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright 2008-2009 by Cory G Watson.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-geometry-primitive at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Geometry-Primitive&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2009 by Cory G Watson.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
