---
title: "JSON::Schema::Modern::Error(3)"
name: "json-schema-modern-error"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-schema-modern-error/"
description: "JSON::Schema::Modern::Error – Contains a single error from a JSON Schema evaluation"
---

<p>JSON::Schema::Modern::Error – Contains a single error from a JSON Schema evaluation</p> <h2>VERSION</h2>
<p>version 0.642</p>
<p>I use a linearly-increasing version numbering scheme. No meaning should be presumed or inferred from the version being less than 1.0.</p> <h2>SYNOPSIS</h2>
<pre><code>  use JSON::Schema::Modern;
  my $js = JSON::Schema::Modern-&gt;new;
  my $result = $js-&gt;evaluate($data, $schema);
  my @errors = $result-&gt;errors;
  my $message = $errors[0]-&gt;error;
  my $instance_location = $errors[0]-&gt;instance_location;
  my $errors_encoded = encode_json(\@errors);</code></pre><h2>DESCRIPTION</h2>
<p>An instance of this class holds one error from evaluating a JSON Schema with JSON::Schema::Modern.</p> <h2>ATTRIBUTES</h2> <h3>keyword</h3>
<p>The keyword that produced the error; might be &quot;undef&quot;.</p> <h3>instance_location</h3>
<p>The path in the instance where the error occurred; encoded as per the JSON Pointer specification (RFC 6901 &lt;https://datatracker.ietf.org/doc/html/rfc6901&gt;).</p> <h3>keyword_location</h3>
<p>The schema path taken during evaluation to arrive at the error; encoded as per the JSON Pointer specification (RFC 6901 &lt;https://datatracker.ietf.org/doc/html/rfc6901&gt;).</p> <h3>absolute_keyword_location</h3>
<p>The canonical URI or URI reference of the location in the schema where the error occurred; not defined, if there is no base URI for the schema and no $ref was followed. Note that this is not a fragmentless URI in most cases, as the indicated error will occur at a path below the position where the most recent identifier had been declared in the schema. Further, if the schema never declared an absolute base URI (containing a scheme), this URI won't be absolute either.</p> <h3>error</h3>
<p>The actual error string.</p> <h3>exception</h3>
<p>Indicates the error's severity is sufficient to stop evaluation.</p> <h3>recommended_response</h3>
<p>A tuple, consisting of &quot;[ integer, string ]&quot;, indicating the recommended HTTP response code and string to use for this error (if validating an HTTP request). This could exist for things like a failed authentication check in OpenAPI validation, in which case it would contain &quot;[ 401, 'Unauthorized' ]&quot;.</p>
<p>The string can be omitted at construction time, in which case it will be populated from the standard list of error strings corresponding to HTTP response codes (see RFC9110 §15).</p> <h3>depth</h3>
<p>An integer which indicates how many subschemas deep this error was generated from. Can be used to construct a tree-like structure of errors.</p> <h2>METHODS</h2> <h3>TO_JSON</h3>
<p>Returns a data structure suitable for serialization. Corresponds to one output unit as specified in &lt;https://json-schema.org/draft/2020-12/json-schema-core#section-12.3&gt; and &lt;https://json-schema.org/draft/2020-12/output/schema&gt;, except that &quot;instanceLocation&quot; and &quot;keywordLocation&quot; are JSON pointers, <b>not</b> URI fragments, even in draft2019-09. (See the &quot;strict_basic&quot; &quot;output_format&quot; in JSON::Schema::Modern, only available in that version, if the distinction is important to you.)</p> <h3>dump</h3>
<p>Returns a JSON string representing the error object, according to the specification &lt;https://json-schema.org/draft/2019-09/json-schema-core.html#rfc.section.10&gt;.</p> <h3>clone</h3>
<pre>  my $new_error = $error-&gt;clone(instance_location =&gt; '/new/location');
</pre>
<p>Creates a clone of an existing error object, with some optional modifications to existing properties.</p> <h2>GIVING THANKS</h2>
<p>If you found this module to be useful, please show your appreciation by adding a +1 in MetaCPAN &lt;https://metacpan.org/dist/JSON-Schema-Modern&gt; and a star in GitHub &lt;https://github.com/karenetheridge/JSON-Schema-Modern&gt;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/karenetheridge/JSON-Schema-Modern/issues&gt;.</p>
<p>I am also usually active on irc, as 'ether' at &quot;irc.perl.org&quot; and &quot;irc.libera.chat&quot;.</p>
<p>You can also find me on the JSON Schema Slack server &lt;https://json-schema.slack.com&gt; and OpenAPI Slack server &lt;https://open-api.slack.com&gt;, which are also great resources for finding help.</p> <h2>AUTHOR</h2>
<p>Karen Etheridge &lt;ether@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2020 by Karen Etheridge.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>Some schema files have their own licence, in share/LICENSE.</p>
