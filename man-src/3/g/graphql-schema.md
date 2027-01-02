---
title: "GraphQL::Schema(3)"
name: "graphql-schema"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-schema/"
description: "GraphQL::Schema – GraphQL schema object"
---

<p>GraphQL::Schema – GraphQL schema object</p> <h2>SYNOPSIS</h2>
<pre><code>  use GraphQL::Schema;
  use GraphQL::Type::Object;
  my $schema = GraphQL::Schema-&gt;new(
    query =&gt; GraphQL::Type::Object-&gt;new(
      name =&gt; 'Query',
      fields =&gt; {
        getObject =&gt; {
          type =&gt; $interfaceType,
          resolve =&gt; sub {
            return {};
          }
        }
      }
    )
  );</code></pre><h2>DESCRIPTION</h2>
<p>Class implementing GraphQL schema.</p> <h2>ATTRIBUTES</h2> <h3>query</h3> <h3>mutation</h3> <h3>subscription</h3> <h3>types</h3>
<p>Defaults to the types returned by &quot;registered&quot; in GraphQL::Plugin::Type. Note that this includes the standard scalar types always loaded by GraphQL::Type::Scalar. If you wish to supply an overriding value for this attribute, bear that in mind.</p> <h3>directives</h3> <h2>METHODS</h2> <h3>name2type</h3>
<p>In this schema, returns a hash-ref mapping all types' names to their type object.</p> <h3>get_possible_types($abstract_type)</h3>
<p>In this schema, get all of either the implementation types (if interface) or possible types (if union) of the $abstract_type.</p> <h3>is_possible_type($abstract_type, $possible_type)</h3>
<p>In this schema, is the given $possible_type either an implementation (if interface) or a possibility (if union) of the $abstract_type?</p> <h3>assert_object_implements_interface($type, $iface)</h3>
<p>In this schema, does the given $type implement interface $iface? If not, throw exception.</p> <h3>from_ast($ast[, \%kind2class])</h3>
<p>Class method. Takes AST (array-ref of hash-refs) made by &quot;parse&quot; in GraphQL::Language::Parser and returns a schema object. Will not be a complete schema since it will have only default resolvers.</p>
<p>If &quot;\%kind2class&quot; is given, it will override the default mapping of SDL keywords to Perl classes. This is probably most useful for GraphQL::Type::Object. The default is available as %GraphQL::Schema::KIND2CLASS. E.g.</p>

<pre>  my $schema = GraphQL::Schema-&gt;from_ast(
    $doc,
    { %GraphQL::Schema::KIND2CLASS, type =&gt; 'GraphQL::Type::Object::DBIC' }
  );
</pre>
<p>Makes available the additional types returned by &quot;registered&quot; in GraphQL::Plugin::Type.</p> <h3>from_doc($doc[, \%kind2class])</h3>
<p>Class method. Takes text that is a Schema Definition Language (SDL) (aka Interface Definition Language) document and returns a schema object. Will not be a complete schema since it will have only default resolvers.</p>
<p>As of v0.32, this accepts both old-style &quot;meaningful comments&quot; and new-style string values, as field or type descriptions.</p>
<p>If &quot;\%kind2class&quot; is given, it will override the default mapping of SDL keywords to Perl classes. This is probably most useful for GraphQL::Type::Object. The default is available as %GraphQL::Schema::KIND2CLASS.</p> <h3>to_doc($doc)</h3>
<p>Returns Schema Definition Language (SDL) document that describes this schema object.</p>
<p>As of v0.32, this produces the new-style descriptions that are string values, rather than old-style &quot;meaningful comments&quot;.</p>
<p>As of v0.33, will not return a description of types supplied with the attribute &quot;types&quot;. Obviously, by default this includes types returned by &quot;registered&quot; in GraphQL::Plugin::Type.</p> <h3>name2directive</h3>
<p>In this schema, returns a hash-ref mapping all directives' names to their directive object.</p> <h2>FUNCTIONS</h2> <h3>lookup_type($typedef, $name2type)</h3>
<p>Turns given AST fragment into a type.</p>
<p>If the hash-ref's &quot;type&quot; member is a string, will return a type of that name.</p>
<p>If an array-ref, first element must be either &quot;list&quot; or &quot;non_null&quot;, second will be a recursive AST fragment, which will be passed into a recursive call. The result will then have the modifier method (&quot;list&quot; or &quot;non_null&quot;) called, and that will be returned.</p>
