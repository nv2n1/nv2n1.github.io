---
title: "JSON::Schema::Modern(3)"
name: "json-schema-modern"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-schema-modern/"
description: "JSON::Schema::Modern – Validate data against a schema using a JSON Schema"
---

<p>JSON::Schema::Modern – Validate data against a schema using a JSON Schema</p> <h2>VERSION</h2>
<p>version 0.642</p>
<p>I use a linearly-increasing version numbering scheme. No meaning should be presumed or inferred from the version being less than 1.0.</p> <h2>SYNOPSIS</h2>
<pre><code>  use JSON::Schema::Modern;
  $js = JSON::Schema::Modern-&gt;new(
    specification_version =&gt; 'draft2020-12',
    output_format =&gt; 'flag',
    ... # other options
  );
  $result = $js-&gt;evaluate($instance_data, $schema_data);</code></pre><h2>DESCRIPTION</h2>
<p>This module is a fully-compliant JSON Schema &lt;https://json-schema.org/&gt; evaluator and validator, targeting the currently-latest Draft 2020-12 &lt;https://json-schema.org/specification-links.html#2020-12&gt; version of the specification.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>Unless otherwise noted, these are also available as read-only accessors.</p> <h3>specification_version</h3>
<p>Indicates which version of the JSON Schema specification is used during evaluation. This value is overridden by the value determined from the $schema keyword in the schema used in evaluation (when present), or defaults to the latest version (currently &quot;draft2020-12&quot;).</p>
<p>The use of the $schema keyword in your schema is <i>HIGHLY</i> encouraged to ensure continued correct operation of your schema. The current default value will not stay the same over time.</p>
<p>May be one of:</p>
<ul> <li>&quot;draft2020-12&quot; or &quot;2020-12&quot; &lt;https://json-schema.org/specification-links.html#2020-12&gt;, corresponding to metaschema &quot;https://json-schema.org/draft/2020-12/schema&quot;</li> <li>&quot;draft2019-09&quot; or &quot;2019-09&quot; &lt;https://json-schema.org/specification-links.html#2019-09-formerly-known-as-draft-8&gt;, corresponding to metaschema &quot;https://json-schema.org/draft/2019-09/schema&quot;</li> <li>&quot;draft7&quot; or 7 &lt;https://json-schema.org/specification-links.html#draft-7&gt;, corresponding to metaschema &quot;http://json-schema.org/draft-07/schema#&quot;</li> <li>&quot;draft6&quot; or 6 &lt;https://json-schema.org/specification-links.html#draft-6&gt;, corresponding to metaschema &quot;http://json-schema.org/draft-06/schema#&quot;</li> <li>&quot;draft4&quot; or 4 &lt;https://json-schema.org/specification-links.html#draft-4&gt;, corresponding to metaschema &quot;http://json-schema.org/draft-04/schema#&quot;</li>
</ul> <h3>output_format</h3>
<p>One of: &quot;flag&quot;, &quot;basic&quot;, &quot;strict_basic&quot;, &quot;terse&quot;. Defaults to &quot;basic&quot;. &quot;strict_basic&quot; can only be used with &quot;specification_version = draft2019-09&quot;. Passed to &quot;output_format&quot; in JSON::Schema::Modern::Result.</p> <h3>short_circuit</h3>
<p>When true, evaluation will return early in any execution path as soon as the outcome can be determined, rather than continuing to find all errors or annotations. This option is safe to use in all circumstances, even in the presence of &quot;unevaluatedItems&quot; and &quot;unevaluatedProperties&quot; keywords: the validation result will not change; only some errors will be omitted from the result.</p>
<p>Defaults to true when &quot;output_format&quot; is &quot;flag&quot;, and false otherwise.</p> <h3>max_depth</h3>
<p>The maximum number of levels deep a schema evaluation may go before evaluation is halted. This is to protect against accidental infinite recursion, such as from two subschemas that each reference each other, or badly-written schemas that could be optimized. Defaults to 50.</p> <h3>validate_formats</h3>
<p>When true, the &quot;format&quot; keyword will be treated as an assertion, not merely an annotation. Defaults to true when specification_version is draft4, draft6 or draft7, and false for all other versions, but this may change in the future.</p>
<p>Note that the use of a format that does not have a defined handler will <b>not</b> be interpreted as an error in this mode; instead, the undefined format will simply be ignored. If you instead want this to be treated as an evaluation error, you must define a custom schema dialect that uses the format-assertion vocabulary (available in specification version &quot;draft2020-12&quot;) and reference it in your schema with the $schema keyword.</p> <h3>format_validations</h3>
<p>An optional hashref that allows overriding the validation method for formats, or adding new ones. Overrides to existing formats (see &quot;Format Validation&quot;) must be specified in the form of &quot;{ $format_name =&gt; $format_sub }&quot;, where the format sub is a subref that takes one argument and returns a boolean result. New formats must be specified in the form of &quot;{ $format_name =&gt; { type =&gt; $type, sub =&gt; $format_sub } }&quot;, where the type indicates which of the data model types (null, object, array, boolean, string, or number) the instance value must be for the format validation to be considered.</p>
<p>Not available as an accessor; see &quot;add_format_validation&quot;.</p> <h3>validate_content_schemas</h3>
<p>When true, the &quot;contentMediaType&quot; and &quot;contentSchema&quot; keywords are not treated as pure annotations: &quot;contentEncoding&quot; (when present) is used to decode the applied data payload and then &quot;contentMediaType&quot; will be used as the media-type for decoding to produce the data payload which is then applied to the schema in &quot;contentSchema&quot; for validation. (Note that treating these keywords as anything beyond simple annotations is contrary to the specification, therefore this option defaults to false.) The decoded data is also reflected in &quot;data&quot; in JSON::Schema::Modern::Result.</p>
<p>See &quot;add_media_type&quot; and &quot;add_encoding&quot; for adding additional type support.</p>
<p>Technically only draft4, draft6 and draft7 allow this and drafts 2019-09 and 2020-12 prohibit ever returning the subschema evaluation results together with their parent schema's results, so shhh. I'm trying to get this fixed for the next draft.</p> <h3>collect_annotations</h3>
<p>When true, annotations are collected from keywords that produce them, when validation succeeds. These annotations are available in the returned result (see JSON::Schema::Modern::Result). Not operational when &quot;specification_version&quot; is &quot;draft4&quot;, &quot;draft6&quot; or &quot;draft7&quot;.</p>
<p>Defaults to false.</p> <h3>scalarref_booleans</h3>
<p>When true, any value that is expected to be a boolean <b>in the instance data</b> may also be provided as the scalar references &quot;\0&quot; or &quot;\1&quot; (which are serialized as booleans by JSON backends).</p>
<p>Defaults to false.</p> <h3>stringy_numbers</h3>
<p>When true, any value that is expected to be a number or integer <b>in the instance data</b> may also be expressed as a string. This applies only to the following keywords:</p>
<ul> <li>&quot;type&quot; (where both &quot;string&quot; and &quot;number&quot; (and possibly &quot;integer&quot;) are considered valid)</li> <li>&quot;const&quot; and &quot;enum&quot; (where the string &quot;1&quot; will match with &quot;&quot;const&quot;: 1&quot;)</li> <li>&quot;uniqueItems&quot; (where strings and numbers are compared numerically to each other, if either or both are numeric)</li> <li>&quot;multipleOf&quot;</li> <li>&quot;maximum&quot;</li> <li>&quot;exclusiveMaximum&quot;</li> <li>&quot;minimum&quot;</li> <li>&quot;exclusiveMinimum&quot;</li> <li>&quot;format&quot; (for formats defined to validate numbers)</li>
</ul>
<p>This allows you to write a schema like this (which validates a string representing an integer):</p>

