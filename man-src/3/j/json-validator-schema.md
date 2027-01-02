---
title: "JSON::Validator::Schema(3)"
name: "json-validator-schema"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-validator-schema/"
description: "JSON::Validator::Schema – Base class for JSON::Validator schemas"
---

<p>JSON::Validator::Schema – Base class for JSON::Validator schemas</p> <h2>SYNOPSIS</h2>
<h3>Basics</h3><pre><code>  # Create a new schema from a file on disk
  # It is also possible to create the object from JSON::Validator::Schema,
  # but you most likely want to use one of the subclasses.
  my $schema = JSON::Validator::Schema::Draft7-&gt;new('file:///cool/beans.yaml');
  # Validate the schema
  die $schema-&gt;errors-&gt;[0] if $schema-&gt;is_invalid;
  # Validate data
  my @errors = $schema-&gt;validate({some =&gt; 'data'});
  die $errors[0] if @errors;</code></pre><h3>Shared store</h3><pre><code>  my $store = JSON::Validator::Store-&gt;new;
  my $schema = JSON::Validator::Schema::Draft7-&gt;new(store =&gt; $store);
  # Will not fetch the file from web, if the $store has already retrieved
  # the schema
  $schema-&gt;resolve('https://api.example.com/cool/beans.json');</code></pre><h3>Make a new validation class</h3><pre><code>  package JSON::Validator::Schema::SomeSchema;
  use Mojo::Base 'JSON::Validator::Schema';
  has specification =&gt; 'https://api.example.com/my/spec.json#';
  1;</code></pre><h2>DESCRIPTION</h2>
<p>JSON::Validator::Schema is the base class for JSON::Validator::Schema::Draft4, JSON::Validator::Schema::Draft6, JSON::Validator::Schema::Draft7, JSON::Validator::Schema::Draft201909, JSON::Validator::Schema::OpenAPIv2 and JSON::Validator::Schema::OpenAPIv3.</p>
<p>Any of the classes above can be used instead of JSON::Validator if you know which draft/version you are working with up front.</p> <h3>Validation</h3>
<p>JSON::Validator::Schema can both validate user input and the schema itself.</p>
<ul> <li>A JSON::Validator::Schema represents a set of validation rules stored in &quot;data&quot;. The rules stored in the &quot;data&quot; attribute will be used when calling the &quot;validate&quot; method.</li> <li>The input to validate() could be some data from a web request or some other user input. validate() returns a list of JSON::Validator::Error objects, if the user input (input to validate()) contains invalid data.</li> <li>The &quot;errors&quot; and &quot;is_invalid&quot; attributes has nothing to do with user input, meaning it is <i>not</i> relevant for &quot;validate&quot;. These two accessors are used to check if the rules/schema stored in &quot;data&quot; is correct. The validation is performed against the &quot;specification&quot;. This is pretty much the same as:  <pre>  my $jv = JSON::Validator-&gt;new;
  my $draft7 = $jv-&gt;schema('http://json-schema.org/draft-07/schema#')-&gt;schema;
  my $schema = $jv-&gt;schema({name =&gt; {type =&gt; 'string'}})-&gt;schema;
  my @errors = $draft7-&gt;validate($schema-&gt;data);
    </pre> </li>
</ul> <h2>ATTRIBUTES</h2> <h3>errors</h3>
<pre>  $array_ref = $schema-&gt;errors;
</pre>
<p>Holds the errors after checking &quot;data&quot; against &quot;specification&quot;. $array_ref containing no elements means &quot;data&quot; is valid. Each element in the array-ref is a JSON::Validator::Error object.</p>
<p>This attribute is <i>not</i> changed by &quot;validate&quot;. It only reflects if the $schema is valid.</p> <h3>formats</h3>
<pre>  $hash_ref = $schema-&gt;formats;
  $schema   = $schema-&gt;formats(\%hash);
</pre>
<p>Holds a hash-ref, where the keys are supported JSON type &quot;formats&quot;, and the associated values hold code blocks which can validate the given format. A code block should return &quot;undef&quot; on success and an error string on error:</p>

<pre>  sub { return defined $_[0] &amp;&amp; $_[0] eq &quot;42&quot; ? undef : &quot;Not the answer.&quot; };
</pre>
<p>See JSON::Validator::Formats for a list of supported formats.</p> <h3>recursive_data_protection</h3>
<p>The value of this attribute will be copied into the created &quot;schema&quot;. See &quot;recursive_data_protection&quot; in JSON::Validator::Schema for more details.</p> <h3>id</h3>
<pre>  $str    = $schema-&gt;id;
  $schema = $schema-&gt;id($str);
</pre>
<p>Holds the ID for this schema. Usually extracted from &quot;$id&quot; or &quot;id&quot; in &quot;data&quot;.</p> <h3>moniker</h3>
<pre>  $str    = $schema-&gt;moniker;
  $schema = $schema-&gt;moniker(&quot;some_name&quot;);
</pre>
<p>Used to get/set the moniker for the given schema. Will be &quot;draft04&quot; if &quot;specification&quot; points to a JSON Schema draft URL, and fallback to empty string if unable to guess a moniker name.</p>
<p>This attribute will (probably) detect more monikers from a given &quot;specification&quot; or &quot;/id&quot; in the future.</p> <h3>recursive_data_protection</h3>
<pre>  $schema = $schema-&gt;recursive_data_protection($bool);
  $bool   = $schema-&gt;recursive_data_protection;
