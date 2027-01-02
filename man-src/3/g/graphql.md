---
title: "GraphQL(3)"
name: "graphql"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql/"
description: "GraphQL – Perl implementation of GraphQL"
---

<p>GraphQL – Perl implementation of GraphQL</p> <h2>SYNOPSIS</h2>
<pre><code>  use GraphQL::Schema;
  use GraphQL::Type::Object;
  use GraphQL::Type::Scalar qw($String);
  use GraphQL::Execution qw(execute);
  my $schema = GraphQL::Schema-&gt;from_doc(&lt;&lt;'EOF');
  type Query {
    helloWorld: String
  }
  EOF
  post '/graphql' =&gt; sub {
    send_as JSON =&gt; execute(
      $schema,
      body_parameters-&gt;{query},
      { helloWorld =&gt; 'Hello world!' },
      undef,
      body_parameters-&gt;{variables},
      body_parameters-&gt;{operationName},
      undef,
    );
  };</code></pre><p>The above is from the sample Dancer 2 applet &lt;https://github.com/graphql-perl/sample-dancer2&gt;.</p><h2>DESCRIPTION</h2>
<p>This module is a port of the GraphQL reference implementation, graphql-js &lt;https://github.com/graphql-js/graphql-js&gt;, to Perl 5.</p>
<p>It now supports Promises, allowing asynchronous operation. See Mojolicious::Plugin::GraphQL for an example of how to take advantage of this.</p>
<p>As of 0.39, supports GraphQL subscriptions.</p>
<p>See GraphQL::Type for description of how to create GraphQL types.</p> <h3>Introduction to GraphQL</h3>
<p>GraphQL is a technology that lets clients talk to APIs via a single endpoint, which acts as a single &quot;source of the truth&quot;. This means clients do not need to seek the whole picture from several APIs. Additionally, it makes this efficient in network traffic, time, and programming effort:</p>
<dl> 
<dt>Network traffic</dt> 
<dd>The request asks for exactly what it wants, which it gets, and no more. No wasted traffic.</dd> 
<dt>Time</dt> 
<dd>It gets all the things it needs in one go, including any connected resources, so it does not need to make several requests to fill its information requirement.</dd> 
<dt>Programming effort</dt> 
<dd>With &quot;fragments&quot; that can be attached to user-interface components, keeping track of what information a whole page needs to request can be automated. See Relay &lt;https://facebook.github.io/relay/&gt; or Apollo &lt;http://dev.apollodata.com/&gt; for more on this.</dd>
</dl> <h3>Basic concepts</h3>
<p>GraphQL implements a system featuring a schema, which features various classes of types, some of which are objects. Special objects provide the roots of queries (mandatory), and mutations and subscriptions (both optional).</p>
<p>Objects have fields, each of which can be specified to take arguments, and which have a return type. These are effectively the properties and/or methods on the type. If they return an object, then a query can specify subfields of that object, and so on - as alluded to in the &quot;time-saving&quot; point above.</p>
<p>For more, see the JavaScript tutorial in &quot;SEE ALSO&quot;.</p> <h3>Hooking your system up to GraphQL</h3>
<p>You will need to decide how to model your system in GraphQL terms. This will involve deciding on what output object types you have, what fields they have, and what arguments and return-types those fields have.</p>
<p>Additionally, you will need to design mutations if you want to be able to update/create/delete data. This requires some thought for return types, to ensure you can get all the information you need to proceed to avoid extra round-trips.</p>
<p>The easiest way to achieve these things is to make a GraphQL::Plugin::Convert subclass, to encapsulate the specifics of your system. See the documentation for further information.</p>
<p>Finally, you should consider whether you need &quot;subscriptions&quot;. These are designed to hook into WebSockets. Apollo has a JavaScript module &lt;https://github.com/apollographql/graphql-subscriptions&gt; for this.</p>
<p>Specifying types and fields is straightforward. See the document for how to make resolvers.</p> <h2>DEBUGGING</h2>
<p>To debug, set environment variable &quot;GRAPHQL_DEBUG&quot; to a true value.</p> <h2>EXPORT</h2>
<p>None yet.</p> <h2>SEE ALSO</h2>
<p>SQL::Translator::Producer::GraphQL - produce GraphQL schemas from a DBIx::Class::Schema (or in fact any SQL database)</p>
<p>GraphQL::Plugin::Convert::DBIC - produce working GraphQL schema from a DBIx::Class::Schema</p>
<p>GraphQL::Plugin::Convert::OpenAPI - produce working GraphQL schema from an OpenAPI specification</p>
<p>Sample Mojolicious OpenAPI to GraphQL applet &lt;https://github.com/graphql-perl/sample-mojolicious-openapi&gt;</p>
<p>Sample Dancer 2 applet &lt;https://github.com/graphql-perl/sample-dancer2&gt;</p>
<p>Sample Mojolicious applet &lt;https://github.com/graphql-perl/sample-mojolicious&gt;</p>
<p>Dancer2::Plugin::GraphQL</p>
<p>Mojolicious::Plugin::GraphQL</p>
<p>&lt;http://facebook.github.io/graphql/&gt; - GraphQL specification</p>
<p>&lt;http://graphql.org/graphql-js/&gt; - Tutorial on the JavaScript version, highly recommended. Translation to graphql-perl &lt;http://blogs.perl.org/users/ed_j/2017/10/graphql-perl---graphql-js-tutorial-translation-to-graphql-perl-and-mojoliciousplugingraphql.html&gt;.</p> <h2>AUTHOR</h2>
<p>Ed J, &quot;&lt;etj at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on &lt;https://github.com/graphql-perl/graphql-perl/issues&gt;.</p>
<p>Or, if you prefer email and/or RT: to &quot;bug-graphql at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=GraphQL&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>The creation of this work has been sponsored by Perl Careers: &lt;https://perl.careers/&gt;.</p>
<p>Artur Khabibullin &quot;&lt;rtkh at cpan.org&gt;&quot; contributed valuable ports of the JavaScript tests.</p>
<p>The creation of the subscriptions functionality in this work has been sponsored by Sanctus.app: &lt;https://sanctus.app&gt;.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2017 Ed J.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the the Artistic License (2.0). You may obtain a copy of the full license at:</p>
<p>&lt;http://www.perlfoundation.org/artistic_license_2_0&gt;</p>
