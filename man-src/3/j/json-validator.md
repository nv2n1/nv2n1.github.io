---
title: "JSON::Validator(3)"
name: "json-validator"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-validator/"
description: "JSON::Validator – Validate data against a JSON schema"
---

<p>JSON::Validator – Validate data against a JSON schema</p> <h2>SYNOPSIS</h2>
<h3>Using a schema object</h3><p>JSON::Validator::Schema or any of the sub classes can be used instead of JSON::Validator. The only reason to use JSON::Validator directly is if you don't know the schema version up front.</p><h3>Basics</h3><pre><code>  use JSON::Validator;
  my $jv = JSON::Validator-&gt;new;
  # Define a schema - http://json-schema.org/learn/miscellaneous-examples.html
  # You can also load schema from disk or web
  $jv-&gt;schema({
    type       =&gt; "object",
    required   =&gt; ["firstName", "lastName"],
    properties =&gt; {
      firstName =&gt; {type =&gt; "string"},
      lastName  =&gt; {type =&gt; "string"},
      age       =&gt; {type =&gt; "integer", minimum =&gt; 0, description =&gt; "Age in years"}
    }
  });
  # Validate your data
  my @errors = $jv-&gt;validate({firstName =&gt; "Jan Henning", lastName =&gt; "Thorsen", age =&gt; -42});
  # Do something if any errors was found
  die "@errors" if @errors;</code></pre><h3>Using joi</h3><pre><code>  # Use joi() to build the schema
  use JSON::Validator::Joi 'joi';
  $jv-&gt;schema(joi-&gt;object-&gt;props({
    firstName =&gt; joi-&gt;string-&gt;required,
    lastName  =&gt; joi-&gt;string-&gt;required,
    age       =&gt; joi-&gt;integer-&gt;min(0),
  }));
  # joi() can also validate directly
  my @errors = joi(
    {firstName =&gt; "Jan Henning", lastName =&gt; "Thorsen", age =&gt; -42},
    joi-&gt;object-&gt;props({
      firstName =&gt; joi-&gt;string-&gt;required,
      lastName  =&gt; joi-&gt;string-&gt;required,
      age       =&gt; joi-&gt;integer-&gt;min(0),
    }),
  );</code></pre><h2>DESCRIPTION</h2>
<p>JSON::Validator is a data structure validation library based around JSON Schema &lt;https://json-schema.org/&gt;. This module can be used directly with a JSON schema or you can use the elegant DSL schema-builder JSON::Validator::Joi to define the schema programmatically.</p> <h3>Supported schema formats</h3>
<p>JSON::Validator can load JSON schemas in multiple formats: Plain perl data structured (as shown in &quot;SYNOPSIS&quot;), JSON or YAML. The JSON parsing is done with Mojo::JSON, while YAML files requires YAML::PP or YAML::XS.</p> <h3>Resources</h3>
<p>Here are some resources that are related to JSON schemas and validation:</p>
<ul> <li>&lt;http://json-schema.org/documentation.html&gt;</li> <li>&lt;https://json-schema.org/understanding-json-schema/index.html&gt;</li> <li>&lt;https://github.com/json-schema/json-schema/&gt;</li>
</ul> <h3>Bundled specifications</h3>
<p>This module comes with some JSON specifications bundled, so your application don't have to fetch those from the web. These specifications should be up to date, but please submit an issue if they are not.</p>
<p>Files referenced to an URL will automatically be cached if the first element in &quot;cache_paths&quot; is a writable directory. Note that the cache headers for the remote assets are <b>not</b> honored, so you will manually need to remove any cached file, should you need to refresh them.</p>
<p>To download and cache an online asset, do this:</p>