</pre>
<p>Recursive data protection is active by default, however it can be deactivated by assigning a false value to the &quot;recursive_data_protection&quot; attribute.</p>
<p>Recursive data protection can have a noticeable impact on memory usage when validating large data structures. If you are encountering issues with memory and you can guarantee that you do not have any loops in your data structure then deactivating the recursive data protection may help.</p>
<p>This attribute is EXPERIMENTAL and may change in a future release.</p>
<p><b>Disclaimer: Use at your own risk, if you have any doubt then don't use it</b></p> <h3>specification</h3>
<pre>  $str    = $schema-&gt;specification;
  $schema = $schema-&gt;specification($str);
</pre>
<p>The URL to the specification used when checking for &quot;errors&quot;. Usually extracted from &quot;$schema&quot; or &quot;schema&quot; in &quot;data&quot;.</p> <h3>store</h3>
<pre>  $store = $schema-&gt;store;
</pre>
<p>Holds a JSON::Validator::Store object that caches the retrieved schemas. This object can be shared amongst different schema objects to prevent a schema from having to be downloaded again.</p> <h2>METHODS</h2> <h3>bundle</h3>
<pre>  $bundled = $schema-&gt;bundle;
</pre>
<p>$bundled is a new JSON::Validator::Schema object where none of the &quot;$ref&quot; will point to external resources. This can be useful, if you want to have a bunch of files locally, but hand over a single file to a client.</p>

<pre>  Mojo::File-&gt;new(&quot;client.json&quot;)
    -&gt;spurt(Mojo::JSON::to_json($schema-&gt;bundle-&gt;data));
</pre> <h3>coerce</h3>
<pre>  $schema   = $schema-&gt;coerce('bool,def,num,str');
  $schema   = $schema-&gt;coerce('booleans,defaults,numbers,strings');
  $hash_ref = $schema-&gt;coerce;
</pre>
<p>Set the given type to coerce. Before enabling coercion this module is very strict when it comes to validating types. Example: The string &quot;1&quot; is not the same as the number 1, unless you have &quot;numbers&quot; coercion enabled.</p>
<ul> <li>booleans <p>Will convert what could be interpreted as a boolean (that is, an actual numeric 1 or 0, and the strings &quot;true&quot; and &quot;false&quot;) to a JSON::PP::Boolean object. Note that &quot;foo&quot; is not considered a true value and will fail the validation.</p> </li> <li>defaults <p>Will copy the default value defined in the schema, into the input structure, if the input value is non-existing.</p> <p>Note that support for &quot;default&quot; is currently EXPERIMENTAL, and enabling this might be changed in future versions.</p> </li> <li>numbers <p>Will convert strings that look like numbers, into true numbers. This works for both the &quot;integer&quot; and &quot;number&quot; types.</p> </li> <li>strings <p>Will convert a number into a string. This works for the &quot;string&quot; type.</p> </li>
</ul> <h3>contains</h3>
<p>This method will be removed in a future release.</p> <h3>data</h3>
<pre>  my $hash_ref = $schema-&gt;data;
  my $schema   = $schema-&gt;data($bool);
  my $schema   = $schema-&gt;data($hash_ref);
</pre>
<p>Will set a structure representing the schema. In most cases you want to use &quot;resolve&quot; instead of &quot;data&quot;.</p> <h3>get</h3>
<pre>  my $data = $schema-&gt;get([@json_pointer]);
  my $data = $schema-&gt;get($json_pointer);
  my $data = $schema-&gt;get($json_pointer, sub { my ($data, $json_pointer) = @_; });
</pre>
<p>This method will extract data from &quot;data&quot;, using a $json_pointer - RFC 6901 &lt;http://tools.ietf.org/html/rfc6901&gt;. It can however be used in a more complex way by passing in an array-ref: The array-ref can contain undef() values, will result in extracting any element on that point, regardless of value. In that case a Mojo::Collection will be returned.</p>
<p>A callback can also be given. This callback will be called each time the $json_pointer matches some data, and will pass in the $json_pointer at that place.</p>
<p>In addition if this method &quot;sees&quot; a JSON-Schema $ref on the way, the &quot;$ref&quot; will be followed into any given sub-schema.</p> <h3>is_invalid</h3>
<pre>  my $bool = $schema-&gt;is_invalid;
</pre>
<p>Returns true if the schema in &quot;data&quot; is invalid. Internally this method calls &quot;errors&quot; which will validate &quot;data&quot; against &quot;specification&quot;.</p> <h3>load_and_validate_schema</h3>
<p>This method is unsupported. Use &quot;is_invalid&quot; or &quot;errors&quot; instead.</p> <h3>new</h3>
<pre>  my $schema = JSON::Validator::Schema-&gt;new($data);
  my $schema = JSON::Validator::Schema-&gt;new($data, %attributes);
  my $schema = JSON::Validator::Schema-&gt;new(%attributes);
</pre>
<p>Construct a new JSON::Validator::Schema object. Passing $data as the first argument will cause &quot;resolve&quot; to be called, meaning the constructor might throw an exception if the schema could not be successfully resolved.</p> <h3>resolve</h3>
<pre>  $schema = $schema-&gt;resolve($uri);
  $schema = $schema-&gt;resolve($data);
</pre>
<p>Used to resolve $uri or $data and store the resolved schema in &quot;data&quot;. If $data or $uri contain any &quot;$ref&quot;, then these schemas will be downloaded and resolved as well.</p>
<p>If &quot;data&quot; does not contain an &quot;id&quot; or &quot;$id&quot;, then &quot;id&quot; will be assigned a autogenerated &quot;urn&quot;. This &quot;urn&quot; might be changed in future releases, but should always be the same for the same &quot;data&quot;.</p> <h3>schema</h3>
<p>This method will be removed in a future release.</p> <h3>validate</h3>
<pre>  @errors = $schema-&gt;validate($any);
</pre>
<p>Will validate $any against the schema defined in &quot;data&quot;. Each element in @errors is an JSON::Validator::Error object.</p> <h2>SEE ALSO</h2>
<p>JSON::Validator.</p>
