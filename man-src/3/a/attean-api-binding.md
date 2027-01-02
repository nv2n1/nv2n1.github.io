---
title: "Attean::API::Binding(3)"
name: "attean-api-binding"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-api-binding/"
description: "Attean::API::Binding – Name to term bindings"
---

<p>Attean::API::Binding – Name to term bindings</p> <h2>VERSION</h2>
<p>This document describes Attean::API::Binding version 0.035</p> <h2>DESCRIPTION</h2>
<p>The Attean::API::Binding role defines a common API for all objects that map names to Attean::API::Term objects. This includes triples, quads, and SPARQL results (variable bindings).</p> <h2>REQUIRED METHODS</h2>
<p>Classes consuming this role must provide the following methods:</p>
<dl> 
<dt>value( $name )</dt> 
<dd>Returns the Attean::API::Term object mapped to the variable named $name, or &quot;undef&quot; if no such term is mapped.</dd> 
<dt>&quot;variables&quot;</dt> 
<dd>Returns a list of the variable names mapped to Attean::API::Term objects in this mapping.</dd> 
<dt>apply_map( $mapper )</dt> 
<dd>Returns a new mapping object (of the same class as the referent) with term objects rewritten using the supplied Attean::Mapper object $mapper.</dd>
</dl> <h2>METHODS</h2>
<p>This role provides default implementations of the following methods:</p>
<dl> 
<dt>&quot;mapping&quot;</dt> 
<dd>Returns a HASH mapping variable names to Attean::API::Term objects.</dd> 
<dt>&quot;values&quot;</dt> 
<dd>Returns a list of Attean::API::Term objects corresponding to the variable names returned by the referent's &quot;variables&quot; method.</dd> 
<dt>&quot;tuples_string&quot;</dt> 
<dd>Returns a string serialization of the Attean::API::Term objects in the order they are returned by the referent's &quot;values&quot; method.</dd> 
<dt>&quot;as_string&quot;</dt> 
<dd>Returns a string serialization of the variable bindings.</dd> 
<dt>&quot;has_blanks&quot;</dt> 
<dd>Returns true if any variable is bound to an Attean::API::Blank term, false otherwise.</dd> 
<dt>sameTerms( $other )</dt> 
 
<dt>equals( $other )</dt> 
 
<dt>&quot;blanks&quot;</dt> 
<dd>Returns all the values in this mapping (recursively, if any values are embedded bindings) that are blank nodes.</dd> 
<dt>&quot;referenced_variables&quot;</dt> 
<dd>Returns a list of the names of any variable values that are referenced in this binding (recursively, if any values are embedded bindings).</dd> 
<dt>&quot;is_ground&quot;</dt> 
<dd>Returns tue is all the bound values consume Attean::API::Term, false otherwise.</dd> 
<dt>values_consuming_role( $role )</dt> 
<dd>Returns the list of bound values that consume $role.</dd> 
<dt>&quot;tree_attributes&quot;</dt> 
<dd>Returns the variables which are bound in this object.</dd> 
<dt>apply_bindings( $binding )</dt> 
<dd>Construct a new binding by replacing variables with their bound values from $binding.</dd> 
<dt>&quot;parse ( $string )&quot;</dt> 
<dd>Returns a triple or quad pattern object using the variables and/or terms parsed from $string in SPARQL syntax.</dd> 
<dt>project( @keys )</dt> 
<dd>Returns a new Attean::Result binding which contains variable-value mappings from the invocant for every variable name in @keys.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