<pre>  JSON_VALIDATOR_CACHE_PATH=/some/writable/directory perl myapp.pl
</pre>
<p>Here is the list of the bundled specifications:</p>
<ul> <li>JSON schema, draft 4, 6, 7, 2019-09. <p>Web page: &lt;http://json-schema.org&gt;</p> <p>$ref: &lt;http://json-schema.org/draft-04/schema#&gt;, &lt;http://json-schema.org/draft-06/schema#&gt;, &lt;http://json-schema.org/draft-07/schema#&gt;.</p> </li> <li>JSON schema for JSONPatch files <p>Web page: &lt;http://jsonpatch.com&gt;</p> <p>$ref: &lt;http://json.schemastore.org/json-patch#&gt;</p> </li> <li>Swagger / OpenAPI specification, version 2 <p>Web page: &lt;https://openapis.org&gt;</p> <p>$ref: &lt;http://swagger.io/v2/schema.json#&gt;</p> </li> <li>OpenAPI specification, version 3 <p>Web page: &lt;https://openapis.org&gt;</p> <p>$ref: https://spec.openapis.org/oas/3.0/schema/2021-09-28 &lt;https://github.com/OAI/OpenAPI-Specification/blob/master/schemas/v3.0/schema.json&gt;</p> <p>This specification is still EXPERIMENTAL.</p> </li> <li>Swagger Petstore <p>This is used for unit tests, and should not be relied on by external users.</p> </li>
</ul> <h3>Optional modules</h3>
<ul> <li>Sereal::Encoder <p>Installing Sereal::Encoder v4.00 (or later) will make &quot;data_checksum&quot; in JSON::Validator::Util significantly faster. This function is used both when parsing schemas and validating data.</p> </li> <li>Format validators <p>See the documentation in JSON::Validator::Formats for other optional modules to do validation of specific &quot;format&quot;, such as &quot;hostname&quot;, &quot;ipv4&quot; and others.</p> </li>
</ul> <h2>ATTRIBUTES</h2> <h3>cache_paths</h3>
<p>Proxy attribute for &quot;cache_paths&quot; in JSON::Validator::Store.</p> <h3>formats</h3>
<p>This attribute will be used as default value for &quot;formats&quot; in JSON::Validator::Schema. It is highly recommended to change this directly on the &quot;schema&quot; instead:</p>

<pre>  $jv-&gt;formats(...);         # Legacy
  $jv-&gt;schema-&gt;formats(...); # Recommended way
</pre> <h3>recursive_data_protection</h3>
<p>This attribute will be used as default value for &quot;recursive_data_protection&quot; in JSON::Validator::Schema. It is highly recommended to change this directly on the &quot;schema&quot; instead:</p>

<pre>  $jv-&gt;recursive_data_protection(...);         # Legacy
  $jv-&gt;schema-&gt;recursive_data_protection(...); # Recommended way
</pre> <h3>store</h3>
<pre>  $store = $jv-&gt;store;
</pre>
<p>Holds a JSON::Validator::Store object that caches the retrieved schemas. This object will be shared amongst different &quot;schema&quot; objects to prevent a schema from having to be downloaded again.</p> <h3>ua</h3>
<p>Proxy attribute for &quot;ua&quot; in JSON::Validator::Store.</p> <h2>METHODS</h2> <h3>bundle</h3>
<p>This method can be used to get a bundled version of &quot;schema&quot;. It will however return a data-structure instead of a new object. See &quot;bundle&quot; in JSON::Validator::Schema for an alternative.</p>

<pre>  # These two lines does the same
  $data = $jv-&gt;bundle;
  $data = $jv-&gt;schema-&gt;bundle-&gt;data;
  # Recommended way
  $schema = $jv-&gt;schema-&gt;bundle;
</pre> <h3>coerce</h3>
<p>This attribute will be used as default value for &quot;coerce&quot; in JSON::Validator::Schema. It is highly recommended to change this directly on the &quot;schema&quot; instead:</p>

<pre>  $jv-&gt;coerce(...);         # Legacy
  $jv-&gt;schema-&gt;coerce(...); # Recommended way
</pre> <h3>get</h3>
<p>Proxy method for &quot;get&quot; in JSON::Validator::Schema.</p> <h3>new</h3>
<pre>  $jv = JSON::Validator-&gt;new(%attributes);
  $jv = JSON::Validator-&gt;new(\%attributes);
</pre>
<p>Creates a new JSON::Validate object.</p> <h3>load_and_validate_schema</h3>
<p>This method will be deprecated in the future. See &quot;errors&quot; in JSON::Validator::Schema and &quot;is_invalid&quot; in JSON::Validator::Schema instead.</p> <h3>schema</h3>
<pre>  $jv     = $jv-&gt;schema($json_or_yaml_string);
  $jv     = $jv-&gt;schema($url);
  $jv     = $jv-&gt;schema(\%schema);
  $jv     = $jv-&gt;schema(JSON::Validator::Joi-&gt;new);
  $jv     = $jv-&gt;schema(JSON::Validator::Schema-&gt;new);
  $schema = $jv-&gt;schema;
