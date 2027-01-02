---
title: "JSON::Schema::Modern::Vocabulary(3)"
name: "json-schema-modern-vocabulary"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-schema-modern-vocabulary/"
description: "JSON::Schema::Modern::Vocabulary – Base role for JSON Schema vocabulary classes"
---

<p>JSON::Schema::Modern::Vocabulary – Base role for JSON Schema vocabulary classes</p> <h2>VERSION</h2>
<p>version 0.642</p>
<p>I use a linearly-increasing version numbering scheme. No meaning should be presumed or inferred from the version being less than 1.0.</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Vocabulary::Awesome;
  use Moo;
  with 'JSON::Schema::Modern::Vocabulary';</code></pre><h2>DESCRIPTION</h2>
<p>This package is the role which all all vocabulary classes for JSON::Schema::Modern must compose, describing the basic structure expected of a vocabulary class and defining some basic methods which are useful for traversing or evaluating various keywords.</p>  <h2>METHODS</h2> <h3>vocabulary</h3>
<p>Returns the canonical URI(s) describing the vocabulary for each draft specification version, as described in JSON Schema Core Meta-specification, section 8.1.2 &lt;https://json-schema.org/draft/2020-12/json-schema-core.html#rfc.section.8.1.2&gt;. Must be implemented by the composing class.</p> <h3>evaluation_order</h3>
<p>Returns a positive integer, used as a sort key for determining the evaluation order of this vocabulary. If not overridden in a custom vocabulary class, its evaluation order will be after all built-in vocabularies. You probably don't need to define this.</p> <h3>keywords</h3>
<p>Returns the list of keywords defined by the vocabulary. Must be implemented by the composing class.</p> <h3>traverse</h3>
<p>Traverses a subschema. Callers are expected to establish a new $state scope.</p> <h3>traverse_subschema</h3>
<p>Recursively traverses the schema at the current keyword, as in the &quot;not&quot; keyword.</p> <h3>traverse_array_schemas</h3>
<p>Recursively traverses the list of subschemas at the current keyword, as in the &quot;allOf&quot; keyword.</p> <h3>traverse_object_schemas</h3>
<p>Recursively traverses the (subschema) values of the object at the current keyword, as in the $defs keyword.</p> <h3>traverse_property_schema</h3>
<p>Recursively traverses the subschema under one property of the object at the current keyword.</p> <h3>eval</h3>
<p>Evaluates a subschema. Callers are expected to establish a new $state scope.</p> <h3>eval_subschema_at_uri</h3>
<p>Resolves a URI to a subschema, then evaluates that subschema (essentially the $ref keyword).</p> <h2>GIVING THANKS</h2>
<p>If you found this module to be useful, please show your appreciation by adding a +1 in MetaCPAN &lt;https://metacpan.org/dist/JSON-Schema-Modern&gt; and a star in GitHub &lt;https://github.com/karenetheridge/JSON-Schema-Modern&gt;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/karenetheridge/JSON-Schema-Modern/issues&gt;.</p>
<p>I am also usually active on irc, as 'ether' at &quot;irc.perl.org&quot; and &quot;irc.libera.chat&quot;.</p>
<p>You can also find me on the JSON Schema Slack server &lt;https://json-schema.slack.com&gt; and OpenAPI Slack server &lt;https://open-api.slack.com&gt;, which are also great resources for finding help.</p> <h2>AUTHOR</h2>
<p>Karen Etheridge &lt;ether@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2020 by Karen Etheridge.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>Some schema files have their own licence, in share/LICENSE.</p>