<pre>  type: string
  pattern: ^[0-9]$
  multipleOf: 4
  minimum: 16
  maximum: 256
</pre>
<p>Such keywords are only applied if the value looks like a number, and do not generate a failure otherwise. Values are determined to be numbers via &quot;looks_like_number&quot; in perlapi. This option is only intended to be used for evaluating data from sources that can only be strings, such as the extracted value of an HTTP header or query parameter, or a value from an XML document. In the OpenAPI context, it is preferable to use an explicit &quot;type&quot; keyword in the schema to indicate the value should be deserialized as a number).</p>
<p>Defaults to false.</p> <h3>strict</h3>
<p>When true, unrecognized keywords are disallowed in schemas (they will cause an immediate abort in &quot;traverse&quot; or &quot;evaluate&quot;), with the exception of keywords starting with &quot;x-&quot;. Note that this option is expected to become the default behaviour in future versions of JSON Schema.</p>
<p>Defaults to false.</p> <h3>with_defaults</h3>
<p>When true, for any property name referenced by a &quot;properties&quot; keyword, or array item referenced by a &quot;prefixItems&quot; keyword (or the array form of &quot;items&quot; in earlier specification versions), that does not exist in the object currently being evaluated, will result in an entry being added to the &quot;defaults&quot; property in the result object (see &quot;defaults&quot; in JSON::Schema::Modern::Result), indicating that the application may wish to add this default value to their instance data.</p>
<p>Defaults data accumulated in subschemas that are subsequently determined to be invalid are discarded, with the final results from all subschemas accumulated together in one hash. No attempt is made to resolve conflicting entries (last one wins).</p>
<p>For example, this data instance:</p>

