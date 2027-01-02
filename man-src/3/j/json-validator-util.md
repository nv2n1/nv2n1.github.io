---
title: "JSON::Validator::Util(3)"
name: "json-validator-util"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-validator-util/"
description: "JSON::Validator::Util – Utility functions for JSON::Validator"
---

<p>JSON::Validator::Util – Utility functions for JSON::Validator</p> <h2>DESCRIPTION</h2>
<p>JSON::Validator::Util is a package containing utility functions for JSON::Validator. Each of the &quot;FUNCTIONS&quot; can be imported.</p> <h2>FUNCTIONS</h2> <h3>data_checksum</h3>
<pre>  $str = data_checksum $any;
</pre>
<p>Will create a checksum for any data structure stored in $any.</p> <h3>data_section</h3>
<pre>  $str = data_section &quot;Some::Module&quot;, &quot;file.json&quot;;
  $str = data_section &quot;Some::Module&quot;, &quot;file.json&quot;, {encode =&gt; 'UTF-8'};
</pre>
<p>Same as &quot;data_section&quot; in Mojo::Loader, but will also look up the file in any inherited class.</p> <h3>data_type</h3>
<pre>  $str = data_type $any;
  $str = data_type $any, [@schemas];
  $str = data_type $any, [{type =&gt; &quot;integer&quot;, ...}];
</pre>
<p>Returns the JSON type for $any. $str can be array, boolean, integer, null, number object or string. Note that a list of schemas need to be provided to differentiate between &quot;integer&quot; and &quot;number&quot;.</p> <h3>is_bool</h3>
<pre>  $bool = is_bool $any;
</pre>
<p>Checks if $any looks like a boolean.</p> <h3>is_num</h3>
<pre>  $bool = is_num $any;
</pre>
<p>Checks if $any looks like a number.</p> <h3>is_type</h3>
<pre>  $bool = is_type $any, $class;
  $bool = is_type $any, $type;
</pre>
<p>Checks if $any is a, or inherits from, $class or $type.</p> <h3>negotiate_content_type</h3>
<pre>  $content_type = negotiate_content_type($header, \@content_types);
</pre>
<p>This method can take a &quot;Content-Type&quot; or &quot;Accept&quot; header and find the closest matching content type in @content_types. @content_types can contain wildcards, meaning &quot;*/*&quot; will match anything.</p> <h3>prefix_errors</h3>
<pre>  @errors = prefix_errors $prefix, @errors;
</pre>
<p>Consider this internal for now.</p> <h3>schema_type</h3>
<pre>  $str = schema_type $hash_ref;
  $str = schema_type $hash_ref, $any;
</pre>
<p>Looks at $hash_ref and tries to figure out what kind of type the schema represents. $str can be &quot;array&quot;, &quot;const&quot;, &quot;number&quot;, &quot;object&quot;, &quot;string&quot;, or fallback to empty string if the correct type could not be figured out.</p>
<p>$any can be provided to double check the type, so if $hash_ref describes an &quot;object&quot;, but $any is an array-ref, then $str will become an empty string. Example:</p>

<pre>  # $str = &quot;&quot;;
  $str = schema {additionalProperties =&gt; false}, [];
  # $str = &quot;object&quot;
  $str = schema {additionalProperties =&gt; false};
  $str = schema {additionalProperties =&gt; false}, {};
</pre>
<p>Note that this process is relatively slow, so it will make your validation faster if you specify &quot;type&quot;. Both of the two below is valid, but the one with &quot;type&quot; will be faster.</p>

<pre>  {&quot;type&quot;: &quot;object&quot;, &quot;properties&quot;: {}} # Faster
  {&quot;properties&quot;: {}}                   # Slower
</pre> <h3>str2data</h3>
<pre>  $any = str2data $str;
</pre>
<p>Will try to parse $str as JSON or YAML, and return a data structure.</p> <h2>SEE ALSO</h2>
<p>JSON::Validator.</p>
