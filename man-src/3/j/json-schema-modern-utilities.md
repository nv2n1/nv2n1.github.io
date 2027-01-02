---
title: "JSON::Schema::Modern::Utilities(3)"
name: "json-schema-modern-utilities"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-schema-modern-utilities/"
description: "JSON::Schema::Modern::Utilities – Internal utilities for JSON::Schema::Modern"
---

<p>JSON::Schema::Modern::Utilities – Internal utilities for JSON::Schema::Modern</p> <h2>VERSION</h2>
<p>version 0.642</p>
<p>I use a linearly-increasing version numbering scheme. No meaning should be presumed or inferred from the version being less than 1.0.</p> <h2>SYNOPSIS</h2>
<pre><code>  use JSON::Schema::Modern::Utilities qw(func1 func2..);</code></pre><h2>DESCRIPTION</h2>
<p>This class contains internal utilities to be used by JSON::Schema::Modern, and other useful helpers.</p> <h2>FUNCTIONS</h2> <h3>is_type</h3>
<pre>  if (is_type('string', $value)) { ... }
</pre>
<p>Returns a boolean indicating whether the provided value is of the specified core type (&quot;null&quot;, &quot;boolean&quot;, &quot;string&quot;, &quot;number&quot;, &quot;object&quot;, &quot;array&quot;) or &quot;integer&quot;. Also optionally takes a hashref &quot;{ legacy_ints =&gt; 1 }&quot; indicating that draft4 number semantics should apply (where unlike later drafts, 2.0 is <b>not</b> an integer).</p> <h3>get_type</h3>
<pre>  my $type = get_type($value);
</pre>
<p>Returns one of the core types (&quot;null&quot;, &quot;boolean&quot;, &quot;string&quot;, &quot;number&quot;, &quot;object&quot;, &quot;array&quot;) or &quot;integer&quot;. Also optionally takes a hashref &quot;{ legacy_ints =&gt; 1 }&quot; indicating that draft4 number semantics should apply. Behaviour is consistent with &quot;is_type&quot;.</p> <h3>is_bool</h3>
<pre>  if (is_bool($value)) { ... }
</pre>
<p>Equivalent to &quot;is_type('boolean', $value)&quot;. Accepts JSON booleans and builtin booleans, but not dualvars (because JSON encoders do not recognize these as booleans).</p> <h3>is_schema</h3>
<pre>  if (is_schema($value)) { ... }
</pre>
<p>Equivalent to &quot;is_type('object') || is_type('boolean')&quot;.</p> <h3>is_equal</h3>
<pre>  if (not is_equal($x, $y, my $state = {})) {
    say &quot;values differ starting at $state-&gt;{path}: $state-&gt;{error}&quot;;
  }