</pre>
<p>Used to set a schema from either a data structure or a URL.</p>
<p>$schema will be an instance of JSON::Validator::Schema::Draft4, JSON::Validator::Schema::Draft6 JSON::Validator::Schema::Draft7, JSON::Validator::Schema::Draft201909, JSON::Validator::Schema::OpenAPIv2, JSON::Validator::Schema::OpenAPIv3 or JSON::Validator::Schema.</p>
<p>The $url can take many forms, but needs to point to a text file in the JSON or YAML format.</p>
<ul> <li>file://... <p>A file on disk. Note that it is required to use the &quot;file&quot; scheme if you want to reference absolute paths on your file system.</p> </li> <li>http://... or https://... <p>A web resource will be fetched using the Mojo::UserAgent, stored in &quot;ua&quot;.</p> </li> <li>data://Some::Module/spec.json <p>Will load a given &quot;spec.json&quot; file from &quot;Some::Module&quot; using &quot;data_section&quot; in JSON::Validator::Util.</p> </li> <li>data:///spec.json <p>A &quot;data&quot; URL without a module name will use the current package and search up the call/inheritance tree.</p> </li> <li>Any other URL <p>An URL (without a recognized scheme) will be treated as a path to a file on disk. If the file could not be found on disk and the path starts with &quot;/&quot;, then the will be loaded from the app defined in &quot;ua&quot;. Something like this:</p>  <pre>  $jv-&gt;ua-&gt;server-&gt;app(MyMojoApp-&gt;new);
  $jv-&gt;ua-&gt;get('/any/other/url.json');
    </pre> </li>
</ul> <h3>validate</h3>
<p>Proxy method for &quot;validate&quot; in JSON::Validator::Schema.</p> <h2>SEE ALSO</h2>
<ul> <li>JSON::Validator::Formats <p>JSON::Validator::Formats contains utility functions for validating data types. Could be useful for validating data without loading a schema.</p> </li> <li>JSON::Validator::Schema <p>JSON::Validator::Schema is the base class for JSON::Validator::Schema::Draft4, JSON::Validator::Schema::Draft6 JSON::Validator::Schema::Draft7, JSON::Validator::Schema::Draft201909, JSON::Validator::Schema::OpenAPIv2 or JSON::Validator::Schema::OpenAPIv3.</p> </li> <li>JSON::Validator::Util <p>JSON::Validator::Util contains many useful function when working with schemas.</p> </li> <li>Mojolicious::Plugin::OpenAPI <p>Mojolicious::Plugin::OpenAPI is a plugin for Mojolicious that utilize JSON::Validator and the OpenAPI specification &lt;https://www.openapis.org/&gt; to build routes with input and output validation.</p> </li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2014-2021, Jan Henning Thorsen</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>AUTHORS</h2> <h3>Project Founder</h3>
<p>Jan Henning Thorsen - &quot;jhthorsen@cpan.org&quot;</p> <h3>Contributors</h3>
<ul> <li>Aleksandr Orlenko</li> <li>Alexander Hartmaier</li> <li>Alexander Karelas</li> <li>Bernhard Graf</li> <li>Brad Barden</li> <li>Dagfinn Ilmari Mannsåker</li> <li>Daniel Böhmer</li> <li>David Cantrell</li> <li>Ed J</li> <li>Ere Maijala</li> <li>Fabrizio Gennari</li> <li>Ilya Rassadin</li> <li>Jason Cooper</li> <li>Karen Etheridge</li> <li>Kenichi Ishigaki</li> <li>Kevin M. Goess</li> <li>Kirill Matusov</li> <li>Krasimir Berov</li> <li>Lari Taskula</li> <li>Lee Johnson</li> <li>Martin Renvoize</li> <li>Mattias Päivärinta</li> <li>Michael Jemmeson</li> <li>Michael Schout</li> <li>Mohammad S Anwar</li> <li>Nick Morrott</li> <li>Pierre-Aymeric Masse</li> <li>Roy Storey</li> <li>Russell Jenkins</li> <li>Sebastian Riedel</li> <li>Stephan Hradek</li> <li>Tim Stallard</li> <li>Zoffix Znet</li>
</ul>
