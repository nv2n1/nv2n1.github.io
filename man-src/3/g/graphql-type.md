---
title: "GraphQL::Type(3)"
name: "graphql-type"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-type/"
description: "GraphQL::Type – GraphQL type object"
---

<p>GraphQL::Type – GraphQL type object</p> <h2>SYNOPSIS</h2>
<pre><code>    extends qw(GraphQL::Type);</code></pre><h2>DESCRIPTION</h2>
<p>Superclass for other GraphQL type classes to inherit from.</p> <h2>ENCODING</h2>
<p>Those Perl classes each implement a GraphQL type. Each item of GraphQL data has a GraphQL type. Such an item of data can also be represented within Perl. Objects of that Perl class take responsibility for translating between the Perl representation and the &quot;GraphQL representation&quot;. A &quot;GraphQL representation&quot; means something JSON-encodeable: an &quot;object&quot; (in Perl terms, a hash), an array (Perl: array-reference), string, number, boolean, or null.</p>
<p>See &quot;METHODS&quot; for generic methods to translate back and forth between these worlds.</p>
<p>Code that you provide to do this translation must return things that <i>can</i> be JSON-encoded, not things that <i>have been</i> so encoded: this means, among other things, do not surround strings in &quot;&quot;&quot;, and for boolean values, use the mechanism in JSON::MaybeXS: &quot;JSON-&quot;true&gt; etc.</p> <h2>SUBCLASSES</h2>
<p>These subclasses implement part of the GraphQL language specification. Objects of these classes implement user-defined types used to implement a GraphQL API.</p>
<dl> 
<dt>GraphQL::Type::Enum</dt> 
 
<dt>GraphQL::Type::InputObject</dt> 
 
<dt>GraphQL::Type::Interface</dt> 
 
<dt>GraphQL::Type::List</dt> 
 
<dt>GraphQL::Type::NonNull</dt> 
 
<dt>GraphQL::Type::Object</dt> 
 
<dt>GraphQL::Type::Scalar - also implements example types such as &quot;String&quot;</dt> 
 
<dt>GraphQL::Type::Union</dt> 

</dl> <h2>ROLES</h2>
<p>These roles implement part of the GraphQL language specification. They are applied to objects of GraphQL::Type classes, either to facilitate type constrants, or as noted below.</p>
<dl> 
<dt>GraphQL::Role::FieldsInput - provides &quot;fields&quot; attribute for an input type</dt> 
 
<dt>GraphQL::Role::FieldsOutput - provides &quot;fields&quot; attribute for an output type</dt> 
 
<dt>GraphQL::Role::Abstract - abstract type</dt> 
 
<dt>GraphQL::Role::Composite - type has fields</dt> 
 
<dt>GraphQL::Role::Input - type can be an input</dt> 
 
<dt>GraphQL::Role::Leaf - simple type - enum or scalar</dt> 
 
<dt>GraphQL::Role::Listable - can be list-wrapped; provides convenience method</dt> 
 
<dt>GraphQL::Role::Named - has a &quot;name&quot; and &quot;description&quot;, provided by this role</dt> 
 
<dt>GraphQL::Role::Nullable - can be null-valued</dt> 
 
<dt>GraphQL::Role::Output - type can be an output</dt> 

</dl> <h2>TYPE LIBRARY</h2>
<p>GraphQL::Type::Library - implements various Type::Tiny type constraints, for use in Moo attributes, and Function::Parameters/Return::Type methods and functions.</p> <h2>METHODS</h2> <h3>uplift</h3>
<p>Turn given Perl entity into valid Perl value for this type if possible.</p> <h3>graphql_to_perl</h3>
<p>Turn given GraphQL entity into Perl entity.</p> <h3>perl_to_graphql</h3>
<p>Turn given Perl entity into GraphQL entity.</p> <h3>from_ast($name2type, $ast_node)</h3>
<p>Class method. $name2type is a hash-ref populated by &quot;from_ast&quot; in GraphQL::Schema. Takes a hash-ref node from an AST made by &quot;parse&quot; in GraphQL::Language::Parser. Returns a type object.</p> <h3>to_doc($doc)</h3>
<p>Returns Schema Definition Language (SDL) document that describes this object.</p>