</pre>
<p>Compares two arbitrary data payloads for equality, as per Instance Equality in the JSON Schema draft2020-12 specification &lt;https://json-schema.org/draft/2020-12/json-schema-core.html#rfc.section.4.2.2&gt;.</p>
<p>The optional third argument hashref supports the following fields:</p>
<ul> <li>&quot;scalarref_booleans&quot; (provided by caller input): as in &quot;scalarref_booleans&quot; in JSON::Schema::Modern</li> <li>&quot;stringy_numbers&quot; (provided by caller input): when set, strings will also be compared numerically, as in &quot;stringy_numbers&quot; in JSON::Schema::Modern</li> <li>&quot;path&quot; (populated by function): if result is false, the json pointer location of the first difference</li> <li>&quot;error&quot; (populated by function): if result is false, an error description of the first difference</li>
</ul> <h3>is_elements_unique</h3>
<pre>  if (not is_elements_unique($arrayref, my $state = {}) {
    say &quot;lists differ starting at $state-&gt;{path}: $state-&gt;{error}&quot;;
  }
</pre>
<p>Compares all elements of an arrayref for uniqueness.</p>
<p>The optional second argument hashref supports the same options as &quot;is_equal&quot;, plus:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;equal_indices&quot; (populated by function): if result is false, the list of indices of the (first set of) equal items found.</dd>
</dl> <h3>jsonp</h3>
<pre>  # '/paths/~1foo~1{foo_id}/get/responses'
  my $jsonp = jsonp(qw(/paths /foo/{foo_id} get responses));
</pre>
<p>Constructs a json pointer string from a list of path components, with correct escaping; the first argument must be '' or an already-escaped json pointer, to which the rest of the path components are appended after being escaped.</p> <h3>unjsonp</h3>
<pre>  # ('', 'paths', '/foo/{foo_id}', 'get', 'responses')
  my @components = unjsonp('/paths/~1foo~1{foo_id}/get/responses');
</pre>
<p>Splits a json pointer string into its path components, with correct unescaping.</p> <h3>jsonp_get</h3>
<pre>  # 4
  my $val = jsonp_get({ a =&gt; 1, b =&gt; { c =&gt; 3, d =&gt; 4 } }, '/b/d');
</pre>
<p>Returns the value of a data structure at a particular json pointer location.</p> <h3>jsonp_elements</h3>
<pre>  # {
  #   '/a/b/0' =&gt; 'x',
  #   '/a/b/1' =&gt; 'y',
  #   '/a/c/d' =&gt; 'e',
  # }
  jsonp_elements({ a =&gt; { b =&gt; [ 'x', 'y' ], c =&gt; { d =&gt; 'e' } } });
</pre>
<p>Returns all the ( json pointer =&gt; value ) tuples of a data structure as a hashref.</p> <h3>jsonp_set</h3>
<pre>  my $data = { a =&gt; 1, b =&gt; { c =&gt; 3, d =&gt; 4 } };
  my $defaults = {
    '/b/d' =&gt; 5,
    '/b/e' =&gt; 6,
    '/f' =&gt; 7,
    '/g/h/i/1' =&gt; [ 10 ],
  };
  jsonp_set($data, $_, $defaults-&gt;{$_}) foreach keys %$defaults;
  # data is now:
  # { a =&gt; 1, b =&gt; { c =&gt; 3, d =&gt; 5, e =&gt; 6 }, f =&gt; 7, g =&gt; { h =&gt; { i =&gt; [ undef, [ 10 ] ] } } }
</pre>
<p>Given an arbitrary data structure, a json pointer string, and an arbitrary value, assigns that value to the given position in the data structure. This is a destructive operation, overwriting whatever data was there before if needed (even if an incompatible type: e.g. a hash key will overwrite an existing arrayref). Intermediary keys or indexes will spring into existence as needed.</p> <h3>json_pointer_type</h3>
<p>A Type::Tiny type representing a json pointer string.</p> <h3>canonical_uri_type</h3>
<p>A Type::Tiny type representing a canonical URI: a Mojo::URL with either no fragment, or with a json pointer fragment.</p> <h3>core_types_type</h3>
<p>A Type::Tiny type representing the core JSON Schema types.</p> <h3>core_formats_type</h3>
<p>A Type::Tiny type representing the core JSON Schema formats (across all supported versions).</p> <h3>load_cached_document</h3>
<pre>  my $evaluator = JSON::Schema::Modern-&gt;new;
  my $uri = 'https://json-schema.org/draft-07/schema#';
  my $document = load_cached_document($evaluator, $uri);
  my $result = $evaluator-&gt;evaluate($data, $uri);
</pre>
<p>Loads a document object from global cache, loading data from disk if needed. This should only be used for officially-published schemas and metaschemas that are bundled with this distribution or another related one.</p> <h3>add_media_type</h3>
<pre>  add_media_type('application/my_zip', $decoder_sub, $encoder_sub);
  add_media_type('audio/*; version=1', $decoder_sub, $encoder_sub);
</pre>
<p>Adds a media-type entry to the registry, or replaces an existing one. This registry is runtime-global, available to any code running in this process.</p>
<p>Either or both of the subrefs are optional (use &quot;undef&quot; for the decoder sub if you only want an encoder); the subref is expected to have the following signature:</p>

<pre>  sub ($content_ref, $parameters = {}, @)
</pre>
<p>The subref will be called with a reference to the content string, and a hashref of the parameters that were parsed from the &quot;Content-Type&quot; header (if any). Extra arguments are allowed to allow for future flexibility with this interface.</p>
<p>These media types are already defined:</p>
<ul> <li>&quot;application/json&quot; (RFC 4627) &lt;https://datatracker.ietf.org/doc/html/rfc4627&gt;</li> <li>&quot;application/schema+json&quot; (proposed definition) &lt;https://json-schema.org/draft/2020-12/json-schema-core.html#name-application-schemajson&gt;</li> <li>&quot;application/schema-instance+json&quot; (proposed definition) &lt;https://json-schema.org/draft/2020-12/json-schema-core.html#name-application-schema-instance&gt;</li> <li>&quot;application/octet-stream&quot; - passes strings through unchanged</li> <li>&quot;application/x-www-form-urlencoded&quot; (WHATWG) &lt;https://url.spec.whatwg.org/#application/x-www-form-urlencoded&gt;</li> <li>&quot;application/x-ndjson&quot; (spec) &lt;https://github.com/ndjson/ndjson-spec&gt;</li> <li>&quot;text/*&quot; - passes strings through unchanged; supports the charset parameter</li>
</ul>
<p>Media-type definitions can be overridden with a new call to &quot;add_media_type&quot;.</p>
<p>See the official OpenAPI Media Type Registry &lt;https://spec.openapis.org/registry/media-type&gt; for a registry of known and useful media types; for compatibility reasons, avoid defining a media type listed here with different semantics.</p> <h3>delete_media_type</h3>
<pre>  delete_media_type('application/my_zip');
</pre>
<p>Removes a media-type entry from the registry. The string must match exactly, including case and whitespace.</p> <h3>decode_media_type</h3>
<pre>  my $content_ref = decode_media_type('text/plain; charset=UTF-8', \'encoded text');
</pre>
<p>Finds the best-matching media-type decoder for the given media-type and decodes the content (which must be passed as a reference); returns a reference to the decoded content, or &quot;undef&quot; if no matching decoder could be found. An exception might be thrown if the data could not be successfully decoded.</p> <h3>encode_media_type</h3>
<pre>  my $content_ref = encode_media_type('text/plain; charset=UTF-8', \[ 'decoded content' ]);
</pre>
<p>Finds the best-matching media-type encoder for the given media-type and encodes the content (which must be passed as a reference); returns a reference to the encoded content, or &quot;undef&quot; if no matching encoder could be found. An exception might be thrown if the data could not be successfully encoded.</p> <h3>match_media_type</h3>
<pre>  my $registered_media_type = match_media_type('text/html');
  my $ad_hoc_media_type = match_media_type('text/html', [ 'text/plain', 'text/*' ]);
</pre>
<p>Finds the best match for a &quot;Content-Type&quot; header value from the media-types in the registry, or from an ad-hoc list reference provided in the second argument.</p>
<p>Types with structured suffixes will match more generic types when an exact match is not available (e.g. &quot;application/schema+json&quot; will match an entry for &quot;application/json&quot;).</p>
<p>Exact matches to the &quot;type/subtype&quot; name are preferred over wildcard matches (e.g. &quot;text/*&quot;); if parameters are present in the value being matched against (the list of registered media-types, or the list provided to this sub), all parameters must be present and match exactly.</p>
<p>Comparisons of type and subtype are done case-insensitively; parameter comparison is case-sensitive, with the exception of &quot;charset&quot; in &quot;text/plain&quot;.</p> <h2>GIVING THANKS</h2>
<p>If you found this module to be useful, please show your appreciation by adding a +1 in MetaCPAN &lt;https://metacpan.org/dist/JSON-Schema-Modern&gt; and a star in GitHub &lt;https://github.com/karenetheridge/JSON-Schema-Modern&gt;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/karenetheridge/JSON-Schema-Modern/issues&gt;.</p>
<p>I am also usually active on irc, as 'ether' at &quot;irc.perl.org&quot; and &quot;irc.libera.chat&quot;.</p>
<p>You can also find me on the JSON Schema Slack server &lt;https://json-schema.slack.com&gt; and OpenAPI Slack server &lt;https://open-api.slack.com&gt;, which are also great resources for finding help.</p> <h2>AUTHOR</h2>
<p>Karen Etheridge &lt;ether@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2020 by Karen Etheridge.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>Some schema files have their own licence, in share/LICENSE.</p>
