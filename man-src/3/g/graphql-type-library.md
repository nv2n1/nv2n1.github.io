---
title: "GraphQL::Type::Library(3)"
name: "graphql-type-library"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-type-library/"
description: "GraphQL::Type::Library – GraphQL type library"
---

<p>GraphQL::Type::Library – GraphQL type library</p> <h2>SYNOPSIS</h2>
<pre><code>    use GraphQL::Type::Library -all;
    has name =&gt; (is =&gt; 'ro', isa =&gt; StrNameValid, required =&gt; 1);</code></pre><h2>DESCRIPTION</h2>
<p>Provides Type::Tiny types.</p> <h2>TYPES</h2> <h3>StrNameValid</h3>
<p>If called with a string that is not a valid GraphQL name, will throw an exception. Suitable for passing to an &quot;isa&quot; constraint in Moo.</p> <h3>ValuesMatchTypes</h3>
<p>Subtype of &quot;HashRef&quot; in Types::Standard, whose values are hash-refs. Takes two parameters:</p>
<dl> 
<dt>value keyname</dt> 
<dd>Optional within the second-level hashes.</dd> 
<dt>type keyname</dt> 
<dd>Values will be a GraphQL::Type. Mandatory within the second-level hashes.</dd>
</dl>
<p>In the second-level hashes, the values (if given) must pass the GraphQL type constraint.</p> <h3>FieldsGot</h3>
<p>Data item describing the fields found in a particular object in a query. Preserves their order.</p> <h3>FieldMapInput</h3>
<p>Hash-ref mapping field names to a hash-ref description. Description keys, all optional except &quot;type&quot;:</p>
<dl> 
<dt>type</dt> 
<dd>GraphQL input type for the field.</dd> 
<dt>default_value</dt> 
<dd>Default value for this argument if none supplied. Must be same type as the &quot;type&quot; (implemented with type &quot;ValuesMatchTypes&quot;. <b>NB</b> this is a Perl value, not a JSON/GraphQL value.</dd> 
<dt>description</dt> 
<dd>Description.</dd>
</dl> <h3>FieldMapOutput</h3>
<p>Hash-ref mapping field names to a hash-ref description. Description keys, all optional except &quot;type&quot;:</p>
<p><i>type</i></p>
<p>GraphQL output type for the field.</p>
<p><i>args</i></p>
<p>A &quot;FieldMapInput&quot;.</p>
<p><i>subscribe</i></p>
<p>Code-ref to return a subscription to the field from a given source-object. See &quot;subscribe&quot; in GraphQL::Subscription.</p>
<p><i>deprecation_reason</i></p>
<p>Reason if deprecated. If given, also sets a boolean key of &quot;is_deprecated&quot; to true.</p>
<p><i>description</i></p>
<p>Description.</p>
<p><i>resolve</i></p>
<p>Code-ref to return a given property from a given source-object. A key concept is to remember that the &quot;object&quot; on which these fields exist, were themselves returned by other fields.</p>
<p>There are no restrictions on what you can return, so long as it is a scalar, and if your return type is a list, that scalar is an array-ref.</p>
<p>Emphasis has been put on there being Perl values here. Conversion between Perl and GraphQL values is taken care of by scalar types, and it is only scalar information that will be returned to the client, albeit in the shape dictated by the object types.</p>
<p>An example function that takes a name and GraphQL type, and returns a field definition, with a resolver that calls read-only Moo accessors, suitable for placing (several of) inside the hash-ref defining a type's fields:</p>

<pre>  sub _make_moo_field {
    my ($field_name, $type) = @_;
    ($field_name =&gt; { resolve =&gt; sub {
      my ($root_value, $args, $context, $info) = @_;
      my @passon = %$args ? ($args) : ();
      return undef unless $root_value-&gt;can($field_name);
      $root_value-&gt;$field_name(@passon);
    }, type =&gt; $type });
  }
  # ...
    fields =&gt; {
      _make_moo_field(name =&gt; $String),
      _make_moo_field(description =&gt; $String),
    },
  # ...
</pre>
<p>The code-ref will be called with these parameters:</p>
<p>$source</p>
<p>The Perl entity (possibly a blessed object) returned by the resolver that conjured up this GraphQL object.</p>
<p>$args</p>
<p>Hash-ref of the arguments passed to the field. The values will be Perl values.</p>
<p>$context</p>
<p>The &quot;context&quot; value supplied to the call to &quot;execute&quot; in GraphQL::Execution. Can be used for authenticated user information, or a per-request cache.</p>
<p>$info</p>
<p>A hash-ref describing this node of the request; see &quot;info hash&quot; below.</p>
<p><i>info hash</i></p>
<p>field_name</p>
<p>The real name of this field.</p>
<p>field_nodes</p>
<p>The array of Abstract Syntax Tree (AST) nodes that refer to this field in this &quot;selection set&quot; (set of fields) on this object. There may be more than one such set for a given field, if it is requested more than once with a given name (not with an alias) - the results will be combined into one reply.</p>
<p>return_type</p>
<p>The return type.</p>
<p>parent_type</p>
<p>The type of which this field is part.</p>
<p>path</p>
<p>The hierarchy of fields from the query root to this field-resolution.</p>
<p>schema</p>
<p>GraphQL::Schema object.</p>
<p>fragments</p>
<p>Any fragments applying to this request.</p>
<p>root_value</p>
<p>The &quot;root value&quot; given to &quot;execute&quot;.</p>
<p>operation</p>
<p>A hash-ref describing the operation (&quot;query&quot;, etc) being executed.</p>
<p>variable_values</p>
<p>the operation's arguments, filled out with the variables hash supplied to the request.</p>
<p>promise_code</p>
<p>A hash-ref. The relevant value supplied to the &quot;execute&quot; function.</p> <h3>Int32Signed</h3>
<p>32-bit signed integer.</p> <h3>ArrayRefNonEmpty</h3>
<p>Like &quot;ArrayRef&quot; in Types::Standard but requires at least one entry.</p> <h3>UniqueByProperty</h3>
<p>An ArrayRef, its members' property (the one in the parameter) can occur only once.</p>

<pre>  use Moo;
  use GraphQL::Type::Library -all;
  has types =&gt; (
    is =&gt; 'ro',
    isa =&gt; UniqueByProperty['name'] &amp; ArrayRef[InstanceOf['GraphQL::Type::Object']],
    required =&gt; 1,
  );
</pre> <h3>ExpectObject</h3>
<p>A &quot;Maybe[HashRef]&quot; that produces a GraphQL-like message if it fails, saying &quot;found not an object&quot;.</p> <h3>DocumentLocation</h3>
<p>Hash-ref that has keys &quot;line&quot; and &quot;column&quot; which are &quot;Int&quot;.</p> <h3>JSONable</h3>
<p>A value that will be JSON-able.</p> <h3>ErrorResult</h3>
<p>Hash-ref that has keys &quot;message&quot;, &quot;location&quot;, &quot;path&quot;, &quot;extensions&quot;.</p> <h3>ExecutionResult</h3>
<p>Hash-ref that has keys &quot;data&quot; and/or &quot;errors&quot;.</p>
<p>The &quot;errors&quot;, if present, will be an array-ref of &quot;ErrorResult&quot;.</p>
<p>The &quot;data&quot; if present will be the return data, being a hash-ref whose values are either further hashes, array-refs, or scalars. It will be JSON-able.</p> <h3>ExecutionPartialResult</h3>
<p>Hash-ref that has keys &quot;data&quot; and/or &quot;errors&quot;. Like &quot;ExecutionResult&quot; above, but the &quot;errors&quot;, if present, will be an array-ref of GraphQL::Error objects.</p> <h3>Promise</h3>
<p>An object that has a &quot;then&quot; method.</p> <h3>PromiseCode</h3>
<p>A hash-ref with three keys: &quot;resolve&quot;, &quot;all&quot;, &quot;reject&quot;. The values are all code-refs that take one value (for &quot;all&quot;, an array-ref), and create the given kind of Promise.</p>
<p>An example, enabling interoperation with Promises:</p>

<pre>  use Promises qw(collect resolved rejected);
  {
    all     =&gt; \&amp;collect,
    resolve =&gt; \&amp;resolved,
    reject  =&gt; \&amp;rejected,
  },
</pre>
<p>Must also have a &quot;new&quot; key for use with GraphQL::Subscription, with code returning a promise that can then have &quot;resolve&quot; or &quot;reject&quot; called on it.</p> <h3>AsyncIterator</h3>
<p>An instance of GraphQL::AsyncIterator.</p> <h2>AUTHOR</h2>
<p>Ed J, &quot;&lt;etj at cpan.org&gt;&quot;</p>
