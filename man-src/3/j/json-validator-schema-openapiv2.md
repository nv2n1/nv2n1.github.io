---
title: "JSON::Validator::Schema::OpenAPIv2(3)"
name: "json-validator-schema-openapiv2"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-validator-schema-openapiv2/"
description: "JSON::Validator::Schema::OpenAPIv2 – OpenAPI version 2 / Swagger"
---

<p>JSON::Validator::Schema::OpenAPIv2 – OpenAPI version 2 / Swagger</p> <h2>SYNOPSIS</h2>
<pre><code>  use JSON::Validator;
  my $schema = JSON::Validator-&gt;new-&gt;schema("...")-&gt;schema;
  # Check for specification errors
  my $errors = $schema-&gt;errors;
  # Returns a list of zero or more JSON::Validator::Error objects
  my @request_errors = $schema-&gt;validate_request(
    [get =&gt; "/path"],
    {body =&gt; sub { return {exists =&gt; 1, value =&gt; {}} }},
  );
  # Returns a list of zero or more JSON::Validator::Error objects
  my @response_errors = $schema-&gt;validate_response(
    [get =&gt; "/path", 200],
    {body =&gt; sub { return {exists =&gt; 1, value =&gt; {}} }},
  );</code></pre><h2>DESCRIPTION</h2>
<p>This class represents &lt;http://swagger.io/v2/schema.json&gt;.</p> <h2>ATTRIBUTES</h2> <h3>errors</h3>
<pre>  my $array_ref = $schema-&gt;errors;
</pre>
<p>See &quot;errors&quot; in JSON::Validator::Schema.</p> <h3>moniker</h3>
<pre>  $str    = $schema-&gt;moniker;
  $schema = $schema-&gt;moniker(&quot;openapiv2&quot;);
</pre>
<p>Used to get/set the moniker for the given schema. Default value is &quot;openapiv2&quot;.</p> <h3>specification</h3>
<pre>  my $str    = $schema-&gt;specification;
  my $schema = $schema-&gt;specification($str);
</pre>
<p>Defaults to &quot;&lt;http://swagger.io/v2/schema.json&gt;&quot;.</p> <h2>METHODS</h2> <h3>add_default_response</h3>
<pre>  $schema = $schema-&gt;add_default_response(\%params);
</pre>
<p>Used to add a default response schema for operations that does not already have one. %params can be:</p>
<ul> <li>description <p>The human readable description added to the operation.</p> <p>Defaults: &quot;Default response.&quot;</p> </li> <li>name <p>The name used in the specification under &quot;/components/schemas/&quot;.</p> <p>Defaults: &quot;DefaultResponse&quot;</p> </li> <li>schema <p>The schema to add. The default schema below might change, but the basics will stay the same:</p>  <pre>  {
    type: &quot;object&quot;,
    required: [&quot;errors&quot;],
    properties: {
      errors: {
        type: &quot;array&quot;,
        items: {
          type: &quot;object&quot;,
          required: [&quot;message&quot;],
          properties: {
            message: {type: &quot;string&quot;},
            path: {type: &quot;string&quot;}
          }
        }
      }
    }
  }
    </pre> </li> <li>status <p>A list of status codes to apply the default schema to.</p> <p>Default: &quot;[400, 401, 404, 500, 501]&quot;.</p> </li>
</ul> <h3>base_url</h3>
<pre>  $url = $schema-&gt;base_url;
  $schema = $schema-&gt;base_url($url);
</pre>
<p>Can get or set the default URL for this schema. $url can be either a Mojo::URL object or a plain string.</p>
<p>This method will read or write &quot;basePath&quot;, &quot;host&quot; and/or &quot;schemas&quot; in &quot;data&quot;.</p> <h3>coerce</h3>
<pre>  my $schema   = $schema-&gt;coerce({booleans =&gt; 1, numbers =&gt; 1, strings =&gt; 1});
  my $hash_ref = $schema-&gt;coerce;
</pre>
<p>Coercion is enabled by default, since headers, path parts, query parameters, ... are in most cases strings.</p>
<p>See also &quot;coerce&quot; in JSON::Validator.</p> <h3>new</h3>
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
<p>Used to gather all available routes in the schema and return them sorted. The result is a Mojo::Collection object, where each item has a hash looking like this:</p>

<pre>  {
    method       =&gt; 'get',
    path         =&gt; '/user/{id}',
    operation_id =&gt; 'getUser', # Might be undef()
  }
</pre> <h3>validate_request</h3>
<pre>  @errors = $schema-&gt;validate_request([$method, $path], \%req);
</pre>
<p>This method can be used to validate a HTTP request. %req should contain key/value pairs representing the request parameters. Example:</p>

<pre>  %req = (
    body =&gt; sub {
      my ($name, $param) = shift;
      # $param = {name =&gt; $name, in =&gt; ..., schema =&gt; ..., ...}
      return {exists =&gt; 1, value =&gt; \%all_params} unless defined $name;
      return {exists =&gt; 1, value =&gt; &quot;...&quot;};
    },
    formData =&gt; {email =&gt; &quot;...&quot;},
    header =&gt; {&quot;X-Request-Base&quot; =&gt; &quot;...&quot;},
    path =&gt; {id =&gt; &quot;...&quot;},
    query =&gt; {limit =&gt; 42},
  );
</pre>
<p>&quot;formData&quot;, &quot;header&quot;, &quot;path&quot; and &quot;query&quot; can be either a hash-ref, a hash-like object or a code ref, while &quot;body&quot; MUST be a code ref. The return value from the code ref will get mutated, making it possible to check if an individual parameter was validated or not.</p>

<pre>  # Before: &quot;exists&quot; and &quot;value&quot; must be present
  my @evaluated;
  $req{query} =  sub { push @evaluated, {exists =&gt; 1, value =&gt; 42}, return $evaluated[-1] };
  # Validate
  $schema-&gt;validate_request(get =&gt; &quot;/user&quot;], \%req);
  # After: &quot;in&quot;, &quot;name&quot; and &quot;valid&quot; are added
  $evaluated[-1] ==&gt; {exists =&gt; 1, value =&gt; 42, in =&gt; &quot;query&quot;, name =&gt; &quot;foo&quot;, valid =&gt; 1};
</pre>
<p>A plain hash-ref will <i>/not</i> get mutated.</p>
<p>The body hash-ref can also have a &quot;content_type&quot; key. This will be checked against the list of valid request or response content types in the spec.</p> <h3>validate_response</h3>
<pre>  @errors = $schema-&gt;validate_response([$method, $path, $status], \%res);
</pre>
<p>This method can be used to validate a HTTP response. %res should contain key/value pairs representing the response parameters. Example:</p>

<pre>  %res = (
    body =&gt; sub {
      my ($name, $param) = shift;
      # $param = {name =&gt; $name, in =&gt; ..., ...}
      return {exists =&gt; 1, value =&gt; \%all_params} unless defined $name;
      return {accept =&gt; &quot;application/json&quot;, exists =&gt; 1, value =&gt; &quot;...&quot;};
    },
    header =&gt; {&quot;Location&quot; =&gt; &quot;...&quot;},
  );
</pre>
<p>%res follows the same rules as %req in &quot;validate_request&quot;, but also supports &quot;accept&quot;, instead of specifying &quot;content_type&quot;. &quot;accept&quot; should have the same format as an &quot;Accept&quot; HTTP header.</p> <h2>SEE ALSO</h2>
<p>JSON::Validator, Mojolicious::Plugin::OpenAPI, &lt;http://openapi-specification-visual-documentation.apihandyman.io/&gt;</p>
