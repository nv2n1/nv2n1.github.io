---
title: "JSON::Validator::Store(3)"
name: "json-validator-store"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-validator-store/"
description: "JSON::Validator::Store – Load and caching JSON schemas"
---

<p>JSON::Validator::Store – Load and caching JSON schemas</p> <h2>SYNOPSIS</h2>
<pre><code>  use JSON::Validator;
  my $jv = JSON::Validator-&gt;new;
  $jv-&gt;store-&gt;add("urn:uuid:ee564b8a-7a87-4125-8c96-e9f123d6766f" =&gt; {...});
  $jv-&gt;store-&gt;load("http://api.example.com/my/schema.json");</code></pre><h2>DESCRIPTION</h2>
<p>JSON::Validator::Store is a class for loading and caching JSON-Schemas.</p> <h2>ATTRIBUTES</h2> <h3>cache_paths</h3>
<pre>  my $store     = $store-&gt;cache_paths(\@paths);
  my $array_ref = $store-&gt;cache_paths;
</pre>
<p>A list of directories to where cached specifications are stored. Defaults to &quot;JSON_VALIDATOR_CACHE_PATH&quot; environment variable and the specs that is bundled with this distribution.</p>
<p>&quot;JSON_VALIDATOR_CACHE_PATH&quot; can be a list of directories, each separated by &quot;:&quot;.</p>
<p>See &quot;Bundled specifications&quot; in JSON::Validator for more details.</p> <h3>schemas</h3>
<pre>  my $hash_ref = $store-&gt;schemas;
  my $store = $store-&gt;schemas({});
</pre>
<p>Hold the schemas as data structures. The keys are schema &quot;id&quot;.</p> <h3>ua</h3>
<pre>  my $ua    = $store-&gt;ua;
  my $store = $store-&gt;ua(Mojo::UserAgent-&gt;new);
</pre>
<p>Holds a Mojo::UserAgent object, used by &quot;schema&quot; to load a JSON schema from remote location.</p>
<p>The default Mojo::UserAgent will detect proxy settings and have &quot;max_redirects&quot; in Mojo::UserAgent set to 3.</p> <h2>METHODS</h2> <h3>add</h3>
<pre>  my $normalized_id = $store-&gt;add($id =&gt; \%schema);
</pre>
<p>Used to add a schema data structure. Note that $id might not be the same as $normalized_id.</p> <h3>exists</h3>
<pre>  my $normalized_id = $store-&gt;exists($id);
</pre>
<p>Returns a $normalized_id if it is present in the &quot;schemas&quot;.</p> <h3>get</h3>
<pre>  my $schema = $store-&gt;get($normalized_id);
</pre>
<p>Used to retrieve a $schema added by &quot;add&quot; or &quot;load&quot;.</p> <h3>load</h3>
<pre>  my $normalized_id = $store-&gt;load('https://...');
  my $normalized_id = $store-&gt;load('data://main/foo.json');
  my $normalized_id = $store-&gt;load('---\nid: yaml');
  my $normalized_id = $store-&gt;load('{&quot;id&quot;:&quot;yaml&quot;}');
  my $normalized_id = $store-&gt;load(\$text);
  my $normalized_id = $store-&gt;load('/path/to/foo.json');
  my $normalized_id = $store-&gt;load('file:///path/to/foo.json');
  my $normalized_id = $store-&gt;load('/load/from/ua-server-app');
</pre>
<p>Can load a $schema from many different sources. The input can be a string or a string-like object, and the &quot;load&quot; method will try to resolve it in the order listed in above.</p>
<p>Loading schemas from $text will generate an $normalized_id in &quot;schemas&quot; looking like &quot;urn:text:$text_checksum&quot;. This might change in the future!</p>
<p>Loading files from disk will result in a $normalized_id that always start with &quot;file://&quot;.</p>
<p>Loading can also be done with relative path, which will then load from:</p>

<pre>  $store-&gt;ua-&gt;server-&gt;app;
</pre>
<p>This method is EXPERIMENTAL, but unlikely to change significantly.</p> <h3>resolve</h3>
<pre>  $hash_ref = $store-&gt;resolve($url, \%defaults);
</pre>
<p>Takes a $url (can also be a file, urn, ...) with or without a fragment and returns this structure about the schema:</p>

<pre>  {
    base_url =&gt; $str,  # the part before the fragment in the $url
    fragment =&gt; $str,  # fragment part of the $url
    id       =&gt; $str,  # store ID
    root     =&gt; ...,   # the root schema
    schema   =&gt; ...,   # the schema inside &quot;root&quot; if fragment is present
  }
</pre>
<p>This method is EXPERIMENTAL and can change without warning.</p> <h2>SEE ALSO</h2>
<p>JSON::Validator.</p>