<pre>  {
    &quot;my_object&quot;: {
      &quot;alpha&quot;: 1,
      &quot;gamma&quot;: 3
    },
    &quot;my_array&quot;: [
      &quot;yellow&quot;
    ]
  }
</pre>
<p>evaluated against this schema:</p>

<pre>  type: object
  properties:
    my_object:
      type: object
      properties:
        alpha:
          type: integer
          default: 10
        beta:
          type: integer
          default: 10
        gamma:
          type: integer
          default: 10
    my_array:
      type: array
      prefixItems:
        - type: string
          default: red
        - type: string
          default: green
</pre>
<p>will result in an &quot;defaults&quot; entry of:</p>

<pre>  {
    '/my_object/beta' =&gt; 10,
    '/my_array/1' =&gt; 'green'
  }
</pre>
<p>This data can be manipulated with &quot;jsonp_set&quot; in JSON::Schema::Modern::Utilities; it is also available already populated into the instance data via &quot;data&quot; in JSON::Schema::Modern::Result.</p> <h2>METHODS</h2> <h3>evaluate_json_string</h3>
<pre>  $result = $js-&gt;evaluate_json_string($data_as_json_string, $schema);
  $result = $js-&gt;evaluate_json_string($data_as_json_string, $schema, { collect_annotations =&gt; 1 });
