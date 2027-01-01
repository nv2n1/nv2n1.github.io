---
title: "JSON::backportPP(3)"
name: "json-backportpp"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-backportpp/"
description: "JSON::PP – JSON::XS compatible pure-Perl module."
---

<p>JSON::PP – JSON::XS compatible pure-Perl module.</p> <h2>SYNOPSIS</h2>
<pre><code> use JSON::PP;
 # exported functions, they croak on error
 # and expect/generate UTF-8
 $utf8_encoded_json_text = encode_json $perl_hash_or_arrayref;
 $perl_hash_or_arrayref  = decode_json $utf8_encoded_json_text;
 # OO-interface
 $json = JSON::PP-&gt;new-&gt;ascii-&gt;pretty-&gt;allow_nonref;
 
 $pretty_printed_json_text = $json-&gt;encode( $perl_scalar );
 $perl_scalar = $json-&gt;decode( $json_text );
 
 # Note that JSON version 2.0 and above will automatically use
 # JSON::XS or JSON::PP, so you should be able to just:
 
 use JSON;</code></pre><h2>DESCRIPTION</h2>
<p>JSON::PP is a pure perl JSON decoder/encoder, and (almost) compatible to much faster JSON::XS written by Marc Lehmann in C. JSON::PP works as a fallback module when you use JSON module without having installed JSON::XS.</p>
<p>Because of this fallback feature of JSON.pm, JSON::PP tries not to be more JavaScript-friendly than JSON::XS (i.e. not to escape extra characters such as U+2028 and U+2029, etc), in order for you not to lose such JavaScript-friendliness silently when you use JSON.pm and install JSON::XS for speed or by accident. If you need JavaScript-friendly RFC7159-compliant pure perl module, try JSON::Tiny, which is derived from Mojolicious web framework and is also smaller and faster than JSON::PP.</p>
<p>JSON::PP has been in the Perl core since Perl 5.14, mainly for CPAN toolchain modules to parse META.json.</p> <h2>FUNCTIONAL INTERFACE</h2>
<p>This section is taken from JSON::XS almost verbatim. &quot;encode_json&quot; and &quot;decode_json&quot; are exported by default.</p> <h3>encode_json</h3>
<pre>    $json_text = encode_json $perl_scalar
</pre>
<p>Converts the given Perl data structure to a UTF-8 encoded, binary string (that is, the string contains octets only). Croaks on error.</p>
<p>This function call is functionally identical to:</p>

<pre>    $json_text = JSON::PP-&gt;new-&gt;utf8-&gt;encode($perl_scalar)
</pre>
<p>Except being faster.</p> <h3>decode_json</h3>
<pre>    $perl_scalar = decode_json $json_text
</pre>
<p>The opposite of &quot;encode_json&quot;: expects an UTF-8 (binary) string and tries to parse that as an UTF-8 encoded JSON text, returning the resulting reference. Croaks on error.</p>
<p>This function call is functionally identical to:</p>

<pre>    $perl_scalar = JSON::PP-&gt;new-&gt;utf8-&gt;decode($json_text)
</pre>
<p>Except being faster.</p> <h3>JSON::PP::is_bool</h3>
<pre>    $is_boolean = JSON::PP::is_bool($scalar)
</pre>
<p>Returns true if the passed scalar represents either JSON::PP::true or JSON::PP::false, two constants that act like 1 and 0 respectively and are also used to represent JSON &quot;true&quot; and &quot;false&quot; in Perl strings.</p>
<p>On perl 5.36 and above, will also return true when given one of perl's standard boolean values, such as the result of a comparison.</p>
<p>See MAPPING, below, for more information on how JSON values are mapped to Perl.</p> <h2>OBJECT-ORIENTED INTERFACE</h2>
<p>This section is also taken from JSON::XS.</p>
<p>The object oriented interface lets you configure your own encoding or decoding style, within the limits of supported formats.</p> <h3>new</h3>
<pre>    $json = JSON::PP-&gt;new
</pre>
<p>Creates a new JSON::PP object that can be used to de/encode JSON strings. All boolean flags described below are by default <i>disabled</i> (with the exception of &quot;allow_nonref&quot;, which defaults to <i>enabled</i> since version 4.0).</p>
<p>The mutators for flags all return the JSON::PP object again and thus calls can be chained:</p>

<pre>   my $json = JSON::PP-&gt;new-&gt;utf8-&gt;space_after-&gt;encode({a =&gt; [1,2]})
   =&gt; {&quot;a&quot;: [1, 2]}
</pre> <h3>ascii</h3>
<pre>    $json = $json-&gt;ascii([$enable])
    
    $enabled = $json-&gt;get_ascii
</pre>
<p>If $enable is true (or missing), then the &quot;encode&quot; method will not generate characters outside the code range 0..127 (which is ASCII). Any Unicode characters outside that range will be escaped using either a single \uXXXX (BMP characters) or a double \uHHHH\uLLLLL escape sequence, as per RFC4627. The resulting encoded JSON text can be treated as a native Unicode string, an ascii-encoded, latin1-encoded or UTF-8 encoded string, or any other superset of ASCII.</p>
<p>If $enable is false, then the &quot;encode&quot; method will not escape Unicode characters unless required by the JSON syntax or other flags. This results in a faster and more compact format.</p>
<p>See also the section <i>ENCODING/CODESET FLAG NOTES</i> later in this document.</p>
<p>The main use for this flag is to produce JSON texts that can be transmitted over a 7-bit channel, as the encoded JSON texts will not contain any 8 bit characters.</p>

<pre>  JSON::PP-&gt;new-&gt;ascii(1)-&gt;encode([chr 0x10401])
  =&gt; [&quot;\ud801\udc01&quot;]
</pre> <h3>latin1</h3>
<pre>    $json = $json-&gt;latin1([$enable])
    
    $enabled = $json-&gt;get_latin1
</pre>
<p>If $enable is true (or missing), then the &quot;encode&quot; method will encode the resulting JSON text as latin1 (or iso-8859-1), escaping any characters outside the code range 0..255. The resulting string can be treated as a latin1-encoded JSON text or a native Unicode string. The &quot;decode&quot; method will not be affected in any way by this flag, as &quot;decode&quot; by default expects Unicode, which is a strict superset of latin1.</p>
<p>If $enable is false, then the &quot;encode&quot; method will not escape Unicode characters unless required by the JSON syntax or other flags.</p>
<p>See also the section <i>ENCODING/CODESET FLAG NOTES</i> later in this document.</p>
<p>The main use for this flag is efficiently encoding binary data as JSON text, as most octets will not be escaped, resulting in a smaller encoded size. The disadvantage is that the resulting JSON text is encoded in latin1 (and must correctly be treated as such when storing and transferring), a rare encoding for JSON. It is therefore most useful when you want to store data structures known to contain binary data efficiently in files or databases, not when talking to other JSON encoders/decoders.</p>

