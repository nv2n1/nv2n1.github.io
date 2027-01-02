---
title: "JSON::Validator::URI(3)"
name: "json-validator-uri"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-validator-uri/"
description: "JSON::Validator::URI – Uniform Resource Identifier"
---

<p>JSON::Validator::URI – Uniform Resource Identifier</p> <h2>SYNOPSIS</h2>
<pre><code>  use JSON::Validator::URI;
  my $urn = JSON::Validator::URI-&gt;new('urn:uuid:ee564b8a-7a87-4125-8c96-e9f123d6766f');
  my $url = JSON::Validator::URI-&gt;new('/foo');
  my $url = JSON::Validator::URI-&gt;new('https://mojolicious.org');</code></pre><h2>DESCRIPTION</h2>
<p>JSON::Validator::URI is a class for presenting both URL and URN.</p>
<p>This class is currently EXPERIMENTAL.</p> <h2>EXPORTED FUNCTIONS</h2> <h3>uri</h3>
<pre>  $uri = uri;
  $uri = uri $orig, $base;
</pre>
<p>Returns a new JSON::Validator::URI object from $orig and $base. Both variables can be either a string or a JSON::Validator::URI object.</p> <h2>ATTRIBUTES</h2>
<p>JSON::Validator::URI inherits all attributes from Mojo::URL and implements the following ones.</p> <h3>nid</h3>
<pre>  $str = $uri-&gt;nid;
</pre>
<p>Returns the NID part of a URN. Example &quot;uuid&quot; or &quot;iban&quot;.</p> <h3>nss</h3>
<pre>  $str = $uri-&gt;nss;
</pre>
<p>Returns the NSS part of a URN. Example &quot;6e8bc430-9c3a-11d9-9669-0800200c9a66&quot;.</p> <h2>METHODS</h2>
<p>JSON::Validator::URI inherits all methods from Mojo::URL and implements the following ones.</p> <h3>from_data</h3>
<pre>  $str = $uri-&gt;from_data($data);
</pre>
<p>This method will generate a URN for $data. $data will be serialized using &quot;encode_json&quot; in Mojo::JSON before being used to generate an UUIDv5.</p>
<p>This method is EXPERIMENTAL and subject to change!</p> <h3>parse</h3>
<p>See &quot;parse&quot; in Mojo::URL.</p> <h3>to_abs</h3>
<p>See &quot;to_abs&quot; in Mojo::URL.</p> <h3>to_string</h3>
<p>See &quot;to_string&quot; in Mojo::URL.</p> <h3>to_unsafe_string</h3>
<p>See &quot;to_unsafe_string&quot; in Mojo::URL.</p> <h2>SEE ALSO</h2>
<p>JSON::Validator.</p>
