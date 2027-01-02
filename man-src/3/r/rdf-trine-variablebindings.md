---
title: "RDF::Trine::VariableBindings(3)"
name: "rdf-trine-variablebindings"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-variablebindings/"
description: "RDF::Trine::VariableBindings – Variable bindings"
---

<p>RDF::Trine::VariableBindings – Variable bindings</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::VariableBindings version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Trine qw(literal);
  use RDF::Trine::VariableBindings;
  my $vb = RDF::Trine::VariableBindings-&gt;new( {} );
  $vb-&gt;set( foo =&gt; literal("bar") );
  $vb-&gt;set( baz =&gt; literal("blee") );
  $vb-&gt;variables; # qw(foo baz)
  
  my $x = RDF::Trine::VariableBindings-&gt;new( { foo =&gt; literal("bar") } );
  $x-&gt;set( greeting =&gt; literal("hello") );
  my $j = $vb-&gt;join( $x ); # { foo =&gt; "bar", baz =&gt; "blee", greeting =&gt; "hello" }
  my @keys = qw(baz greeting);
  my $p = $j-&gt;project( @keys ); # { baz =&gt; "blee", greeting =&gt; "hello" }
  print $p-&gt;{greeting}-&gt;literal_value; # "hello"</code></pre><h2>DESCRIPTION</h2>
<p>RDF::Trine::VariableBindings objects provide a mapping from variable names to RDF::Trine::Node objects. The objects may be used as a hash reference, with variable names used as hash keys.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new ( \%bindings )&quot;</dt> 
 
<dt>&quot;set ( $variable_name =&gt; $node )&quot;</dt> 
 
<dt>&quot;join ( $row )&quot;</dt> 
<dd>Returns a new VariableBindings object based on the join of this object and $row. If the two variable binding objects cannot be joined, returns undef.</dd> 
<dt>&quot;variables&quot;</dt> 
 
<dt>&quot;project ( @keys )&quot;</dt> 
<dd>Returns a new binding with values for only the keys listed.</dd> 
<dt>&quot;as_string&quot;</dt> 
<dd>Returns a string representation of the variable bindings.</dd> 
<dt>&quot;label ( $label =&gt; $value )&quot;</dt> 
<dd>Sets the named $label to $value for this variable bindings object. If no $value is given, returns the current label value, or undef if none exists.</dd> 
<dt>&quot;copy_labels_from ( $vb )&quot;</dt> 
<dd>Copies the labels from $vb, adding them to the labels for this object.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
