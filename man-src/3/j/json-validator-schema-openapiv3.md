---
title: "JSON::Validator::Schema::OpenAPIv3(3)"
name: "json-validator-schema-openapiv3"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-validator-schema-openapiv3/"
description: "JSON::Validator::Schema::OpenAPIv3 – OpenAPI version 3"
---

<p>JSON::Validator::Schema::OpenAPIv3 – OpenAPI version 3</p> <h2>SYNOPSIS</h2>
<pre><code>See "SYNOPSIS" in JSON::Validator::Schema::OpenAPIv2.</code></pre><h2>DESCRIPTION</h2>
<p>This class represents &lt;https://spec.openapis.org/oas/3.0/schema/2021-09-28&gt;.</p> <h2>ATTRIBUTES</h2> <h3>errors</h3>
<pre>  my $array_ref = $schema-&gt;errors;
</pre>
<p>See &quot;errors&quot; in JSON::Validator::Schema.</p> <h3>moniker</h3>
<pre>  $str    = $schema-&gt;moniker;
  $schema = $schema-&gt;moniker(&quot;openapiv3&quot;);
</pre>
<p>Used to get/set the moniker for the given schema. Default value is &quot;openapiv3&quot;.</p> <h3>specification</h3>
<pre>  my $str    = $schema-&gt;specification;
  my $schema = $schema-&gt;specification($str);
</pre>
<p>Defaults to &quot;&lt;https://spec.openapis.org/oas/3.0/schema/2021-09-28&gt;&quot;.</p> <h2>METHODS</h2> <h3>add_default_response</h3>
<pre>  $schema = $schema-&gt;add_default_response(\%params);
</pre>
<p>See &quot;add_default_response&quot; in JSON::Validator::Schema::OpenAPIv2 for details.</p> <h3>base_url</h3>
<pre>  $url = $schema-&gt;base_url;
  $schema = $schema-&gt;base_url($url);
</pre>
<p>Can get or set the default URL for this schema. $url can be either a Mojo::URL object or a plain string.</p>
<p>This method will read or write &quot;/servers/0/url&quot; in &quot;data&quot;.</p> <h3>coerce</h3>
<pre>  my $schema   = $schema-&gt;coerce({booleans =&gt; 1, numbers =&gt; 1, strings =&gt; 1});
  my $hash_ref = $schema-&gt;coerce;
</pre>
<p>Coercion is enabled by default, since headers, path parts, query parameters, ... are in most cases strings.</p> <h3>new</h3>
<pre>  $schema = JSON::Validator::Schema::OpenAPIv2-&gt;new(\%attrs);
  $schema = JSON::Validator::Schema::OpenAPIv2-&gt;new;
</pre>
<p>Same as &quot;new&quot; in JSON::Validator::Schema, but will also build L/coerce&gt;.</p> <h3>parameters_for_request</h3>
<pre>  $parameters = $schema-&gt;parameters_for_request([$method, $path]);
</pre>
<p>Finds all the request parameters defined in the schema, including inherited parameters. Returns &quot;undef&quot; if the $path and $method cannot be found.</p>
<p>Example return value:</p>

<pre>  [
    {in =&gt; &quot;query&quot;, name =&gt; &quot;q&quot;},
    {in =&gt; &quot;body&quot;, name =&gt; &quot;body&quot;, accepts =&gt; [&quot;application/json&quot;]},
  ]
</pre>
<p>The return value MUST not be mutated.</p> <h3>parameters_for_response</h3>
<pre>  $array_ref = $schema-&gt;parameters_for_response([$method, $path, $status]);
</pre>
<p>Finds the response parameters defined in the schema. Returns &quot;undef&quot; if the $path, $method and $status cannot be found. Will default to the &quot;default&quot; response definition if $status could not be found and &quot;default&quot; exists.</p>
<p>Example return value:</p>

<pre>  [
    {in =&gt; &quot;header&quot;, name =&gt; &quot;X-Foo&quot;},
    {in =&gt; &quot;body&quot;, name =&gt; &quot;body&quot;, accepts =&gt; [&quot;application/json&quot;]},
  ]
</pre>
<p>The return value MUST not be mutated.</p> <h3>routes</h3>
<pre>  $collection = $schema-&gt;routes;
</pre>
<p>Shares the same interface as &quot;routes&quot; in JSON::Validator::Schema::OpenAPIv2.</p> <h3>validate_request</h3>
<pre>  @errors = $schema-&gt;validate_request([$method, $path], \%req);
</pre>
<p>Shares the same interface as &quot;validate_request&quot; in JSON::Validator::Schema::OpenAPIv2.</p> <h3>validate_response</h3>
<pre>  @errors = $schema-&gt;validate_response([$method, $path], \%req);
</pre>
<p>Shares the same interface as &quot;validate_response&quot; in JSON::Validator::Schema::OpenAPIv2.</p> <h2>SEE ALSO</h2>
<p>JSON::Validator::Schema, JSON::Validator::Schema::OpenAPIv2 and and JSON::Validator.</p>