<pre>  JSON::PP-&gt;new-&gt;latin1-&gt;encode ([&quot;\x{89}\x{abc}&quot;]
  =&gt; [&quot;\x{89}\\u0abc&quot;]    # (perl syntax, U+abc escaped, U+89 not)
</pre> <h3>utf8</h3>
<pre>    $json = $json-&gt;utf8([$enable])
    
    $enabled = $json-&gt;get_utf8
</pre>
<p>If $enable is true (or missing), then the &quot;encode&quot; method will encode the JSON result into UTF-8, as required by many protocols, while the &quot;decode&quot; method expects to be handled an UTF-8-encoded string. Please note that UTF-8-encoded strings do not contain any characters outside the range 0..255, they are thus useful for bytewise/binary I/O. In future versions, enabling this option might enable autodetection of the UTF-16 and UTF-32 encoding families, as described in RFC4627.</p>
<p>If $enable is false, then the &quot;encode&quot; method will return the JSON string as a (non-encoded) Unicode string, while &quot;decode&quot; expects thus a Unicode string. Any decoding or encoding (e.g. to UTF-8 or UTF-16) needs to be done yourself, e.g. using the Encode module.</p>
<p>See also the section <i>ENCODING/CODESET FLAG NOTES</i> later in this document.</p>
<p>Example, output UTF-16BE-encoded JSON:</p>

<pre>  use Encode;
  $jsontext = encode &quot;UTF-16BE&quot;, JSON::PP-&gt;new-&gt;encode ($object);
</pre>
<p>Example, decode UTF-32LE-encoded JSON:</p>

<pre>  use Encode;
  $object = JSON::PP-&gt;new-&gt;decode (decode &quot;UTF-32LE&quot;, $jsontext);
</pre> <h3>pretty</h3>
<pre>    $json = $json-&gt;pretty([$enable])
</pre>
<p>This enables (or disables) all of the &quot;indent&quot;, &quot;space_before&quot; and &quot;space_after&quot; (and in the future possibly more) flags in one call to generate the most readable (or most compact) form possible.</p> <h3>indent</h3>
<pre>    $json = $json-&gt;indent([$enable])
    
    $enabled = $json-&gt;get_indent
</pre>
<p>If $enable is true (or missing), then the &quot;encode&quot; method will use a multiline format as output, putting every array member or object/hash key-value pair into its own line, indenting them properly.</p>
<p>If $enable is false, no newlines or indenting will be produced, and the resulting JSON text is guaranteed not to contain any &quot;newlines&quot;.</p>
<p>This setting has no effect when decoding JSON texts.</p>
<p>The default indent space length is three. You can use &quot;indent_length&quot; to change the length.</p> <h3>space_before</h3>
<pre>    $json = $json-&gt;space_before([$enable])
    
    $enabled = $json-&gt;get_space_before
</pre>
<p>If $enable is true (or missing), then the &quot;encode&quot; method will add an extra optional space before the &quot;:&quot; separating keys from values in JSON objects.</p>
<p>If $enable is false, then the &quot;encode&quot; method will not add any extra space at those places.</p>
<p>This setting has no effect when decoding JSON texts. You will also most likely combine this setting with &quot;space_after&quot;.</p>
<p>Example, space_before enabled, space_after and indent disabled:</p>

<pre>   {&quot;key&quot; :&quot;value&quot;}
</pre> <h3>space_after</h3>
<pre>    $json = $json-&gt;space_after([$enable])
    
    $enabled = $json-&gt;get_space_after
</pre>
<p>If $enable is true (or missing), then the &quot;encode&quot; method will add an extra optional space after the &quot;:&quot; separating keys from values in JSON objects and extra whitespace after the &quot;,&quot; separating key-value pairs and array members.</p>
<p>If $enable is false, then the &quot;encode&quot; method will not add any extra space at those places.</p>
<p>This setting has no effect when decoding JSON texts.</p>
<p>Example, space_before and indent disabled, space_after enabled:</p>

<pre>   {&quot;key&quot;: &quot;value&quot;}
</pre> <h3>relaxed</h3>
<pre>    $json = $json-&gt;relaxed([$enable])
    
    $enabled = $json-&gt;get_relaxed
</pre>
<p>If $enable is true (or missing), then &quot;decode&quot; will accept some extensions to normal JSON syntax (see below). &quot;encode&quot; will not be affected in anyway. <i>Be aware that this option makes you accept invalid</i> <i>JSON texts as if they were valid!</i>. I suggest only to use this option to parse application-specific files written by humans (configuration files, resource files etc.)</p>
<p>If $enable is false (the default), then &quot;decode&quot; will only accept valid JSON texts.</p>
<p>Currently accepted extensions are:</p>
<ul> <li>list items can have an end-comma <p>JSON <i>separates</i> array elements and key-value pairs with commas. This can be annoying if you write JSON texts manually and want to be able to quickly append elements, so this extension accepts comma at the end of such items not just between them:</p>  <pre>   [
      1,
      2, &lt;- this comma not normally allowed
   ]
   {
      &quot;k1&quot;: &quot;v1&quot;,
      &quot;k2&quot;: &quot;v2&quot;, &lt;- this comma not normally allowed
   }
    </pre> </li> <li>shell-style '#'-comments <p>Whenever JSON allows whitespace, shell-style comments are additionally allowed. They are terminated by the first carriage-return or line-feed character, after which more white-space and comments are allowed.</p>  <pre>  [
     1, # this comment not allowed in JSON
        # neither this one...
  ]
    </pre> </li> <li>C-style multiple-line '/* */'-comments (JSON::PP only) <p>Whenever JSON allows whitespace, C-style multiple-line comments are additionally allowed. Everything between &quot;/*&quot; and &quot;*/&quot; is a comment, after which more white-space and comments are allowed.</p>  <pre>  [
     1, /* this comment not allowed in JSON */
        /* neither this one... */
  ]
    </pre> </li> <li>C++-style one-line '//'-comments (JSON::PP only) <p>Whenever JSON allows whitespace, C++-style one-line comments are additionally allowed. They are terminated by the first carriage-return or line-feed character, after which more white-space and comments are allowed.</p>  <pre>  [
     1, // this comment not allowed in JSON
        // neither this one...
  ]
    </pre> </li> <li>literal ASCII TAB characters in strings <p>Literal ASCII TAB characters are now allowed in strings (and treated as &quot;\t&quot;).</p>  <pre>  [
     &quot;Hello\tWorld&quot;,
     &quot;Hello&lt;TAB&gt;World&quot;, # literal &lt;TAB&gt; would not normally be allowed
  ]
    </pre> </li>
</ul> <h3>canonical</h3>
<pre>    $json = $json-&gt;canonical([$enable])
    
    $enabled = $json-&gt;get_canonical
</pre>
<p>If $enable is true (or missing), then the &quot;encode&quot; method will output JSON objects by sorting their keys. This is adding a comparatively high overhead.</p>
<p>If $enable is false, then the &quot;encode&quot; method will output key-value pairs in the order Perl stores them (which will likely change between runs of the same script, and can change even within the same run from 5.18 onwards).</p>
<p>This option is useful if you want the same data structure to be encoded as the same JSON text (given the same overall settings). If it is disabled, the same hash might be encoded differently even if contains the same data, as key-value pairs have no inherent ordering in Perl.</p>
<p>This setting has no effect when decoding JSON texts.</p>
<p>This setting has currently no effect on tied hashes.</p> <h3>allow_nonref</h3>
<pre>    $json = $json-&gt;allow_nonref([$enable])
    
    $enabled = $json-&gt;get_allow_nonref
</pre>
<p>Unlike other boolean options, this opotion is enabled by default beginning with version 4.0.</p>
<p>If $enable is true (or missing), then the &quot;encode&quot; method can convert a non-reference into its corresponding string, number or null JSON value, which is an extension to RFC4627. Likewise, &quot;decode&quot; will accept those JSON values instead of croaking.</p>
<p>If $enable is false, then the &quot;encode&quot; method will croak if it isn't passed an arrayref or hashref, as JSON texts must either be an object or array. Likewise, &quot;decode&quot; will croak if given something that is not a JSON object or array.</p>
<p>Example, encode a Perl scalar as JSON value without enabled &quot;allow_nonref&quot;, resulting in an error:</p>

<pre>   JSON::PP-&gt;new-&gt;allow_nonref(0)-&gt;encode (&quot;Hello, World!&quot;)
   =&gt; hash- or arrayref expected...
</pre> <h3>allow_unknown</h3>
<pre>    $json = $json-&gt;allow_unknown([$enable])
    
    $enabled = $json-&gt;get_allow_unknown
</pre>
<p>If $enable is true (or missing), then &quot;encode&quot; will <i>not</i> throw an exception when it encounters values it cannot represent in JSON (for example, filehandles) but instead will encode a JSON &quot;null&quot; value. Note that blessed objects are not included here and are handled separately by c&lt;allow_blessed&gt;.</p>
<p>If $enable is false (the default), then &quot;encode&quot; will throw an exception when it encounters anything it cannot encode as JSON.</p>
<p>This option does not affect &quot;decode&quot; in any way, and it is recommended to leave it off unless you know your communications partner.</p> <h3>allow_blessed</h3>
<pre>    $json = $json-&gt;allow_blessed([$enable])
    
    $enabled = $json-&gt;get_allow_blessed
</pre>
<p>See &quot;OBJECT SERIALISATION&quot; for details.</p>
<p>If $enable is true (or missing), then the &quot;encode&quot; method will not barf when it encounters a blessed reference that it cannot convert otherwise. Instead, a JSON &quot;null&quot; value is encoded instead of the object.</p>
<p>If $enable is false (the default), then &quot;encode&quot; will throw an exception when it encounters a blessed object that it cannot convert otherwise.</p>
<p>This setting has no effect on &quot;decode&quot;.</p> <h3>convert_blessed</h3>
<pre>    $json = $json-&gt;convert_blessed([$enable])
    
    $enabled = $json-&gt;get_convert_blessed
</pre>
<p>See &quot;OBJECT SERIALISATION&quot; for details.</p>
<p>If $enable is true (or missing), then &quot;encode&quot;, upon encountering a blessed object, will check for the availability of the &quot;TO_JSON&quot; method on the object's class. If found, it will be called in scalar context and the resulting scalar will be encoded instead of the object.</p>
<p>The &quot;TO_JSON&quot; method may safely call die if it wants. If &quot;TO_JSON&quot; returns other blessed objects, those will be handled in the same way. &quot;TO_JSON&quot; must take care of not causing an endless recursion cycle (== crash) in this case. The name of &quot;TO_JSON&quot; was chosen because other methods called by the Perl core (== not by the user of the object) are usually in upper case letters and to avoid collisions with any &quot;to_json&quot; function or method.</p>
<p>If $enable is false (the default), then &quot;encode&quot; will not consider this type of conversion.</p>
<p>This setting has no effect on &quot;decode&quot;.</p> <h3>allow_tags</h3>
<pre>    $json = $json-&gt;allow_tags([$enable])
    $enabled = $json-&gt;get_allow_tags
</pre>
<p>See &quot;OBJECT SERIALISATION&quot; for details.</p>
<p>If $enable is true (or missing), then &quot;encode&quot;, upon encountering a blessed object, will check for the availability of the &quot;FREEZE&quot; method on the object's class. If found, it will be used to serialise the object into a nonstandard tagged JSON value (that JSON decoders cannot decode).</p>
<p>It also causes &quot;decode&quot; to parse such tagged JSON values and deserialise them via a call to the &quot;THAW&quot; method.</p>
<p>If $enable is false (the default), then &quot;encode&quot; will not consider this type of conversion, and tagged JSON values will cause a parse error in &quot;decode&quot;, as if tags were not part of the grammar.</p> <h3>boolean_values</h3>
<pre>    $json-&gt;boolean_values([$false, $true])
    ($false,  $true) = $json-&gt;get_boolean_values
</pre>
<p>By default, JSON booleans will be decoded as overloaded $JSON::PP::false and $JSON::PP::true objects.</p>
<p>With this method you can specify your own boolean values for decoding - on decode, JSON &quot;false&quot; will be decoded as a copy of $false, and JSON &quot;true&quot; will be decoded as $true (&quot;copy&quot; here is the same thing as assigning a value to another variable, i.e. &quot;$copy = $false&quot;).</p>
<p>This is useful when you want to pass a decoded data structure directly to other serialisers like YAML, Data::MessagePack and so on.</p>
<p>Note that this works only when you &quot;decode&quot;. You can set incompatible boolean objects (like boolean), but when you &quot;encode&quot; a data structure with such boolean objects, you still need to enable &quot;convert_blessed&quot; (and add a &quot;TO_JSON&quot; method if necessary).</p>
<p>Calling this method without any arguments will reset the booleans to their default values.</p>
<p>&quot;get_boolean_values&quot; will return both $false and $true values, or the empty list when they are set to the default.</p> <h3>core_bools</h3>
<pre>    $json-&gt;core_bools([$enable]);
</pre>
<p>If $enable is true (or missing), then &quot;decode&quot;, will produce standard perl boolean values. Equivalent to calling:</p>

<pre>    $json-&gt;boolean_values(!!1, !!0)
</pre>
<p>&quot;get_core_bools&quot; will return true if this has been set. On perl 5.36, it will also return true if the boolean values have been set to perl's core booleans using the &quot;boolean_values&quot; method.</p>
<p>The methods &quot;unblessed_bool&quot; and &quot;get_unblessed_bool&quot; are provided as aliases for compatibility with Cpanel::JSON::XS.</p> <h3>filter_json_object</h3>
<pre>    $json = $json-&gt;filter_json_object([$coderef])
</pre>
<p>When $coderef is specified, it will be called from &quot;decode&quot; each time it decodes a JSON object. The only argument is a reference to the newly-created hash. If the code references returns a single scalar (which need not be a reference), this value (or rather a copy of it) is inserted into the deserialised data structure. If it returns an empty list (NOTE: <i>not</i> &quot;undef&quot;, which is a valid scalar), the original deserialised hash will be inserted. This setting can slow down decoding considerably.</p>
<p>When $coderef is omitted or undefined, any existing callback will be removed and &quot;decode&quot; will not change the deserialised hash in any way.</p>
<p>Example, convert all JSON objects into the integer 5:</p>

<pre>   my $js = JSON::PP-&gt;new-&gt;filter_json_object(sub { 5 });
   # returns [5]
   $js-&gt;decode('[{}]');
   # returns 5
   $js-&gt;decode('{&quot;a&quot;:1, &quot;b&quot;:2}');
</pre> <h3>filter_json_single_key_object</h3>
<pre>    $json = $json-&gt;filter_json_single_key_object($key [=&gt; $coderef])
</pre>
<p>Works remotely similar to &quot;filter_json_object&quot;, but is only called for JSON objects having a single key named $key.</p>
<p>This $coderef is called before the one specified via &quot;filter_json_object&quot;, if any. It gets passed the single value in the JSON object. If it returns a single value, it will be inserted into the data structure. If it returns nothing (not even &quot;undef&quot; but the empty list), the callback from &quot;filter_json_object&quot; will be called next, as if no single-key callback were specified.</p>
<p>If $coderef is omitted or undefined, the corresponding callback will be disabled. There can only ever be one callback for a given key.</p>
<p>As this callback gets called less often then the &quot;filter_json_object&quot; one, decoding speed will not usually suffer as much. Therefore, single-key objects make excellent targets to serialise Perl objects into, especially as single-key JSON objects are as close to the type-tagged value concept as JSON gets (it's basically an ID/VALUE tuple). Of course, JSON does not support this in any way, so you need to make sure your data never looks like a serialised Perl hash.</p>
<p>Typical names for the single object key are &quot;__class_whatever__&quot;, or &quot;$__dollars_are_rarely_used__$&quot; or &quot;}ugly_brace_placement&quot;, or even things like &quot;__class_md5sum(classname)__&quot;, to reduce the risk of clashing with real hashes.</p>
<p>Example, decode JSON objects of the form &quot;{ &quot;__widget__&quot; =&gt; &lt;id&gt; }&quot; into the corresponding $WIDGET{&lt;id&gt;} object:</p>

<pre>   # return whatever is in $WIDGET{5}:
   JSON::PP
      -&gt;new
      -&gt;filter_json_single_key_object (__widget__ =&gt; sub {
            $WIDGET{ $_[0] }
         })
      -&gt;decode ('{&quot;__widget__&quot;: 5')
   # this can be used with a TO_JSON method in some &quot;widget&quot; class
   # for serialisation to json:
   sub WidgetBase::TO_JSON {
      my ($self) = @_;
      unless ($self-&gt;{id}) {
         $self-&gt;{id} = ..get..some..id..;
         $WIDGET{$self-&gt;{id}} = $self;
      }
      { __widget__ =&gt; $self-&gt;{id} }
   }
</pre> <h3>shrink</h3>
<pre>    $json = $json-&gt;shrink([$enable])
    
    $enabled = $json-&gt;get_shrink
</pre>
<p>If $enable is true (or missing), the string returned by &quot;encode&quot; will be shrunk (i.e. downgraded if possible).</p>
<p>The actual definition of what shrink does might change in future versions, but it will always try to save space at the expense of time.</p>
<p>If $enable is false, then JSON::PP does nothing.</p> <h3>max_depth</h3>
<pre>    $json = $json-&gt;max_depth([$maximum_nesting_depth])
    
    $max_depth = $json-&gt;get_max_depth
</pre>
<p>Sets the maximum nesting level (default 512) accepted while encoding or decoding. If a higher nesting level is detected in JSON text or a Perl data structure, then the encoder and decoder will stop and croak at that point.</p>
<p>Nesting level is defined by number of hash- or arrayrefs that the encoder needs to traverse to reach a given point or the number of &quot;{&quot; or &quot;[&quot; characters without their matching closing parenthesis crossed to reach a given character in a string.</p>
<p>Setting the maximum depth to one disallows any nesting, so that ensures that the object is only a single hash/object or array.</p>
<p>If no argument is given, the highest possible setting will be used, which is rarely useful.</p>
<p>See &quot;SECURITY CONSIDERATIONS&quot; in JSON::XS for more info on why this is useful.</p> <h3>max_size</h3>
<pre>    $json = $json-&gt;max_size([$maximum_string_size])
    
    $max_size = $json-&gt;get_max_size
</pre>
<p>Set the maximum length a JSON text may have (in bytes) where decoding is being attempted. The default is 0, meaning no limit. When &quot;decode&quot; is called on a string that is longer then this many bytes, it will not attempt to decode the string but throw an exception. This setting has no effect on &quot;encode&quot; (yet).</p>
<p>If no argument is given, the limit check will be deactivated (same as when 0 is specified).</p>
<p>See &quot;SECURITY CONSIDERATIONS&quot; in JSON::XS for more info on why this is useful.</p> <h3>encode</h3>
<pre>    $json_text = $json-&gt;encode($perl_scalar)
</pre>
<p>Converts the given Perl value or data structure to its JSON representation. Croaks on error.</p> <h3>decode</h3>
<pre>    $perl_scalar = $json-&gt;decode($json_text)
</pre>
<p>The opposite of &quot;encode&quot;: expects a JSON text and tries to parse it, returning the resulting simple scalar or reference. Croaks on error.</p> <h3>decode_prefix</h3>
<pre>    ($perl_scalar, $characters) = $json-&gt;decode_prefix($json_text)
</pre>
<p>This works like the &quot;decode&quot; method, but instead of raising an exception when there is trailing garbage after the first JSON object, it will silently stop parsing there and return the number of characters consumed so far.</p>
<p>This is useful if your JSON texts are not delimited by an outer protocol and you need to know where the JSON text ends.</p>

<pre>   JSON::PP-&gt;new-&gt;decode_prefix (&quot;[1] the tail&quot;)
   =&gt; ([1], 3)
</pre> <h2>FLAGS FOR JSON::PP ONLY</h2>
<p>The following flags and properties are for JSON::PP only. If you use any of these, you can't make your application run faster by replacing JSON::PP with JSON::XS. If you need these and also speed boost, you might want to try Cpanel::JSON::XS, a fork of JSON::XS by Reini Urban, which supports some of these (with a different set of incompatibilities). Most of these historical flags are only kept for backward compatibility, and should not be used in a new application.</p> <h3>allow_singlequote</h3>
<pre>    $json = $json-&gt;allow_singlequote([$enable])
    $enabled = $json-&gt;get_allow_singlequote
</pre>
<p>If $enable is true (or missing), then &quot;decode&quot; will accept invalid JSON texts that contain strings that begin and end with single quotation marks. &quot;encode&quot; will not be affected in any way. <i>Be aware that this option makes you accept invalid JSON texts</i> <i>as if they were valid!</i>. I suggest only to use this option to parse application-specific files written by humans (configuration files, resource files etc.)</p>
<p>If $enable is false (the default), then &quot;decode&quot; will only accept valid JSON texts.</p>

<pre>    $json-&gt;allow_singlequote-&gt;decode(qq|{&quot;foo&quot;:'bar'}|);
    $json-&gt;allow_singlequote-&gt;decode(qq|{'foo':&quot;bar&quot;}|);
    $json-&gt;allow_singlequote-&gt;decode(qq|{'foo':'bar'}|);
</pre> <h3>allow_barekey</h3>
<pre>    $json = $json-&gt;allow_barekey([$enable])
    $enabled = $json-&gt;get_allow_barekey
</pre>
<p>If $enable is true (or missing), then &quot;decode&quot; will accept invalid JSON texts that contain JSON objects whose names don't begin and end with quotation marks. &quot;encode&quot; will not be affected in any way. <i>Be aware that this option makes you accept invalid JSON</i> <i>texts as if they were valid!</i>. I suggest only to use this option to parse application-specific files written by humans (configuration files, resource files etc.)</p>
<p>If $enable is false (the default), then &quot;decode&quot; will only accept valid JSON texts.</p>

<pre>    $json-&gt;allow_barekey-&gt;decode(qq|{foo:&quot;bar&quot;}|);
</pre> <h3>allow_bignum</h3>
<pre>    $json = $json-&gt;allow_bignum([$enable])
    $enabled = $json-&gt;get_allow_bignum
</pre>
<p>If $enable is true (or missing), then &quot;decode&quot; will convert big integers Perl cannot handle as integer into Math::BigInt objects and convert floating numbers into Math::BigFloat objects. &quot;encode&quot; will convert &quot;Math::BigInt&quot; and &quot;Math::BigFloat&quot; objects into JSON numbers.</p>

<pre>   $json-&gt;allow_nonref-&gt;allow_bignum;
   $bigfloat = $json-&gt;decode('2.000000000000000000000000001');
   print $json-&gt;encode($bigfloat);
   # =&gt; 2.000000000000000000000000001
</pre>
<p>See also MAPPING.</p> <h3>loose</h3>
<pre>    $json = $json-&gt;loose([$enable])
    $enabled = $json-&gt;get_loose
</pre>
<p>If $enable is true (or missing), then &quot;decode&quot; will accept invalid JSON texts that contain unescaped [\x00-\x1f\x22\x5c] characters. &quot;encode&quot; will not be affected in any way. <i>Be aware that this option makes you accept invalid JSON texts</i> <i>as if they were valid!</i>. I suggest only to use this option to parse application-specific files written by humans (configuration files, resource files etc.)</p>
<p>If $enable is false (the default), then &quot;decode&quot; will only accept valid JSON texts.</p>

<pre>    $json-&gt;loose-&gt;decode(qq|[&quot;abc
                                   def&quot;]|);
</pre> <h3>escape_slash</h3>
<pre>    $json = $json-&gt;escape_slash([$enable])
    $enabled = $json-&gt;get_escape_slash
</pre>
<p>If $enable is true (or missing), then &quot;encode&quot; will explicitly escape <i>slash</i> (solidus; &quot;U+002F&quot;) characters to reduce the risk of XSS (cross site scripting) that may be caused by &quot;&lt;/script&gt;&quot; in a JSON text, with the cost of bloating the size of JSON texts.</p>
<p>This option may be useful when you embed JSON in HTML, but embedding arbitrary JSON in HTML (by some HTML template toolkit or by string interpolation) is risky in general. You must escape necessary characters in correct order, depending on the context.</p>
<p>&quot;decode&quot; will not be affected in any way.</p> <h3>indent_length</h3>
<pre>    $json = $json-&gt;indent_length($number_of_spaces)
    $length = $json-&gt;get_indent_length
</pre>
<p>This option is only useful when you also enable &quot;indent&quot; or &quot;pretty&quot;.</p>
<p>JSON::XS indents with three spaces when you &quot;encode&quot; (if requested by &quot;indent&quot; or &quot;pretty&quot;), and the number cannot be changed. JSON::PP allows you to change/get the number of indent spaces with these mutator/accessor. The default number of spaces is three (the same as JSON::XS), and the acceptable range is from 0 (no indentation; it'd be better to disable indentation by indent(0)) to 15.</p> <h3>sort_by</h3>
<pre>    $json = $json-&gt;sort_by($code_ref)
    $json = $json-&gt;sort_by($subroutine_name)
</pre>
<p>If you just want to sort keys (names) in JSON objects when you &quot;encode&quot;, enable &quot;canonical&quot; option (see above) that allows you to sort object keys alphabetically.</p>
<p>If you do need to sort non-alphabetically for whatever reasons, you can give a code reference (or a subroutine name) to &quot;sort_by&quot;, then the argument will be passed to Perl's &quot;sort&quot; built-in function.</p>
<p>As the sorting is done in the JSON::PP scope, you usually need to prepend &quot;JSON::PP::&quot; to the subroutine name, and the special variables $a and $b used in the subrontine used by &quot;sort&quot; function.</p>
<p>Example:</p>

<pre>   my %ORDER = (id =&gt; 1, class =&gt; 2, name =&gt; 3);
   $json-&gt;sort_by(sub {
       ($ORDER{$JSON::PP::a} // 999) &lt;=&gt; ($ORDER{$JSON::PP::b} // 999)
       or $JSON::PP::a cmp $JSON::PP::b
   });
   print $json-&gt;encode([
       {name =&gt; 'CPAN', id =&gt; 1, href =&gt; 'http://cpan.org'}
   ]);
   # [{&quot;id&quot;:1,&quot;name&quot;:&quot;CPAN&quot;,&quot;href&quot;:&quot;http://cpan.org&quot;}]
</pre>
<p>Note that &quot;sort_by&quot; affects all the plain hashes in the data structure. If you need finer control, &quot;tie&quot; necessary hashes with a module that implements ordered hash (such as Hash::Ordered and Tie::IxHash). &quot;canonical&quot; and &quot;sort_by&quot; don't affect the key order in &quot;tie&quot;d hashes.</p>

<pre>   use Hash::Ordered;
   tie my %hash, 'Hash::Ordered',
       (name =&gt; 'CPAN', id =&gt; 1, href =&gt; 'http://cpan.org');
   print $json-&gt;encode([\%hash]);
   # [{&quot;name&quot;:&quot;CPAN&quot;,&quot;id&quot;:1,&quot;href&quot;:&quot;http://cpan.org&quot;}] # order is kept
</pre> <h2>INCREMENTAL PARSING</h2>
<p>This section is also taken from JSON::XS.</p>
<p>In some cases, there is the need for incremental parsing of JSON texts. While this module always has to keep both JSON text and resulting Perl data structure in memory at one time, it does allow you to parse a JSON stream incrementally. It does so by accumulating text until it has a full JSON object, which it then can decode. This process is similar to using &quot;decode_prefix&quot; to see if a full JSON object is available, but is much more efficient (and can be implemented with a minimum of method calls).</p>
<p>JSON::PP will only attempt to parse the JSON text once it is sure it has enough text to get a decisive result, using a very simple but truly incremental parser. This means that it sometimes won't stop as early as the full parser, for example, it doesn't detect mismatched parentheses. The only thing it guarantees is that it starts decoding as soon as a syntactically valid JSON text has been seen. This means you need to set resource limits (e.g. &quot;max_size&quot;) to ensure the parser will stop parsing in the presence if syntax errors.</p>
<p>The following methods implement this incremental parser.</p> <h3>incr_parse</h3>
<pre>    $json-&gt;incr_parse( [$string] ) # void context
    
    $obj_or_undef = $json-&gt;incr_parse( [$string] ) # scalar context
    
    @obj_or_empty = $json-&gt;incr_parse( [$string] ) # list context
</pre>
<p>This is the central parsing function. It can both append new text and extract objects from the stream accumulated so far (both of these functions are optional).</p>
<p>If $string is given, then this string is appended to the already existing JSON fragment stored in the $json object.</p>
<p>After that, if the function is called in void context, it will simply return without doing anything further. This can be used to add more text in as many chunks as you want.</p>
<p>If the method is called in scalar context, then it will try to extract exactly <i>one</i> JSON object. If that is successful, it will return this object, otherwise it will return &quot;undef&quot;. If there is a parse error, this method will croak just as &quot;decode&quot; would do (one can then use &quot;incr_skip&quot; to skip the erroneous part). This is the most common way of using the method.</p>
<p>And finally, in list context, it will try to extract as many objects from the stream as it can find and return them, or the empty list otherwise. For this to work, there must be no separators (other than whitespace) between the JSON objects or arrays, instead they must be concatenated back-to-back. If an error occurs, an exception will be raised as in the scalar context case. Note that in this case, any previously-parsed JSON texts will be lost.</p>
<p>Example: Parse some JSON arrays/objects in a given string and return them.</p>

<pre>    my @objs = JSON::PP-&gt;new-&gt;incr_parse (&quot;[5][7][1,2]&quot;);
</pre> <h3>incr_text</h3>
<pre>    $lvalue_string = $json-&gt;incr_text
</pre>
<p>This method returns the currently stored JSON fragment as an lvalue, that is, you can manipulate it. This <i>only</i> works when a preceding call to &quot;incr_parse&quot; in <i>scalar context</i> successfully returned an object. Under all other circumstances you must not call this function (I mean it. although in simple tests it might actually work, it <i>will</i> fail under real world conditions). As a special exception, you can also call this method before having parsed anything.</p>
<p>That means you can only use this function to look at or manipulate text before or after complete JSON objects, not while the parser is in the middle of parsing a JSON object.</p>
<p>This function is useful in two cases: a) finding the trailing text after a JSON object or b) parsing multiple JSON objects separated by non-JSON text (such as commas).</p> <h3>incr_skip</h3>
<pre>    $json-&gt;incr_skip
</pre>
<p>This will reset the state of the incremental parser and will remove the parsed text from the input buffer so far. This is useful after &quot;incr_parse&quot; died, in which case the input buffer and incremental parser state is left unchanged, to skip the text parsed so far and to reset the parse state.</p>
<p>The difference to &quot;incr_reset&quot; is that only text until the parse error occurred is removed.</p> <h3>incr_reset</h3>
<pre>    $json-&gt;incr_reset
</pre>
<p>This completely resets the incremental parser, that is, after this call, it will be as if the parser had never parsed anything.</p>
<p>This is useful if you want to repeatedly parse JSON objects and want to ignore any trailing data, which means you have to reset the parser after each successful decode.</p> <h2>MAPPING</h2>
<p>Most of this section is also taken from JSON::XS.</p>
<p>This section describes how JSON::PP maps Perl values to JSON values and vice versa. These mappings are designed to &quot;do the right thing&quot; in most circumstances automatically, preserving round-tripping characteristics (what you put in comes out as something equivalent).</p>
<p>For the more enlightened: note that in the following descriptions, lowercase <i>perl</i> refers to the Perl interpreter, while uppercase <i>Perl</i> refers to the abstract Perl language itself.</p> <h3>JSON -&gt; PERL</h3>
<dl> 
<dt>object</dt> 
<dd>A JSON object becomes a reference to a hash in Perl. No ordering of object keys is preserved (JSON does not preserve object key ordering itself).</dd> 
<dt>array</dt> 
<dd>A JSON array becomes a reference to an array in Perl.</dd> 
<dt>string</dt> 
<dd>A JSON string becomes a string scalar in Perl - Unicode codepoints in JSON are represented by the same codepoints in the Perl string, so no manual decoding is necessary.</dd> 
<dt>number</dt> 
<dd>A JSON number becomes either an integer, numeric (floating point) or string scalar in perl, depending on its range and any fractional parts. On the Perl level, there is no difference between those as Perl handles all the conversion details, but an integer may take slightly less memory and might represent more values exactly than floating point numbers. <p>If the number consists of digits only, JSON::PP will try to represent it as an integer value. If that fails, it will try to represent it as a numeric (floating point) value if that is possible without loss of precision. Otherwise it will preserve the number as a string value (in which case you lose roundtripping ability, as the JSON number will be re-encoded to a JSON string).</p> <p>Numbers containing a fractional or exponential part will always be represented as numeric (floating point) values, possibly at a loss of precision (in which case you might lose perfect roundtripping ability, but the JSON number will still be re-encoded as a JSON number).</p> <p>Note that precision is not accuracy - binary floating point values cannot represent most decimal fractions exactly, and when converting from and to floating point, JSON::PP only guarantees precision up to but not including the least significant bit.</p> <p>When &quot;allow_bignum&quot; is enabled, big integer values and any numeric values will be converted into Math::BigInt and Math::BigFloat objects respectively, without becoming string scalars or losing precision.</p> </dd> 
<dt>true, false</dt> 
<dd>These JSON atoms become &quot;JSON::PP::true&quot; and &quot;JSON::PP::false&quot;, respectively. They are overloaded to act almost exactly like the numbers 1 and 0. You can check whether a scalar is a JSON boolean by using the &quot;JSON::PP::is_bool&quot; function.</dd> 
<dt>null</dt> 
<dd>A JSON null atom becomes &quot;undef&quot; in Perl.</dd> 
<dt>shell-style comments (&quot;# <i>text</i>&quot;)</dt> 
<dd>As a nonstandard extension to the JSON syntax that is enabled by the &quot;relaxed&quot; setting, shell-style comments are allowed. They can start anywhere outside strings and go till the end of the line.</dd> 
<dt>tagged values (&quot;(<i>tag</i>)<i>value</i>&quot;).</dt> 
<dd>Another nonstandard extension to the JSON syntax, enabled with the &quot;allow_tags&quot; setting, are tagged values. In this implementation, the <i>tag</i> must be a perl package/class name encoded as a JSON string, and the <i>value</i> must be a JSON array encoding optional constructor arguments. <p>See &quot;OBJECT SERIALISATION&quot;, below, for details.</p> </dd>
</dl> <h3>PERL -&gt; JSON</h3>
<p>The mapping from Perl to JSON is slightly more difficult, as Perl is a truly typeless language, so we can only guess which JSON type is meant by a Perl value.</p>
<dl> 
<dt>hash references</dt> 
<dd>Perl hash references become JSON objects. As there is no inherent ordering in hash keys (or JSON objects), they will usually be encoded in a pseudo-random order. JSON::PP can optionally sort the hash keys (determined by the <i>canonical</i> flag and/or <i>sort_by</i> property), so the same data structure will serialise to the same JSON text (given same settings and version of JSON::PP), but this incurs a runtime overhead and is only rarely useful, e.g. when you want to compare some JSON text against another for equality.</dd> 
<dt>array references</dt> 
<dd>Perl array references become JSON arrays.</dd> 
<dt>other references</dt> 
<dd>Other unblessed references are generally not allowed and will cause an exception to be thrown, except for references to the integers 0 and 1, which get turned into &quot;false&quot; and &quot;true&quot; atoms in JSON. You can also use &quot;JSON::PP::false&quot; and &quot;JSON::PP::true&quot; to improve readability.  <pre>   to_json [\0, JSON::PP::true]      # yields [false,true]
    </pre> </dd> 
<dt>JSON::PP::true, JSON::PP::false</dt> 
<dd>These special values become JSON true and JSON false values, respectively. You can also use &quot;\1&quot; and &quot;\0&quot; directly if you want.</dd> 
<dt>JSON::PP::null</dt> 
<dd>This special value becomes JSON null.</dd> 
<dt>blessed objects</dt> 
<dd>Blessed objects are not directly representable in JSON, but &quot;JSON::PP&quot; allows various ways of handling objects. See &quot;OBJECT SERIALISATION&quot;, below, for details.</dd> 
<dt>simple scalars</dt> 
<dd>Simple Perl scalars (any scalar that is not a reference) are the most difficult objects to encode: JSON::PP will encode undefined scalars as JSON &quot;null&quot; values, scalars that have last been used in a string context before encoding as JSON strings, and anything else as number value:  <pre>   # dump as number
   encode_json [2]                      # yields [2]
   encode_json [-3.0e17]                # yields [-3e+17]
   my $value = 5; encode_json [$value]  # yields [5]
   # used as string, so dump as string
   print $value;
   encode_json [$value]                 # yields [&quot;5&quot;]
   # undef becomes null
   encode_json [undef]                  # yields [null]
    </pre> <p>You can force the type to be a JSON string by stringifying it:</p>  <pre>   my $x = 3.1; # some variable containing a number
   &quot;$x&quot;;        # stringified
   $x .= &quot;&quot;;    # another, more awkward way to stringify
   print $x;    # perl does it for you, too, quite often
                # (but for older perls)
    </pre> <p>You can force the type to be a JSON number by numifying it:</p>  <pre>   my $x = &quot;3&quot;; # some variable containing a string
   $x += 0;     # numify it, ensuring it will be dumped as a number
   $x *= 1;     # same thing, the choice is yours.
    </pre> <p>You can not currently force the type in other, less obscure, ways.</p> <p>Since version 2.91_01, JSON::PP uses a different number detection logic that converts a scalar that is possible to turn into a number safely. The new logic is slightly faster, and tends to help people who use older perl or who want to encode complicated data structure. However, this may results in a different JSON text from the one JSON::XS encodes (and thus may break tests that compare entire JSON texts). If you do need the previous behavior for compatibility or for finer control, set PERL_JSON_PP_USE_B environmental variable to true before you &quot;use&quot; JSON::PP (or JSON.pm).</p> <p>Note that numerical precision has the same meaning as under Perl (so binary to decimal conversion follows the same rules as in Perl, which can differ to other languages). Also, your perl interpreter might expose extensions to the floating point numbers of your platform, such as infinities or NaN's - these cannot be represented in JSON, and it is an error to pass those in.</p> <p>JSON::PP (and JSON::XS) trusts what you pass to &quot;encode&quot; method (or &quot;encode_json&quot; function) is a clean, validated data structure with values that can be represented as valid JSON values only, because it's not from an external data source (as opposed to JSON texts you pass to &quot;decode&quot; or &quot;decode_json&quot;, which JSON::PP considers tainted and doesn't trust). As JSON::PP doesn't know exactly what you and consumers of your JSON texts want the unexpected values to be (you may want to convert them into null, or to stringify them with or without normalisation (string representation of infinities/NaN may vary depending on platforms), or to croak without conversion), you're advised to do what you and your consumers need before you encode, and also not to numify values that may start with values that look like a number (including infinities/NaN), without validating.</p> </dd>
</dl> <h3>OBJECT SERIALISATION</h3>
<p>As JSON cannot directly represent Perl objects, you have to choose between a pure JSON representation (without the ability to deserialise the object automatically again), and a nonstandard extension to the JSON syntax, tagged values.</p>
<p><i>SERIALISATION</i></p>
<p>What happens when &quot;JSON::PP&quot; encounters a Perl object depends on the &quot;allow_blessed&quot;, &quot;convert_blessed&quot;, &quot;allow_tags&quot; and &quot;allow_bignum&quot; settings, which are used in this order:</p>
<dl> 
<dt>1. &quot;allow_tags&quot; is enabled and the object has a &quot;FREEZE&quot; method.</dt> 
<dd>In this case, &quot;JSON::PP&quot; creates a tagged JSON value, using a nonstandard extension to the JSON syntax. <p>This works by invoking the &quot;FREEZE&quot; method on the object, with the first argument being the object to serialise, and the second argument being the constant string &quot;JSON&quot; to distinguish it from other serialisers.</p> <p>The &quot;FREEZE&quot; method can return any number of values (i.e. zero or more). These values and the paclkage/classname of the object will then be encoded as a tagged JSON value in the following format:</p>  <pre>   (&quot;classname&quot;)[FREEZE return values...]
    </pre> <p>e.g.:</p>  <pre>   (&quot;URI&quot;)[&quot;http://www.google.com/&quot;]
   (&quot;MyDate&quot;)[2013,10,29]
   (&quot;ImageData::JPEG&quot;)[&quot;Z3...VlCg==&quot;]
    </pre> <p>For example, the hypothetical &quot;My::Object&quot; &quot;FREEZE&quot; method might use the objects &quot;type&quot; and &quot;id&quot; members to encode the object:</p>  <pre>   sub My::Object::FREEZE {
      my ($self, $serialiser) = @_;
      ($self-&gt;{type}, $self-&gt;{id})
   }
    </pre> </dd> 
<dt>2. &quot;convert_blessed&quot; is enabled and the object has a &quot;TO_JSON&quot; method.</dt> 
<dd>In this case, the &quot;TO_JSON&quot; method of the object is invoked in scalar context. It must return a single scalar that can be directly encoded into JSON. This scalar replaces the object in the JSON text. <p>For example, the following &quot;TO_JSON&quot; method will convert all URI objects to JSON strings when serialised. The fact that these values originally were URI objects is lost.</p>  <pre>   sub URI::TO_JSON {
      my ($uri) = @_;
      $uri-&gt;as_string
   }
    </pre> </dd> 
<dt>3. &quot;allow_bignum&quot; is enabled and the object is a &quot;Math::BigInt&quot; or &quot;Math::BigFloat&quot;.</dt> 
<dd>The object will be serialised as a JSON number value.</dd> 
<dt>4. &quot;allow_blessed&quot; is enabled.</dt> 
<dd>The object will be serialised as a JSON null value.</dd> 
<dt>5. none of the above</dt> 
<dd>If none of the settings are enabled or the respective methods are missing, &quot;JSON::PP&quot; throws an exception.</dd>
</dl>
<p><i>DESERIALISATION</i></p>
<p>For deserialisation there are only two cases to consider: either nonstandard tagging was used, in which case &quot;allow_tags&quot; decides, or objects cannot be automatically be deserialised, in which case you can use postprocessing or the &quot;filter_json_object&quot; or &quot;filter_json_single_key_object&quot; callbacks to get some real objects our of your JSON.</p>
<p>This section only considers the tagged value case: a tagged JSON object is encountered during decoding and &quot;allow_tags&quot; is disabled, a parse error will result (as if tagged values were not part of the grammar).</p>
<p>If &quot;allow_tags&quot; is enabled, &quot;JSON::PP&quot; will look up the &quot;THAW&quot; method of the package/classname used during serialisation (it will not attempt to load the package as a Perl module). If there is no such method, the decoding will fail with an error.</p>
<p>Otherwise, the &quot;THAW&quot; method is invoked with the classname as first argument, the constant string &quot;JSON&quot; as second argument, and all the values from the JSON array (the values originally returned by the &quot;FREEZE&quot; method) as remaining arguments.</p>
<p>The method must then return the object. While technically you can return any Perl scalar, you might have to enable the &quot;allow_nonref&quot; setting to make that work in all cases, so better return an actual blessed reference.</p>
<p>As an example, let's implement a &quot;THAW&quot; function that regenerates the &quot;My::Object&quot; from the &quot;FREEZE&quot; example earlier:</p>

<pre>   sub My::Object::THAW {
      my ($class, $serialiser, $type, $id) = @_;
      $class-&gt;new (type =&gt; $type, id =&gt; $id)
   }
</pre> <h2>ENCODING/CODESET FLAG NOTES</h2>
<p>This section is taken from JSON::XS.</p>
<p>The interested reader might have seen a number of flags that signify encodings or codesets - &quot;utf8&quot;, &quot;latin1&quot; and &quot;ascii&quot;. There seems to be some confusion on what these do, so here is a short comparison:</p>
<p>&quot;utf8&quot; controls whether the JSON text created by &quot;encode&quot; (and expected by &quot;decode&quot;) is UTF-8 encoded or not, while &quot;latin1&quot; and &quot;ascii&quot; only control whether &quot;encode&quot; escapes character values outside their respective codeset range. Neither of these flags conflict with each other, although some combinations make less sense than others.</p>
<p>Care has been taken to make all flags symmetrical with respect to &quot;encode&quot; and &quot;decode&quot;, that is, texts encoded with any combination of these flag values will be correctly decoded when the same flags are used - in general, if you use different flag settings while encoding vs. when decoding you likely have a bug somewhere.</p>
<p>Below comes a verbose discussion of these flags. Note that a &quot;codeset&quot; is simply an abstract set of character-codepoint pairs, while an encoding takes those codepoint numbers and <i>encodes</i> them, in our case into octets. Unicode is (among other things) a codeset, UTF-8 is an encoding, and ISO-8859-1 (= latin 1) and ASCII are both codesets <i>and</i> encodings at the same time, which can be confusing.</p>
<dl> 
<dt>&quot;utf8&quot; flag disabled</dt> 
<dd>When &quot;utf8&quot; is disabled (the default), then &quot;encode&quot;/&quot;decode&quot; generate and expect Unicode strings, that is, characters with high ordinal Unicode values (&gt; 255) will be encoded as such characters, and likewise such characters are decoded as-is, no changes to them will be done, except &quot;(re-)interpreting&quot; them as Unicode codepoints or Unicode characters, respectively (to Perl, these are the same thing in strings unless you do funny/weird/dumb stuff). <p>This is useful when you want to do the encoding yourself (e.g. when you want to have UTF-16 encoded JSON texts) or when some other layer does the encoding for you (for example, when printing to a terminal using a filehandle that transparently encodes to UTF-8 you certainly do NOT want to UTF-8 encode your data first and have Perl encode it another time).</p> </dd> 
<dt>&quot;utf8&quot; flag enabled</dt> 
<dd>If the &quot;utf8&quot;-flag is enabled, &quot;encode&quot;/&quot;decode&quot; will encode all characters using the corresponding UTF-8 multi-byte sequence, and will expect your input strings to be encoded as UTF-8, that is, no &quot;character&quot; of the input string must have any value &gt; 255, as UTF-8 does not allow that. <p>The &quot;utf8&quot; flag therefore switches between two modes: disabled means you will get a Unicode string in Perl, enabled means you get an UTF-8 encoded octet/binary string in Perl.</p> </dd> 
<dt>&quot;latin1&quot; or &quot;ascii&quot; flags enabled</dt> 
<dd>With &quot;latin1&quot; (or &quot;ascii&quot;) enabled, &quot;encode&quot; will escape characters with ordinal values &gt; 255 (&gt; 127 with &quot;ascii&quot;) and encode the remaining characters as specified by the &quot;utf8&quot; flag. <p>If &quot;utf8&quot; is disabled, then the result is also correctly encoded in those character sets (as both are proper subsets of Unicode, meaning that a Unicode string with all character values &lt; 256 is the same thing as a ISO-8859-1 string, and a Unicode string with all character values &lt; 128 is the same thing as an ASCII string in Perl).</p> <p>If &quot;utf8&quot; is enabled, you still get a correct UTF-8-encoded string, regardless of these flags, just some more characters will be escaped using &quot;\uXXXX&quot; then before.</p> <p>Note that ISO-8859-1-<i>encoded</i> strings are not compatible with UTF-8 encoding, while ASCII-encoded strings are. That is because the ISO-8859-1 encoding is NOT a subset of UTF-8 (despite the ISO-8859-1 <i>codeset</i> being a subset of Unicode), while ASCII is.</p> <p>Surprisingly, &quot;decode&quot; will ignore these flags and so treat all input values as governed by the &quot;utf8&quot; flag. If it is disabled, this allows you to decode ISO-8859-1- and ASCII-encoded strings, as both strict subsets of Unicode. If it is enabled, you can correctly decode UTF-8 encoded strings.</p> <p>So neither &quot;latin1&quot; nor &quot;ascii&quot; are incompatible with the &quot;utf8&quot; flag - they only govern when the JSON output engine escapes a character or not.</p> <p>The main use for &quot;latin1&quot; is to relatively efficiently store binary data as JSON, at the expense of breaking compatibility with most JSON decoders.</p> <p>The main use for &quot;ascii&quot; is to force the output to not contain characters with values &gt; 127, which means you can interpret the resulting string as UTF-8, ISO-8859-1, ASCII, KOI8-R or most about any character set and 8-bit-encoding, and still get the same data structure back. This is useful when your channel for JSON transfer is not 8-bit clean or the encoding might be mangled in between (e.g. in mail), and works because ASCII is a proper subset of most 8-bit and multibyte encodings in use in the world.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Please report bugs on a specific behavior of this module to RT or GitHub issues (preferred):</p>
<p>&lt;https://github.com/makamaka/JSON-PP/issues&gt;</p>
<p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Queue=JSON-PP&gt;</p>
<p>As for new features and requests to change common behaviors, please ask the author of JSON::XS (Marc Lehmann, &lt;schmorp[at]schmorp.de&gt;) first, by email (important!), to keep compatibility among JSON.pm backends.</p>
<p>Generally speaking, if you need something special for you, you are advised to create a new module, maybe based on JSON::Tiny, which is smaller and written in a much cleaner way than this module.</p> <h2>SEE ALSO</h2>
<p>The <i>json_pp</i> command line utility for quick experiments.</p>
<p>JSON::XS, Cpanel::JSON::XS, and JSON::Tiny for faster alternatives. JSON and JSON::MaybeXS for easy migration.</p>
<p>JSON::backportPP::Compat5005 and JSON::backportPP::Compat5006 for older perl users.</p>
<p>RFC4627 (&lt;http://www.ietf.org/rfc/rfc4627.txt&gt;)</p>
<p>RFC7159 (&lt;http://www.ietf.org/rfc/rfc7159.txt&gt;)</p>
<p>RFC8259 (&lt;http://www.ietf.org/rfc/rfc8259.txt&gt;)</p> <h2>AUTHOR</h2>
<p>Makamaka Hannyaharamitu, &lt;makamaka[at]cpan.org&gt;</p> <h2>CURRENT MAINTAINER</h2>
<p>Kenichi Ishigaki, &lt;ishigaki[at]cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2016 by Makamaka Hannyaharamitu</p>
<p>Most of the documentation is taken from JSON::XS by Marc Lehmann</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
