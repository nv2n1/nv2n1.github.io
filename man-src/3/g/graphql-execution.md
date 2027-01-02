---
title: "GraphQL::Execution(3)"
name: "graphql-execution"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-execution/"
description: "GraphQL::Execution – Execute GraphQL queries"
---

<p>GraphQL::Execution – Execute GraphQL queries</p> <h2>SYNOPSIS</h2>
<pre><code>  use GraphQL::Execution qw(execute);
  my $result = execute($schema, $doc, $root_value);</code></pre><h2>DESCRIPTION</h2>
<p>Executes a GraphQL query, returns results.</p> <h2>METHODS</h2> <h3>execute</h3>
<pre>  my $result = execute(
    $schema,
    $doc, # can also be AST
    $root_value,
    $context_value,
    $variable_values,
    $operation_name,
    $field_resolver,
    $promise_code,
  );
</pre>
<dl> 
<dt>$schema</dt> 
<dd>A GraphQL::Schema.</dd> 
<dt>$doc</dt> 
<dd>Either a GraphQL query document to be fed in to &quot;parse&quot; in GraphQL::Language::Parser, or a return value from that.</dd> 
<dt>$root_value</dt> 
<dd>A root value that can be used by field-resolvers. The default one needs a code-ref, a hash-ref or an object. <p>For instance:</p>  <pre>  my $schema = GraphQL::Schema-&gt;from_doc(&lt;&lt;'EOF');
  type Query { dateTimeNow: String, hi: String }
  EOF
  my $root_value = {
    dateTimeNow =&gt; sub { DateTime-&gt;now-&gt;ymd },
    hi =&gt; &quot;Bob&quot;,
  };
  my $data = execute($schema, &quot;{ dateTimeNow hi }&quot;, $root_value);
    </pre> <p>will return:</p>  <pre>    {
      data =&gt; {
        dateTimeNow =&gt; { ymd =&gt; '20190501' },
        hi =&gt; 'Bob',
      }
    }
    </pre> <p>Be aware that with the default field-resolver, when it calls a method, that method will get called with &quot;$args&quot; in GraphQL::Type::Library &quot;$context&quot; in GraphQL::Type::Library, &quot;$info&quot; in GraphQL::Type::Library. To override that to pass no parameters, this is suitable as a $field_resolver parameters:</p>  <pre>    sub {
      my ($root_value, $args, $context, $info) = @_;
      my $field_name = $info-&gt;{field_name};
      my $property = ref($root_value) eq 'HASH'
        ? $root_value-&gt;{$field_name}
        : $root_value;
      return $property-&gt;($args, $context, $info) if ref $property eq 'CODE';
      return $root_value-&gt;$field_name if ref $property; # no args
      $property;
    }
    </pre> </dd> 
<dt>$context_value</dt> 
<dd>A per-request scalar, that will be passed to field-resolvers.</dd> 
<dt>$variable_values</dt> 
<dd>A hash-ref, typically the decoded JSON object supplied by a client. E.g. for this query:  <pre>  query q($input: TestInputObject) {
    fieldWithObjectInput(input: $input)
  }
    </pre> <p>The $variable_values will need to be a JSON object with a key &quot;input&quot;, whose value will need to conform to the input type &quot;TestInputObject&quot;.</p> <p>The purpose of this is to avoid needing to hard-code input values in your query. This aids in, among other things, being able to whitelist individual queries as acceptable, non-abusive queries to your system; and being able to generate client-side code for client-side validation rather than including the full GraphQL system in client code.</p> </dd> 
<dt>$operation_name</dt> 
<dd>A string (or &quot;undef&quot;) that if given will be the name of one of the operations in the query.</dd> 
<dt>$field_resolver</dt> 
<dd>A code-ref to be used instead of the default field-resolver.</dd> 
<dt>$promise_code</dt> 
<dd>If you need to return a promise, supply a hash-ref matching &quot;PromiseCode&quot; in GraphQL::Type::Library.</dd>
</dl>
