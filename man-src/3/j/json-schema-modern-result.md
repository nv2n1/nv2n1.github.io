---
title: "JSON::Schema::Modern::Result(3)"
name: "json-schema-modern-result"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-schema-modern-result/"
description: "JSON::Schema::Modern::Result – Contains the result of a JSON Schema evaluation"
---

<p>JSON::Schema::Modern::Result – Contains the result of a JSON Schema evaluation</p> <h2>VERSION</h2>
<p>version 0.642</p>
<p>I use a linearly-increasing version numbering scheme. No meaning should be presumed or inferred from the version being less than 1.0.</p> <h2>SYNOPSIS</h2>
<pre><code>  use JSON::Schema::Modern;
  my $js = JSON::Schema::Modern-&gt;new;
  my $result = $js-&gt;evaluate($data, $schema);
  my @errors = $result-&gt;errors;
  my $result_data_encoded = encode_json($result); # calls TO_JSON
  # use in numeric and boolean context
  say sprintf('got %d %ss', $result, ($result-&gt;valid ? 'annotation' : 'error'));
  # use in string context
  say 'full results: ', $result;
  # combine two results into one:
  my $overall_result = $result1 &amp; $result2;</code></pre><h2>DESCRIPTION</h2>
<p>This object holds the complete results of evaluating a data payload against a JSON Schema using JSON::Schema::Modern.</p> <h2>OVERLOADS</h2>
<p>The object contains a string overload, which evaluates to a potentially multi-line string summarizing the errors within (if any); this is intended to be used as a user-oriented error message that references data locations, but not schema locations.</p>
<p>The object also contains a <i>bitwise AND</i> overload (&quot;&amp;&quot;), for combining two results into one (the result is valid iff both inputs are valid; annotations and errors from the second argument are appended to those of the first in a new Result object).</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>Unless otherwise noted, these are also available as read-only accessors.</p> <h3>valid</h3>
<p>A boolean. Indicates whether validation was successful or failed.</p>
<p>Optional, as it can be calculated from the presence of &quot;errors&quot; or &quot;annotations&quot;.</p> <h3>errors</h3>
<p>An array of JSON::Schema::Modern::Error objects.</p> <h3>annotations</h3>
<p>An array of JSON::Schema::Modern::Annotation objects.</p> <h3>output_format</h3>
<p>Also available as a read/write accessor.</p>
<p>One of: &quot;flag&quot;, &quot;basic&quot;, &quot;strict_basic&quot;, &quot;terse&quot;, &quot;data_only&quot;. Defaults to &quot;basic&quot;.</p>
<ul> <li>&quot;flag&quot; returns just the result of the evaluation: either &quot;{&quot;valid&quot;: true}&quot; or &quot;{&quot;valid&quot;: false}&quot;.</li> <li>&quot;basic&quot; adds the list of &quot;errors&quot; or &quot;annotations&quot; to the boolean evaluation result. &quot;instance_location&quot; and &quot;keyword_location&quot; are always included, as JSON pointers, describing the path to the evaluation location; &quot;absolute_keyword_location&quot; is added (as a resolved URI) whenever it is known and different from &quot;keyword_location&quot;.</li> <li>&quot;strict_basic&quot; is like &quot;basic&quot; but follows the draft-2019-09 specification precisely, including replicating an error fixed in the next draft, in that &quot;instance_location&quot; and &quot;keyword_location&quot; values are provided as fragment-only URI references rather than JSON pointers.</li> <li>&quot;terse&quot; is not described in any specification; it is like &quot;basic&quot;, but omits some redundant errors (for example the one for the &quot;allOf&quot; keyword that is added when any of the subschemas under &quot;allOf&quot; failed evaluation).</li> <li>&quot;data_only&quot; returns a string, not a data structure: it contains a list of errors identified only by their &quot;instance_location&quot; and error message (or &quot;keyword_location&quot;, when the error occurred while loading the schema itself). This format is suitable for generating errors when the schema is not published, or for describing errors with the schema itself. This is not an official specification format and may change slightly over time, as it is tested in production environments.</li>
</ul> <h3>formatted_annotations</h3>
<p>A boolean flag indicating whether &quot;format&quot; should include annotations in the output. Defaults to true.</p> <h3>exception</h3>
<p>Indicates that evaluation stopped due to a severe error.</p> <h3>recommended_response</h3>
<p>A tuple, consisting of &quot;[ integer, string ]&quot;, indicating the recommended HTTP response code and string to use for this result (if validating an HTTP request). This could exist for things like a failed authentication check in OpenAPI validation, in which case it would contain &quot;[ 401, 'Unauthorized' ]&quot;.</p>
<p>Only populated when there are errors; when not explicitly set by an evaluator, defaults to &quot;[ 500, 'Internal Server Error' ]&quot; if any errors indicate an exception, and &quot;[ 400, &lt;first error string&gt; ]&quot; otherwise. The exact error string is hidden in the case of 500 errors because you should not leak internal issues with your application, but you may also wish to obfuscate normal validation errors, in which case you should check for 400 and change the string to 'Bad Request'.</p>
<p>Also available as a read/write accessor.</p> <h3>defaults</h3>
<p>A hashref, mapping json pointer locations in the instance data to the default value assigned to the property at this location, taken from &quot;default&quot; keywords in the schema under &quot;properties&quot; and &quot;patternProperties&quot; keywords (requires the &quot;defaults&quot; in JSON::Schema::Modern configuration to be enabled). This data will also be included in the &quot;basic&quot; output format when it is defined.</p> <h3>data</h3>
<p>Contains a cloned copy of the instance data that was evaluated; includes decoded values from &quot;contentEncoding&quot; and &quot;contentMediaType&quot; keywords, and is also populated with defaults if &quot;defaults&quot; is set (via &quot;with_defaults&quot; in JSON::Schema::Modern).</p>
<p>In results coming from OpenAPI::Modern, this value may contain deserialized data from various parts of the HTTP message, such as path and query parameters, header values, and the deserialized message body. Refer to that documentation for more details.</p> <h2>METHODS</h2> <h3>format</h3>
<p>Returns a data structure suitable for serialization; requires one argument specifying the output format to use, which corresponds to the formats documented in &lt;https://json-schema.org/draft/2019-09/json-schema-core.html#rfc.section.10.4&gt;. The only supported formats at this time are &quot;flag&quot;, &quot;basic&quot;, &quot;strict_basic&quot;, and &quot;terse&quot;.</p> <h3>TO_JSON</h3>
<p>Calls &quot;format&quot; with the style configured in &quot;output_format&quot;.</p> <h3>count</h3>
<p>Returns the number of annotations when the result is true, or the number of errors when the result is false.</p> <h3>combine</h3>
<p>When provided with another result object, returns a new object with the combination of all results. See &quot;&amp;&quot; at &quot;OVERLOADS&quot;.</p> <h3>dump</h3>
<p>Returns a JSON string representing the result object, using the requested &quot;format&quot;, according to the draft2019-09 specification &lt;https://json-schema.org/draft/2019-09/json-schema-core.html#rfc.section.10&gt; and the draft2020-12 specification &lt;https://json-schema.org/draft/2020-12/json-schema-core#section-12&gt;.</p> <h2>SERIALIZATION</h2>
<p>Results (and their contained errors and annotations) can be serialized in a number of ways.</p>
<p>Results have defined &quot;output_format&quot;s, which can be generated as nested unblessed hashes/arrays and are suitable for serializing using a JSON encoder for use in another application. A JSON string of the result can be obtained directly using &quot;dump&quot;.</p>
<p>If it is preferable to omit direct references to the schema (for example in an application where the schema is not published), but still convey some semantic information about the nature of the errors, stringify the object directly. This also means that result objects can be thrown as exceptions, or embedded in error messages.</p>
<p>If you are embedding the full result inside another data structure, perhaps to be serialized to JSON (or another format) later on, use &quot;TO_JSON&quot; or &quot;format&quot;.</p> <h2>GIVING THANKS</h2>
<p>If you found this module to be useful, please show your appreciation by adding a +1 in MetaCPAN &lt;https://metacpan.org/dist/JSON-Schema-Modern&gt; and a star in GitHub &lt;https://github.com/karenetheridge/JSON-Schema-Modern&gt;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/karenetheridge/JSON-Schema-Modern/issues&gt;.</p>
<p>I am also usually active on irc, as 'ether' at &quot;irc.perl.org&quot; and &quot;irc.libera.chat&quot;.</p>
<p>You can also find me on the JSON Schema Slack server &lt;https://json-schema.slack.com&gt; and OpenAPI Slack server &lt;https://open-api.slack.com&gt;, which are also great resources for finding help.</p> <h2>AUTHOR</h2>
<p>Karen Etheridge &lt;ether@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2020 by Karen Etheridge.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>Some schema files have their own licence, in share/LICENSE.</p>
