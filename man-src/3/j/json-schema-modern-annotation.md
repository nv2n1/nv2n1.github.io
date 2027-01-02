---
title: "JSON::Schema::Modern::Annotation(3)"
name: "json-schema-modern-annotation"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-schema-modern-annotation/"
description: "JSON::Schema::Modern::Annotation – Contains a single annotation from a JSON Schema evaluation"
---

<p>JSON::Schema::Modern::Annotation – Contains a single annotation from a JSON Schema evaluation</p> <h2>VERSION</h2>
<p>version 0.642</p>
<p>I use a linearly-increasing version numbering scheme. No meaning should be presumed or inferred from the version being less than 1.0.</p> <h2>SYNOPSIS</h2>
<pre><code>  use JSON::Schema::Modern;
  my $js = JSON::Schema::Modern-&gt;new;
  my $result = $js-&gt;evaluate($data, $schema);
  my @annotations = $result-&gt;annotations;
  my $value = $annotations[0]-&gt;annotation;
  my $instance_location = $annotations[0]-&gt;instance_location;
  my $annotations_encoded = encode_json(\@annotations);</code></pre><h2>DESCRIPTION</h2>
<p>An instance of this class holds one annotation from evaluating a JSON Schema with JSON::Schema::Modern.</p> <h2>ATTRIBUTES</h2> <h3>keyword</h3>
<p>The keyword that produced the annotation.</p> <h3>instance_location</h3>
<p>The path in the instance where the annotation was produced; encoded as per the JSON Pointer specification (RFC 6901 &lt;https://datatracker.ietf.org/doc/html/rfc6901&gt;).</p> <h3>keyword_location</h3>
<p>The schema path taken during evaluation to arrive at the annotation; encoded as per the JSON Pointer specification (RFC 6901 &lt;https://datatracker.ietf.org/doc/html/rfc6901&gt;).</p> <h3>absolute_keyword_location</h3>
<p>The canonical URI or URI reference of the location in the schema where the error occurred; not defined, if there is no base URI for the schema and no $ref was followed. Note that this is not actually fragmentless URI in most cases, as the indicated error will occur at a path below the position where the most recent identifier had been declared in the schema. Further, if the schema never declared an absolute base URI (containing a scheme), this URI won't be absolute either.</p> <h3>unknown</h3>
<p>A boolean flag, indicating whether the keyword is a known vocabulary keyword or unknown.</p> <h3>annotation</h3>
<p>The actual annotation value (which may or may not be a string).</p> <h3>depth</h3>
<p>An integer which indicates how many subschemas deep this annotation was generated from. Can be used to construct a tree-like structure of annotations.</p> <h2>METHODS</h2> <h3>TO_JSON</h3>
<p>Returns a data structure suitable for serialization. Corresponds to one output unit as specified in &lt;https://json-schema.org/draft/2020-12/json-schema-core#section-12.3&gt; and &lt;https://json-schema.org/draft/2020-12/output/schema&gt;, except that &quot;instanceLocation&quot; and &quot;keywordLocation&quot; are JSON pointers, <b>not</b> URI fragments, even in draft2019-09. (See the &quot;strict_basic&quot; &quot;output_format&quot; in JSON::Schema::Modern, only available in that version, if the distinction is important to you.)</p> <h3>dump</h3>
<p>Returns a JSON string representing the error object, according to the specification &lt;https://json-schema.org/draft/2019-09/json-schema-core.html#rfc.section.10&gt;.</p> <h2>GIVING THANKS</h2>
<p>If you found this module to be useful, please show your appreciation by adding a +1 in MetaCPAN &lt;https://metacpan.org/dist/JSON-Schema-Modern&gt; and a star in GitHub &lt;https://github.com/karenetheridge/JSON-Schema-Modern&gt;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/karenetheridge/JSON-Schema-Modern/issues&gt;.</p>
<p>I am also usually active on irc, as 'ether' at &quot;irc.perl.org&quot; and &quot;irc.libera.chat&quot;.</p>
<p>You can also find me on the JSON Schema Slack server &lt;https://json-schema.slack.com&gt; and OpenAPI Slack server &lt;https://open-api.slack.com&gt;, which are also great resources for finding help.</p> <h2>AUTHOR</h2>
<p>Karen Etheridge &lt;ether@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2020 by Karen Etheridge.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>Some schema files have their own licence, in share/LICENSE.</p>