</pre>
<p>Evaluates the provided instance data against the known schema document.</p>
<p>The data is in the form of a JSON-encoded string (in accordance with RFC8259 &lt;https://datatracker.ietf.org/doc/html/rfc8259&gt;). <b>The string is expected to be UTF-8 encoded.</b></p>
<p>The schema must be in one of these forms:</p>
<ul> <li>a Perl data structure, such as what is returned from a JSON decode operation,</li> <li>or a URI string indicating the identity of such a schema.</li>
</ul>
<p>Optionally, a hashref can be passed as a third parameter which allows changing the values of the &quot;short_circuit&quot;, &quot;collect_annotations&quot;, &quot;scalarref_booleans&quot;, &quot;stringy_numbers&quot;, &quot;strict&quot;, &quot;with_defaults&quot;, &quot;validate_formats&quot;, and/or &quot;validate_content_schemas&quot; settings for just this evaluation call.</p>
<p>You can also pass use these keys to alter behaviour (these are generally only used by custom validation applications that contain embedded JSON Schemas):</p>
<ul> <li>&quot;data_path&quot;: adjusts the effective path of the data instance as of the start of evaluation</li> <li>&quot;traversed_keyword_path&quot;: adjusts the accumulated path as of the start of evaluation (or last $id or $ref)</li> <li>&quot;initial_schema_uri&quot;: adjusts the recorded absolute keyword location of the start of evaluation</li>
</ul>
<p>The return value is a JSON::Schema::Modern::Result object.</p> <h3>evaluate</h3>
<pre>  $result = $js-&gt;evaluate($instance_data, $schema);
  $result = $js-&gt;evaluate($instance_data, $schema, { short_circuit =&gt; 0 });
</pre>
<p>Evaluates the provided instance data against the known schema document.</p>
<p>The data is in the form of an unblessed nested Perl data structure representing any type that JSON allows: null, boolean, string, number, object, array. (See &quot;Types&quot; below.)</p>
<p>The schema must be in one of these forms:</p>
<ul> <li>a Perl data structure, such as what is returned from a JSON decode operation</li> <li>or a URI string (or Mojo::URL) indicating the identity of such a schema.</li>
</ul>
<p>Optionally, a hashref can be passed as a third parameter which allows changing the values of the &quot;short_circuit&quot;, &quot;collect_annotations&quot;, &quot;scalarref_booleans&quot;, &quot;stringy_numbers&quot;, &quot;strict&quot;, &quot;with_defaults&quot;, &quot;validate_formats&quot;, and/or &quot;validate_content_schemas&quot; settings for just this evaluation call.</p>
<p>You can also pass use these keys to alter behaviour (these are generally only used by custom validation applications that contain embedded JSON Schemas):</p>
<ul> <li>&quot;data_path&quot;: adjusts the effective path of the data instance as of the start of evaluation</li> <li>&quot;traversed_keyword_path&quot;: adjusts the accumulated path as of the start of evaluation (or last $id or $ref)</li> <li>&quot;callbacks&quot;: see below</li>
</ul>
<p>You can pass a series of callback subs to this method, with the keys corresponding to keywords, which is useful for identifying various data that are not exposed by annotations. This feature is experimental and may change in the future.</p>
<p>For example, to find the locations where all $ref keywords are applied <b>successfully</b>:</p>

<pre>  my @used_ref_at;
  $js-&gt;evaluate($data, $schema_or_uri, {
    callbacks =&gt; {
      '$ref' =&gt; sub ($data, $schema, $state) {
        push @used_ref_at, $state-&gt;{data_path};
      }
    },
  });
</pre>
<p>Callbacks are not compatible with &quot;short_circuit&quot; mode, as some keyword evaluations may be skipped.</p>
<p>The return value of &quot;evaluate&quot; is a JSON::Schema::Modern::Result object.</p> <h3>validate_schema</h3>
<pre>  $result = $js-&gt;validate_schema($schema);
  $result = $js-&gt;validate_schema($schema, $config_override);
</pre>
<p>Evaluates the provided schema as instance data against its metaschema. Accepts $schema and $config_override parameters in the same form as &quot;evaluate&quot;.</p> <h3>traverse</h3>
<pre>  $result = $js-&gt;traverse($schema);
  $result = $js-&gt;traverse($schema, { initial_schema_uri =&gt; 'http://example.com' });
</pre>
<p>Traverses the provided schema without evaluating it against any instance data. Returns the internal state object accumulated during the traversal, including any identifiers found therein, and any errors found during parsing. For internal purposes only.</p>
<p>Optionally, a hashref can be passed as a second parameter which alters some behaviour (these are generally only used by custom validation applications that contain embedded JSON Schemas):</p>
<ul> <li>&quot;traversed_keyword_path&quot;: adjusts the accumulated path as of the start of evaluation (or last $id or $ref)</li> <li>&quot;initial_schema_uri&quot;: adjusts the absolute keyword location as of the start of evaluation</li> <li>&quot;metaschema_uri&quot;: use the indicated URI as the metaschema</li> <li>&quot;callbacks&quot;: see below</li> <li>&quot;specification_version&quot;: overrides the specification version to be used</li>
</ul>
<p>You can pass a series of callback subs to this method corresponding to keywords, which is useful for extracting data from within schemas and skipping properties that may look like keywords but actually are not (for example &quot;{&quot;const&quot;: {&quot;$ref&quot;: &quot;this is not actually a $ref&quot;}}&quot;). This feature is experimental and is highly likely to change in the future.</p>
<p>For example, to find the resolved targets of all $ref keywords in a schema document:</p>

<pre>  my @refs;
  JSON::Schema::Modern-&gt;new-&gt;traverse($schema, {
    callbacks =&gt; {
      '$ref' =&gt; sub ($schema, $state) {
        push @refs, Mojo::URL-&gt;new($schema-&gt;{'$ref'})
          -&gt;to_abs(JSON::Schema::Modern::Utilities::canonical_uri($state));
      }
    },
  });
</pre> <h3>add_schema</h3>
<pre>  $js-&gt;add_schema($uri =&gt; $schema);
  $js-&gt;add_schema($schema);
</pre>
<p>Introduces the (unblessed, nested) Perl data structure representing a JSON Schema to the implementation, registering it under the indicated URI if provided, and all identifiers found within the document will be resolved against this URI (if provided) and added as well. '' will be used if no other identifier can be found within.</p>
<p>You <b>MUST</b> call &quot;add_schema&quot; or &quot;add_document&quot; (below) for any external resources that a schema may reference via $ref before calling &quot;evaluate&quot;, other than the standard metaschemas which are loaded from a local cache as needed.</p>
<p>If you add multiple schemas (either with this method, or implicitly via &quot;evaluate&quot;) with no root identifier (either provided explicitly in the method call, or via an $id keyword at the schema root), all such previous schemas are removed from memory and can no longer be referenced.</p>
<p>If there were errors in the document, will die with these errors; otherwise returns the JSON::Schema::Modern::Document that contains the added schema. URIs identified within this document will not be resolved to the provided $uri argument, so you can re-add the document object again (with &quot;add_document&quot;, below) using a new base URI if you wish.</p> <h3>add_document</h3>
<pre>  $js-&gt;add_document($uri =&gt; $document);
  $js-&gt;add_document($document);
</pre>
<p>Makes the JSON::Schema::Modern::Document (or subclass) object, representing a JSON Schema, available to the evaluator. All identifiers known to the document are added to the evaluator's resource index; if the $uri argument is provided, those identifiers are resolved against $uri as they are added.</p>
<p>$uri itself is also added to the resource index, referencing the root of the document itself.</p>
<p>If you add multiple documents (either with this method, or implicitly via &quot;/add_schema&quot; or &quot;evaluate&quot;) with no root identifier (either provided explicitly in the method call, or via an $id keyword at the schema root), all such previous schemas are removed from memory and can no longer be referenced.</p>
<p>If there were errors in the document, this method will die with these errors; otherwise it returns the JSON::Schema::Modern::Document object.</p> <h3>add_format_validation</h3>
<pre>  $js-&gt;add_format_validation(all_lc =&gt; sub ($value) { lc($value) eq $value });
</pre>
<p>or</p>

<pre>  $js-&gt;add_format_validation(no_nines =&gt; { type =&gt; 'number', sub =&gt; sub ($value) { $value =~ m/^[0-8]+\z/ });
  $js-&gt;add_format_validation(8bits =&gt; { type =&gt; 'string', sub =&gt; sub ($value) { $value =~ m/^[\x00-\xFF]+\z/ });
</pre>
<p>Adds support for a custom format. If not supplied, the data type(s) that this format applies to defaults to string; all values of any other type will automatically be deemed to be valid, and will not be passed to the subref.</p>
<p>Additionally, you can redefine the definition for any core format (see &quot;Format Validation&quot;), but the data type(s) supported by that format may not be changed.</p>
<p>Be careful to not mutate the type of the value while checking it -- for example, if it is a string, do not apply arithmetic operators to it -- or subsequent type checks on this value may fail.</p>
<p>See the official OpenAPI Format Registry &lt;https://spec.openapis.org/registry/format&gt; for a registry of known and useful formats; for compatibility reasons, avoid defining a format listed here with different semantics.</p>
<p>Format definitions cannot be overridden with a new definition.</p> <h3>add_vocabulary</h3>
<pre>  $js-&gt;add_vocabulary('My::Custom::Vocabulary::Class');
</pre>
<p>Makes a custom vocabulary class available to metaschemas that make use of this vocabulary. as described in the specification at &quot;Meta-Schemas and Vocabularies&quot; &lt;https://json-schema.org/draft/2020-12/json-schema-core.html#rfc.section.8.1&gt;.</p>
<p>The class must compose the JSON::Schema::Modern::Vocabulary role and implement the vocabulary and keywords methods, as well as &quot;_traverse_keyword_&lt;keyword name&gt;&quot; methods for each keyword. &quot;_eval_keyword_&lt;keyword name&gt;&quot; methods are optional; when not provided, evaluation will always return a true result.</p>
<p>Vocabularies cannot be redefined; subsequent calls to add the same vocabulary will do nothing.</p> <h3>add_media_type</h3>
<pre>  $js-&gt;add_media_type('application/furble' =&gt; sub ($content_ref, @) {
    return ...;  # data representing the deserialized text for Content-Type: application/furble
  });
</pre>
<p>Takes a media-type name and a subref which takes a single scalar reference, which is expected to be a reference to a string, which might contain wide characters (i.e. not octets), especially when used in conjunction with &quot;get_encoding&quot; below. Must return <b>a reference to a value of any type</b> (which is then dereferenced for the &quot;contentSchema&quot; keyword).</p>
<p>This interface is <b>deprecated</b> as of version 0.638 and may eventually be removed; use &quot;add_media_type&quot; in JSON::Schema::Modern::Utilities instead, which supports defining an encoder as well, and supports media-type parameters.</p> <h3>get_media_type</h3>
<pre>  $js-&gt;add_media_type('application/furble' =&gt; sub { ... }); # as above
  my $decoder = $self-&gt;get_media_type('application/furble') or die 'cannot find media type decoder';
  my $content_ref = $decoder-&gt;(\$content_string);
</pre>
<p>Fetches a decoder sub from the current object's registry for the indicated media type. Lookups are performed <b>without case sensitivity</b>.</p>
<p>This interface is <b>deprecated</b> as of version 0.638 and may eventually be removed; use &quot;decode_media_type&quot; in JSON::Schema::Modern::Utilities instead.</p> <h3>add_encoding</h3>
<pre>  $js-&gt;add_encoding('bloop' =&gt; sub ($content_ref, @) {
    return \ ...;  # data representing the deserialized content for Content-Transfer-Encoding: bloop
  });
</pre>
<p>Takes an encoding name and a subref which takes a single scalar reference, which is expected to be a reference to a string, which SHOULD be a 7-bit or 8-bit string. Result values MUST be a scalar-reference to a string (which is then dereferenced for the &quot;contentMediaType&quot; keyword).</p>
<p>Encoding definitions can be overridden with a new call to &quot;add_encoding&quot;.</p>
<p>Encodings handled natively are:</p>
<ul> <li>&quot;identity&quot; - passes strings through unchanged</li> <li>&quot;base64&quot; - see RFC 4648 §4 &lt;https://datatracker.ietf.org/doc/html/rfc4648#section-4&gt;</li> <li>&quot;base64url&quot; - see RFC 4648 §5 &lt;https://datatracker.ietf.org/doc/html/rfc4648#section-5&gt;</li>
</ul>
<p>See also &quot;encode&quot; in HTTP::Message.</p> <h3>get_encoding</h3>
<pre>  my $decoder = $self-&gt;get_encoding('base64') or die 'cannot find encoding decoder';
  my $content_ref = $decoder-&gt;(\$content_string);
</pre>
<p>Fetches a decoder sub for the indicated encoding. Incoming values MUST be a reference to an octet string. Result values will be a scalar-reference to a string, which might be passed to a media_type decoder (see above).</p> <h3>get</h3>
<pre>  my $schema = $js-&gt;get($uri);
  my ($schema, $canonical_uri) = $js-&gt;get($uri);
</pre>
<p>Fetches the Perl data structure represented by the indicated identifier (uri or uri-reference). When called in list context, the canonical URI of that location is also returned, as a Mojo::URL. Returns &quot;undef&quot; if the schema with that URI has not been loaded (or cached).</p>
<p>Note that the data so returned may not be a JSON Schema, if the document encapsulating this location is a subclass of JSON::Schema::Modern::Document (for example JSON::Schema::Modern::Document::OpenAPI, which contains addressable locations of various semantic types).</p> <h3>get_document</h3>
<pre>  my $document = $js-&gt;get_document($uri_reference);
</pre>
<p>Fetches the JSON::Schema::Modern::Document object (or subclass) that contains the provided identifier (uri or uri-reference). &quot;undef&quot; if the schema with that URI has not been loaded (or cached).</p>
<p>Note: this _does not download a document from the network_. It only fetches the document from the internal cache in the &quot;JSON::Schema::Modern&quot; object.</p> <h2>CACHING</h2>
<p>Very large documents, particularly those used by OpenAPI::Modern, may take a noticeable time to be loaded and parsed. You can reduce the impact to your preforking application by loading all necessary documents at startup, and impact can be further reduced by saving objects to cache and then reloading them (perhaps by using a timestamp or checksum to determine if a fresh reload is needed).</p>
<p>Custom format validations, media types or encodings are not serialized, as they are represented by subroutine references, and will need to be manually added after thawing.</p>

<pre>  sub get_evaluator (...) {
    my $serialized_file = path($filename);
    my $schema_file = path($schema_filename);
    my $js;
    if ($serialized_file-&gt;stat-&gt;mtime &lt; $schema_file-&gt;stat-&gt;mtime)) {
      $js = JSON::Schema::Modern-&gt;new;
      $js-&gt;add_schema(decode_json($schema_file-&gt;slurp_raw));  # your application schema
      my $frozen = Sereal::Encoder-&gt;new({ freeze_callbacks =&gt; 1 })-&gt;encode($js);
      $serialized_file-&gt;spew_raw($frozen);
    }
    else {
      my $frozen = $serialized_file-&gt;slurp_raw;
      $js = Sereal::Decoder-&gt;new-&gt;decode($frozen);
    }
    # add custom format validations, media types and encodings here
    $js-&gt;add_media_type(...);
    return $js;
  }
</pre>
<p>See also &quot;CACHING&quot; in OpenAPI::Modern.</p> <h2>LIMITATIONS</h2> <h3>Types</h3>
<p>Perl is a more loosely-typed language than JSON. This module delves into a value's internal representation in an attempt to derive the true &quot;intended&quot; type of the value. This should not be an issue if data validation is occurring immediately after decoding a JSON payload, or if the JSON string itself is passed to this module. If you are having difficulties, make sure you are using Perl's fastest and most trusted and reliable JSON decoder, Cpanel::JSON::XS. Other JSON decoders are known to produce data with incorrect data types, and data from other sources may also be problematic.</p>
<p>For more information, see &quot;MAPPING&quot; in Cpanel::JSON::XS.</p> <h3>Format Validation</h3>
<p>By default (and unless you specify a custom metaschema with the $schema keyword or &quot;metaschema&quot; in JSON::Schema::Modern::Document), formats are treated only as annotations, not assertions. When &quot;validate_formats&quot; is true, strings are also checked against the format as specified in the schema. At present the following formats are supported for the latest version of the specification (use of any other formats than these will always evaluate as true, but remember you can always supply custom format handlers; see &quot;format_validations&quot; above):</p>
<ul> <li>&quot;date-time&quot;</li> <li>&quot;date&quot;</li> <li>&quot;time&quot;</li> <li>&quot;duration&quot;</li> <li>&quot;email&quot;</li> <li>&quot;idn-email&quot;</li> <li>&quot;hostname&quot;</li> <li>&quot;idn-hostname&quot;</li> <li>&quot;ipv4&quot;</li> <li>&quot;ipv6&quot;</li> <li>&quot;uri&quot;</li> <li>&quot;uri-reference&quot;</li> <li>&quot;iri&quot;</li> <li>&quot;uuid&quot;</li> <li>&quot;json-pointer&quot;</li> <li>&quot;relative-json-pointer&quot;</li> <li>&quot;regex&quot;</li>
</ul>
<p>A few optional prerequisites are needed for some of these (if the prerequisite is missing, validation will always succeed, unless draft2020-12 is in use with the Format-Assertion vocabulary declared in the metaschema, in which case use of the format will produce an error).</p>
<ul> <li>&quot;date-time&quot; and &quot;date&quot; require Time::Moment</li> <li>&quot;date-time&quot; also requires DateTime::Format::RFC3339</li> <li>&quot;email&quot; and &quot;idn-email&quot; require Email::Address::XS version 1.04 (or higher)</li> <li>&quot;hostname&quot; and &quot;idn-hostname&quot; require Data::Validate::Domain version 0.13 (or higher)</li> <li>&quot;idn-hostname&quot; also requires Net::IDN::Encode</li> <li>&quot;uri&quot; requires Data::Validate::URI</li>
</ul> <h3>Specification Compliance</h3>
<p>This implementation is now fully specification-compliant (for versions draft4, draft6, draft7, draft2019-09, draft2020-12).</p>
<p>However, some potentially-useful features are not yet implemented, such as:</p>
<ul> <li>loading schema documents from disk</li> <li>loading schema documents from the network</li> <li>loading schema documents from a local web application (e.g. Mojolicious)</li> <li>additional &quot;official&quot; output formats beyond &quot;flag&quot;, &quot;basic&quot;, and &quot;terse&quot; (&lt;https://json-schema.org/draft/2020-12/json-schema-core.html#rfc.section.12&gt;)</li>
</ul> <h2>SECURITY CONSIDERATIONS</h2>
<p>The &quot;pattern&quot; and &quot;patternProperties&quot; keywords evaluate regular expressions from the schema, the &quot;regex&quot; format validator evaluates regular expressions from the data, and some keywords in the Validation vocabulary perform floating point operations on potentially-very large numbers. No effort is taken (at this time) to sanitize the regular expressions for embedded code or detect potentially pathological constructs that may pose a security risk, either via denial of service or by allowing exposure to the internals of your application. <b>DO NOT USE SCHEMAS FROM</b> <b>UNTRUSTED SOURCES.</b></p>
<p>(In particular, see vulnerability &quot;CVE-2023-47038-Write-past-buffer-end-via-illegal-user-defined-Unicode-property&quot; in perl5363delta, which was fixed in Perl releases 5.34.3, 5.36.3 and 5.38.1.)</p> <h2>BUNDLED META-SCHEMAS</h2>
<p>These specification meta-schemas are bundled with this distribution and loaded as needed:</p>
<ul> <li>&quot;http://json-schema.org/draft-04/schema#&quot;</li> <li>&quot;http://json-schema.org/draft-06/schema#&quot;</li> <li>&quot;http://json-schema.org/draft-07/schema#&quot;</li> <li>&quot;https://json-schema.org/draft/2019-09/schema&quot;</li> <li>&quot;https://json-schema.org/draft/2020-12/schema&quot;</li>
</ul> <h2>SEE ALSO</h2>
<ul> <li>json-schema-eval</li> <li>&lt;https://json-schema.org&gt;</li> <li>RFC8259: The JavaScript Object Notation (JSON) Data Interchange Format &lt;https://datatracker.ietf.org/doc/html/rfc8259&gt;</li> <li>RFC6901: JavaScript Object Notation (JSON) Pointer &lt;https://datatracker.ietf.org/doc/html/rfc6901&gt;</li> <li>RFC3986: Uniform Resource Identifier (URI): Generic Syntax &lt;https://datatracker.ietf.org/doc/html/rfc3986&gt; dependencies and faster evaluation</li> <li>&lt;https://json-schema.org/draft/2020-12&gt;</li> <li>&lt;https://json-schema.org/draft/2019-09&gt;</li> <li>&lt;https://json-schema.org/draft-07&gt;</li> <li>&lt;https://json-schema.org/draft-06&gt;</li> <li>&lt;https://json-schema.org/draft-04/draft-zyp-json-schema-04&gt;</li> <li>Understanding JSON Schema &lt;https://json-schema.org/understanding-json-schema&gt;: tutorial-focused documentation</li> <li>Test::JSON::Schema: test your data against a JSON Schema</li> <li>Test::JSON::Schema::Acceptance: contains the official JSON Schema test suite</li> <li>JSON::Schema::Tiny: a more stripped-down implementation of the specification, with fewer</li> <li>OpenAPI::Modern: a parser and evaluator for OpenAPI v3.1 documents</li> <li>Mojolicious::Plugin::OpenAPI::Modern: a Mojolicious plugin providing OpenAPI functionality</li> <li>Test::Mojo::Role::OpenAPI::Modern: test your Mojolicious application's OpenAPI compliance</li> <li>&lt;https://spec.openapis.org/registry/format&gt;</li> <li>&lt;https://spec.openapis.org/registry/media-type&gt;</li>
</ul> <h2>AVAILABILITY</h2>
<p>This distribution and executable is available on modern Debian versions (via &quot;apt-get&quot;) as the &quot;libjson-schema-modern-perl&quot; package.</p> <h2>GIVING THANKS</h2>
<p>If you found this module to be useful, please show your appreciation by adding a +1 in MetaCPAN &lt;https://metacpan.org/dist/JSON-Schema-Modern&gt; and a star in GitHub &lt;https://github.com/karenetheridge/JSON-Schema-Modern&gt;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/karenetheridge/JSON-Schema-Modern/issues&gt;.</p>
<p>I am also usually active on irc, as 'ether' at &quot;irc.perl.org&quot; and &quot;irc.libera.chat&quot;.</p>
<p>You can also find me on the JSON Schema Slack server &lt;https://json-schema.slack.com&gt; and OpenAPI Slack server &lt;https://open-api.slack.com&gt;, which are also great resources for finding help.</p> <h2>AUTHOR</h2>
<p>Karen Etheridge &lt;ether@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2020 by Karen Etheridge.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>Some schema files have their own licence, in share/LICENSE.</p>
