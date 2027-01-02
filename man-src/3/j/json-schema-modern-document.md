---
title: "JSON::Schema::Modern::Document(3)"
name: "json-schema-modern-document"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-schema-modern-document/"
description: "JSON::Schema::Modern::Document – One JSON Schema document"
---

<p>JSON::Schema::Modern::Document – One JSON Schema document</p> <h2>VERSION</h2>
<p>version 0.642</p>
<p>I use a linearly-increasing version numbering scheme. No meaning should be presumed or inferred from the version being less than 1.0.</p> <h2>SYNOPSIS</h2>
<pre><code>    use JSON::Schema::Modern::Document;
    my $document = JSON::Schema::Modern::Document-&gt;new(
      canonical_uri =&gt; 'https://example.com/v1/schema',
      schema =&gt; $schema,
    );
    my $foo_definition = $document-&gt;get('/$defs/foo');
    my %resource_index = $document-&gt;resource_index;
    my $metaschema_uri = $document-&gt;metaschema_uri;</code></pre><h2>DESCRIPTION</h2>
<p>This class represents one JSON Schema document, to be used by JSON::Schema::Modern.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>Unless otherwise noted, these are also available as read-only accessors.</p> <h3>schema</h3>
<p>The actual raw data representing the schema. Required.</p> <h3>canonical_uri</h3>
<p>As a constructor value, represents the initial URI by which the document should be known, or a base URI to use to determine that value. The URI found in the root schema's $id keyword is resolved against this URI to determine the final value, which is then stored in this accessor. As such, it can be considered the canonical URI for the document as a whole, from which subsequent $ref keywords are resolved.</p>
<p>The original passed-in value is saved in &quot;original_uri&quot;.</p> <h3>metaschema_uri</h3>
<p>Sets the metaschema that is used to describe the document (or more specifically, any JSON Schemas contained within the document), which determines the specification version and vocabularies used during evaluation. Does not override any $schema keyword actually present in the schema document, and normally you should use this keyword instead.</p> <h3>specification_version</h3>
<p>Only a constructor argument, not an accessor method.</p>
<p>Indicates which version of the JSON Schema specification is used during evaluation. This value is overridden by the value determined from the $schema keyword in the schema used in evaluation (when present), or defaults to the latest version (currently &quot;draft2020-12&quot;).</p>
<p>The use of the $schema keyword in your schema is <i>HIGHLY</i> encouraged to ensure continued correct operation of your schema. The current default value will not stay the same over time.</p>
<p>May be one of:</p>
<ul> <li>&quot;draft2020-12&quot; or &quot;2020-12&quot; &lt;https://json-schema.org/specification-links.html#2020-12&gt;, corresponding to metaschema &quot;https://json-schema.org/draft/2020-12/schema&quot;</li> <li>&quot;draft2019-09&quot; or &quot;2019-09&quot; &lt;https://json-schema.org/specification-links.html#2019-09-formerly-known-as-draft-8&gt;, corresponding to metaschema &quot;https://json-schema.org/draft/2019-09/schema&quot;</li> <li>&quot;draft7&quot; or 7 &lt;https://json-schema.org/specification-links.html#draft-7&gt;, corresponding to metaschema &quot;http://json-schema.org/draft-07/schema#&quot;</li> <li>&quot;draft6&quot; or 6 &lt;https://json-schema.org/specification-links.html#draft-6&gt;, corresponding to metaschema &quot;http://json-schema.org/draft-06/schema#&quot;</li> <li>&quot;draft4&quot; or 4 &lt;https://json-schema.org/specification-links.html#draft-4&gt;, corresponding to metaschema &quot;http://json-schema.org/draft-04/schema#&quot;</li>
</ul> <h3>evaluator</h3>
<p>A JSON::Schema::Modern object. Optional, unless custom metaschemas are used (see notes below under &quot;validate&quot;).</p>
<p>This argument is not preserved by the constructor, so it is not available as an accessor.</p> <h3>skip_ref_checks</h3>
<p>Only a constructor argument, not an accessor method.</p>
<p>When true, the normal checks for bad reference targets are skipped. This should only be used for large documents that are known to be valid, such as specification metaschemas.</p> <h2>METHODS</h2> <h3>errors</h3>
<p>Returns a list of JSON::Schema::Modern::Error objects that resulted when the schema document was originally parsed. (If a syntax error occurred, usually there will be just one error, as parse errors halt the parsing process.) Documents with errors cannot be used for evaluation.</p> <h3>original_uri</h3>
<p>Returns the original value of &quot;canonical_uri&quot; that was passed to the document constructor (which $id keywords within the document would have been resolved against, if they were not already absolute). Some subclasses may make use of this value for resolving URIs when matching HTTP requests at runtime.</p>
<p>This URI is <b>not</b> added to the document's resource index, so if you want the document to be addressable at this location you must add it to the evaluator yourself with the two-argument form of &quot;add_document&quot; in JSON::Schema::Modern.</p>
<p>Read-only.</p> <h3>resource_index</h3>
<p>An index of URIs to subschemas (JSON pointer to reach the location, and the canonical URI of that location) for all identifiable subschemas found in the document. An entry for URI '' is added only when no other suitable identifier can be found for the root schema.</p>
<p>This attribute should only be used by JSON::Schema::Modern and not intended for use externally (you should use the public accessors in JSON::Schema::Modern instead).</p>
<p>When called as a method, returns the flattened list of tuples (path, uri). You can also use &quot;resource_pairs&quot; which returns a list of tuples as arrayrefs.</p> <h3>contains</h3>
<p>Check if &quot;schema&quot; contains a value that can be identified with the given JSON Pointer. See &quot;contains&quot; in Mojo::JSON::Pointer.</p> <h3>get</h3>
<p>Extract value from &quot;schema&quot; identified by the given JSON Pointer. See &quot;get&quot; in Mojo::JSON::Pointer.</p> <h3>validate</h3>
<pre>  $result = JSON::Schema::Modern::Document-&gt;validate(&lt;normal constructor arguments&gt;);
</pre>
<p>Constructs the document object, and then performs a further sanity check by evaluating the document against its metaschema. (See &quot;evaluate&quot; in JSON::Schema::Modern.) This is preferred to simply attempting to add the document to the evaluator with &quot;add_schema&quot; in JSON::Schema::Modern in cases where the document's sanity is not known, as that method will die if errors are encountered.</p>
<p>As with calling &quot;new&quot;, if the document's metaschema is one of the core bundled metaschemas (see &quot;BUNDLED META-SCHEMAS&quot; in JSON::Schema::Modern), the $evaluator argument is optional, as these metaschemas are available to all evaluator instances; otherwise (you are using a custom metaschema), you must provide the same evaluator instance as would be used to construct the document object.</p>
<p>Returns a JSON::Schema::Modern::Result object containing the final result.</p>
<p>See also &quot;validate_schema&quot; in JSON::Schema::Modern, which is nearly equivalent but only works for JSON Schemas, not any potential subclass of JSON::Schema::Modern::Document.</p> <h3>TO_JSON</h3>
<p>Returns a data structure suitable for serialization. See &quot;schema&quot;.</p> <h2>SUBCLASSING</h2>
<p>This class can be subclassed to describe documents of other types, which follow the same basic model (has a document-level identifier and may contain internal referenceable identifiers). The overall document itself may not be a JSON Schema, but it may contain JSON Schemas internally. Referenceable entities may or may not be JSON Schemas. As long as the &quot;traverse&quot; method is implemented and the $state object is respected, any other functionality may be contained by this subclass. The &quot;traverse&quot; method is responsible for finding any identifiers within the document, setting &quot;canonical_uri&quot; and &quot;metaschema_uri&quot;, and finding any $refabble entities within the document.</p>
<p>To date, there is one subclass of JSON::Schema::Modern::Document: JSON::Schema::Modern::Document::OpenAPI, which contains entities of type &quot;schema&quot; as well as others (e.g. &quot;request-body&quot;, &quot;response&quot;, &quot;path-item&quot;, etc). An object of this class represents one OpenAPI document, used by OpenAPI::Modern to specify application APIs.</p> <h2>SEE ALSO</h2>
<ul> <li>JSON::Schema::Modern</li> <li>Mojo::JSON::Pointer</li>
</ul> <h2>GIVING THANKS</h2>
<p>If you found this module to be useful, please show your appreciation by adding a +1 in MetaCPAN &lt;https://metacpan.org/dist/JSON-Schema-Modern&gt; and a star in GitHub &lt;https://github.com/karenetheridge/JSON-Schema-Modern&gt;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/karenetheridge/JSON-Schema-Modern/issues&gt;.</p>
<p>I am also usually active on irc, as 'ether' at &quot;irc.perl.org&quot; and &quot;irc.libera.chat&quot;.</p>
<p>You can also find me on the JSON Schema Slack server &lt;https://json-schema.slack.com&gt; and OpenAPI Slack server &lt;https://open-api.slack.com&gt;, which are also great resources for finding help.</p> <h2>AUTHOR</h2>
<p>Karen Etheridge &lt;ether@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2020 by Karen Etheridge.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>Some schema files have their own licence, in share/LICENSE.</p>
