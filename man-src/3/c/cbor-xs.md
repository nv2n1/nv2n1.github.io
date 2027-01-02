---
title: "CBOR::XS(3)"
name: "cbor-xs"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cbor-xs/"
description: "CBOR::XS – Concise Binary Object Representation (CBOR, RFC7049)"
---

<p>CBOR::XS – Concise Binary Object Representation (CBOR, RFC7049)</p> <h2>SYNOPSIS</h2>
<pre><code> use CBOR::XS;
 $binary_cbor_data = encode_cbor $perl_value;
 $perl_value       = decode_cbor $binary_cbor_data;
 # OO-interface
 $coder = CBOR::XS-&gt;new;
 $binary_cbor_data = $coder-&gt;encode ($perl_value);
 $perl_value       = $coder-&gt;decode ($binary_cbor_data);
 # prefix decoding
 my $many_cbor_strings = ...;
 while (length $many_cbor_strings) {
    my ($data, $length) = $cbor-&gt;decode_prefix ($many_cbor_strings);
    # data was decoded
    substr $many_cbor_strings, 0, $length, ""; # remove decoded cbor string
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module converts Perl data structures to the Concise Binary Object Representation (CBOR) and vice versa. CBOR is a fast binary serialisation format that aims to use an (almost) superset of the JSON data model, i.e. when you can represent something useful in JSON, you should be able to represent it in CBOR.</p>
<p>In short, CBOR is a faster and quite compact binary alternative to JSON, with the added ability of supporting serialisation of Perl objects. (JSON often compresses better than CBOR though, so if you plan to compress the data later and speed is less important you might want to compare both formats first).</p>
<p>The primary goal of this module is to be <i>correct</i> and the secondary goal is to be <i>fast</i>. To reach the latter goal it was written in C.</p>
<p>To give you a general idea about speed, with texts in the megabyte range, &quot;CBOR::XS&quot; usually encodes roughly twice as fast as Storable or JSON::XS and decodes about 15%-30% faster than those. The shorter the data, the worse Storable performs in comparison.</p>
<p>Regarding compactness, &quot;CBOR::XS&quot;-encoded data structures are usually about 20% smaller than the same data encoded as (compact) JSON or Storable.</p>
<p>In addition to the core CBOR data format, this module implements a number of extensions, to support cyclic and shared data structures (see &quot;allow_sharing&quot; and &quot;allow_cycles&quot;), string deduplication (see &quot;pack_strings&quot;) and scalar references (always enabled).</p>
<p>See MAPPING, below, on how CBOR::XS maps perl values to CBOR values and vice versa.</p> <h2>FUNCTIONAL INTERFACE</h2>
<p>The following convenience methods are provided by this module. They are exported by default:</p>
<dl> 
<dt>$cbor_data = encode_cbor $perl_scalar</dt> 
<dd>Converts the given Perl data structure to CBOR representation. Croaks on error.</dd> 
<dt>$perl_scalar = decode_cbor $cbor_data</dt> 
<dd>The opposite of &quot;encode_cbor&quot;: expects a valid CBOR string to parse, returning the resulting perl scalar. Croaks on error.</dd>
</dl> <h2>OBJECT-ORIENTED INTERFACE</h2>
<p>The object oriented interface lets you configure your own encoding or decoding style, within the limits of supported formats.</p>
<dl> 
<dt>$cbor = new CBOR::XS</dt> 
<dd>Creates a new CBOR::XS object that can be used to de/encode CBOR strings. All boolean flags described below are by default <i>disabled</i>. <p>The mutators for flags all return the CBOR object again and thus calls can be chained:</p>  <pre>   my $cbor = CBOR::XS-&gt;new-&gt;encode ({a =&gt; [1,2]});
    </pre> </dd> 
<dt>$cbor = new_safe CBOR::XS</dt> 
<dd>Create a new, safe/secure CBOR::XS object. This is similar to &quot;new&quot;, but configures the coder object to be safe to use with untrusted data. Currently, this is equivalent to:  <pre>   my $cbor = CBOR::XS
      -&gt;new
      -&gt;validate_utf8
      -&gt;forbid_objects
      -&gt;filter (\&amp;CBOR::XS::safe_filter)
      -&gt;max_size (1e8);
    </pre> <p>But is more future proof (it is better to crash because of a change than to be exploited in other ways).</p> </dd> 
<dt>$cbor = $cbor-&gt;max_depth ([$maximum_nesting_depth])</dt> 
 
<dt>$max_depth = $cbor-&gt;get_max_depth</dt> 
<dd>Sets the maximum nesting level (default 512) accepted while encoding or decoding. If a higher nesting level is detected in CBOR data or a Perl data structure, then the encoder and decoder will stop and croak at that point. <p>Nesting level is defined by number of hash- or arrayrefs that the encoder needs to traverse to reach a given point or the number of &quot;{&quot; or &quot;[&quot; characters without their matching closing parenthesis crossed to reach a given character in a string.</p> <p>Setting the maximum depth to one disallows any nesting, so that ensures that the object is only a single hash/object or array.</p> <p>If no argument is given, the highest possible setting will be used, which is rarely useful.</p> <p>Note that nesting is implemented by recursion in C. The default value has been chosen to be as large as typical operating systems allow without crashing.</p> <p>See &quot;SECURITY CONSIDERATIONS&quot;, below, for more info on why this is useful.</p> </dd> 
<dt>$cbor = $cbor-&gt;max_size ([$maximum_string_size])</dt> 
 
<dt>$max_size = $cbor-&gt;get_max_size</dt> 
<dd>Set the maximum length a CBOR string may have (in bytes) where decoding is being attempted. The default is 0, meaning no limit. When &quot;decode&quot; is called on a string that is longer then this many bytes, it will not attempt to decode the string but throw an exception. This setting has no effect on &quot;encode&quot; (yet). <p>If no argument is given, the limit check will be deactivated (same as when 0 is specified).</p> <p>See &quot;SECURITY CONSIDERATIONS&quot;, below, for more info on why this is useful.</p> </dd> 
<dt>$cbor = $cbor-&gt;allow_unknown ([$enable])</dt> 
 
<dt>$enabled = $cbor-&gt;get_allow_unknown</dt> 
<dd>If $enable is true (or missing), then &quot;encode&quot; will <i>not</i> throw an exception when it encounters values it cannot represent in CBOR (for example, filehandles) but instead will encode a CBOR &quot;error&quot; value. <p>If $enable is false (the default), then &quot;encode&quot; will throw an exception when it encounters anything it cannot encode as CBOR.</p> <p>This option does not affect &quot;decode&quot; in any way, and it is recommended to leave it off unless you know your communications partner.</p> </dd> 
<dt>$cbor = $cbor-&gt;allow_sharing ([$enable])</dt> 
 
<dt>$enabled = $cbor-&gt;get_allow_sharing</dt> 
<dd>If $enable is true (or missing), then &quot;encode&quot; will not double-encode values that have been referenced before (e.g. when the same object, such as an array, is referenced multiple times), but instead will emit a reference to the earlier value. <p>This means that such values will only be encoded once, and will not result in a deep cloning of the value on decode, in decoders supporting the value sharing extension. This also makes it possible to encode cyclic data structures (which need &quot;allow_cycles&quot; to be enabled to be decoded by this module).</p> <p>It is recommended to leave it off unless you know your communication partner supports the value sharing extensions to CBOR (&lt;http://cbor.schmorp.de/value-sharing&gt;), as without decoder support, the resulting data structure might be unusable.</p> <p>Detecting shared values incurs a runtime overhead when values are encoded that have a reference counter larger than one, and might unnecessarily increase the encoded size, as potentially shared values are encoded as shareable whether or not they are actually shared.</p> <p>At the moment, only targets of references can be shared (e.g. scalars, arrays or hashes pointed to by a reference). Weirder constructs, such as an array with multiple &quot;copies&quot; of the <i>same</i> string, which are hard but not impossible to create in Perl, are not supported (this is the same as with Storable).</p> <p>If $enable is false (the default), then &quot;encode&quot; will encode shared data structures repeatedly, unsharing them in the process. Cyclic data structures cannot be encoded in this mode.</p> <p>This option does not affect &quot;decode&quot; in any way - shared values and references will always be decoded properly if present.</p> </dd> 
<dt>$cbor = $cbor-&gt;allow_cycles ([$enable])</dt> 
 
<dt>$enabled = $cbor-&gt;get_allow_cycles</dt> 
<dd>If $enable is true (or missing), then &quot;decode&quot; will happily decode self-referential (cyclic) data structures. By default these will not be decoded, as they need manual cleanup to avoid memory leaks, so code that isn't prepared for this will not leak memory. <p>If $enable is false (the default), then &quot;decode&quot; will throw an error when it encounters a self-referential/cyclic data structure.</p> <p>This option does not affect &quot;encode&quot; in any way - shared values and references will always be encoded properly if present.</p> </dd> 
<dt>$cbor = $cbor-&gt;allow_weak_cycles ([$enable])</dt> 
 
<dt>$enabled = $cbor-&gt;get_allow_weak_cycles</dt> 
<dd>This works like &quot;allow_cycles&quot; in that it allows the resulting data structures to contain cycles, but unlike &quot;allow_cycles&quot;, those cyclic rreferences will be weak. That means that code that recurrsively walks the data structure must be prepared with cycles, but at least not special precautions must be implemented to free these data structures. <p>Only those references leading to actual cycles will be weakened - other references, e.g. when the same hash or arrray is referenced multiple times in an arrray, will be normal references.</p> <p>This option does not affect &quot;encode&quot; in any way - shared values and references will always be encoded properly if present.</p> </dd> 
<dt>$cbor = $cbor-&gt;forbid_objects ([$enable])</dt> 
 
<dt>$enabled = $cbor-&gt;get_forbid_objects</dt> 
<dd>Disables the use of the object serialiser protocol. <p>If $enable is true (or missing), then &quot;encode&quot; will will throw an exception when it encounters perl objects that would be encoded using the perl-object tag (26). When &quot;decode&quot; encounters such tags, it will fall back to the general filter/tagged logic as if this were an unknown tag (by default resulting in a &quot;CBOR::XC::Tagged&quot; object).</p> <p>If $enable is false (the default), then &quot;encode&quot; will use the Types::Serialiser object serialisation protocol to serialise objects into perl-object tags, and &quot;decode&quot; will do the same to decode such tags.</p> <p>See &quot;SECURITY CONSIDERATIONS&quot;, below, for more info on why forbidding this protocol can be useful.</p> </dd> 
<dt>$cbor = $cbor-&gt;pack_strings ([$enable])</dt> 
 
<dt>$enabled = $cbor-&gt;get_pack_strings</dt> 
<dd>If $enable is true (or missing), then &quot;encode&quot; will try not to encode the same string twice, but will instead encode a reference to the string instead. Depending on your data format, this can save a lot of space, but also results in a very large runtime overhead (expect encoding times to be 2-4 times as high as without). <p>It is recommended to leave it off unless you know your communications partner supports the stringref extension to CBOR (&lt;http://cbor.schmorp.de/stringref&gt;), as without decoder support, the resulting data structure might not be usable.</p> <p>If $enable is false (the default), then &quot;encode&quot; will encode strings the standard CBOR way.</p> <p>This option does not affect &quot;decode&quot; in any way - string references will always be decoded properly if present.</p> </dd> 
<dt>$cbor = $cbor-&gt;text_keys ([$enable])</dt> 
 
<dt>$enabled = $cbor-&gt;get_text_keys</dt> 
<dd>If $enabled is true (or missing), then &quot;encode&quot; will encode all perl hash keys as CBOR text strings/UTF-8 string, upgrading them as needed. <p>If $enable is false (the default), then &quot;encode&quot; will encode hash keys normally - upgraded perl strings (strings internally encoded as UTF-8) as CBOR text strings, and downgraded perl strings as CBOR byte strings.</p> <p>This option does not affect &quot;decode&quot; in any way.</p> <p>This option is useful for interoperability with CBOR decoders that don't treat byte strings as a form of text. It is especially useful as Perl gives very little control over hash keys.</p> <p>Enabling this option can be slow, as all downgraded hash keys that are encoded need to be scanned and converted to UTF-8.</p> </dd> 
<dt>$cbor = $cbor-&gt;text_strings ([$enable])</dt> 
 
<dt>$enabled = $cbor-&gt;get_text_strings</dt> 
<dd>This option works similar to &quot;text_keys&quot;, above, but works on all strings (including hash keys), so &quot;text_keys&quot; has no further effect after enabling &quot;text_strings&quot;. <p>If $enabled is true (or missing), then &quot;encode&quot; will encode all perl strings as CBOR text strings/UTF-8 strings, upgrading them as needed.</p> <p>If $enable is false (the default), then &quot;encode&quot; will encode strings normally (but see &quot;text_keys&quot;) - upgraded perl strings (strings internally encoded as UTF-8) as CBOR text strings, and downgraded perl strings as CBOR byte strings.</p> <p>This option does not affect &quot;decode&quot; in any way.</p> <p>This option has similar advantages and disadvantages as &quot;text_keys&quot;. In addition, this option effectively removes the ability to automatically encode byte strings, which might break some &quot;FREEZE&quot; and &quot;TO_CBOR&quot; methods that rely on this.</p> <p>A workaround is to use explicit type casts, which are unaffected by this option.</p> </dd> 
<dt>$cbor = $cbor-&gt;validate_utf8 ([$enable])</dt> 
 
<dt>$enabled = $cbor-&gt;get_validate_utf8</dt> 
<dd>If $enable is true (or missing), then &quot;decode&quot; will validate that elements (text strings) containing UTF-8 data in fact contain valid UTF-8 data (instead of blindly accepting it). This validation obviously takes extra time during decoding. <p>The concept of &quot;valid UTF-8&quot; used is perl's concept, which is a superset of the official UTF-8.</p> <p>If $enable is false (the default), then &quot;decode&quot; will blindly accept UTF-8 data, marking them as valid UTF-8 in the resulting data structure regardless of whether that's true or not.</p> <p>Perl isn't too happy about corrupted UTF-8 in strings, but should generally not crash or do similarly evil things. Extensions might be not so forgiving, so it's recommended to turn on this setting if you receive untrusted CBOR.</p> <p>This option does not affect &quot;encode&quot; in any way - strings that are supposedly valid UTF-8 will simply be dumped into the resulting CBOR string without checking whether that is, in fact, true or not.</p> </dd> 
<dt>$cbor = $cbor-&gt;filter ([$cb-&gt;($tag, $value)])</dt> 
 
<dt>$cb_or_undef = $cbor-&gt;get_filter</dt> 
<dd>Sets or replaces the tagged value decoding filter (when $cb is specified) or clears the filter (if no argument or &quot;undef&quot; is provided). <p>The filter callback is called only during decoding, when a non-enforced tagged value has been decoded (see &quot;TAG HANDLING AND EXTENSIONS&quot; for a list of enforced tags). For specific tags, it's often better to provide a default converter using the %CBOR::XS::FILTER hash (see below).</p> <p>The first argument is the numerical tag, the second is the (decoded) value that has been tagged.</p> <p>The filter function should return either exactly one value, which will replace the tagged value in the decoded data structure, or no values, which will result in default handling, which currently means the decoder creates a &quot;CBOR::XS::Tagged&quot; object to hold the tag and the value.</p> <p>When the filter is cleared (the default state), the default filter function, &quot;CBOR::XS::default_filter&quot;, is used. This function simply looks up the tag in the %CBOR::XS::FILTER hash. If an entry exists it must be a code reference that is called with tag and value, and is responsible for decoding the value. If no entry exists, it returns no values. &quot;CBOR::XS&quot; provides a number of default filter functions already, the the %CBOR::XS::FILTER hash can be freely extended with more.</p> <p>&quot;CBOR::XS&quot; additionally provides an alternative filter function that is supposed to be safe to use with untrusted data (which the default filter might not), called &quot;CBOR::XS::safe_filter&quot;, which works the same as the &quot;default_filter&quot; but uses the %CBOR::XS::SAFE_FILTER variable instead. It is prepopulated with the tag decoding functions that are deemed safe (basically the same as %CBOR::XS::FILTER without all the bignum tags), and can be extended by user code as wlel, although, obviously, one should be very careful about adding decoding functions here, since the expectation is that they are safe to use on untrusted data, after all.</p> <p>Example: decode all tags not handled internally into &quot;CBOR::XS::Tagged&quot; objects, with no other special handling (useful when working with potentially &quot;unsafe&quot; CBOR data).</p>  <pre>   CBOR::XS-&gt;new-&gt;filter (sub { })-&gt;decode ($cbor_data);
    </pre> <p>Example: provide a global filter for tag 1347375694, converting the value into some string form.</p>  <pre>   $CBOR::XS::FILTER{1347375694} = sub {
      my ($tag, $value);
      &quot;tag 1347375694 value $value&quot;
   };
    </pre> <p>Example: provide your own filter function that looks up tags in your own hash:</p>  <pre>   my %my_filter = (
      998347484 =&gt; sub {
         my ($tag, $value);
         &quot;tag 998347484 value $value&quot;
      };
   );
   my $coder = CBOR::XS-&gt;new-&gt;filter (sub {
      &amp;{ $my_filter{$_[0]} or return }
   });
    </pre> <p>Example: use the safe filter function (see &quot;SECURITY CONSIDERATIONS&quot; for more considerations on security).</p>  <pre>   CBOR::XS-&gt;new-&gt;filter (\&amp;CBOR::XS::safe_filter)-&gt;decode ($cbor_data);
    </pre> </dd> 
<dt>$cbor_data = $cbor-&gt;encode ($perl_scalar)</dt> 
<dd>Converts the given Perl data structure (a scalar value) to its CBOR representation.</dd> 
<dt>$perl_scalar = $cbor-&gt;decode ($cbor_data)</dt> 
<dd>The opposite of &quot;encode&quot;: expects CBOR data and tries to parse it, returning the resulting simple scalar or reference. Croaks on error.</dd> 
<dt>($perl_scalar, $octets) = $cbor-&gt;decode_prefix ($cbor_data)</dt> 
<dd>This works like the &quot;decode&quot; method, but instead of raising an exception when there is trailing garbage after the CBOR string, it will silently stop parsing there and return the number of characters consumed so far. <p>This is useful if your CBOR texts are not delimited by an outer protocol and you need to know where the first CBOR string ends amd the next one starts - CBOR strings are self-delimited, so it is possible to concatenate CBOR strings without any delimiters or size fields and recover their data.</p>  <pre>   CBOR::XS-&gt;new-&gt;decode_prefix (&quot;......&quot;)
   =&gt; (&quot;...&quot;, 3)
    </pre> </dd>
</dl> <h3>INCREMENTAL PARSING</h3>
<p>In some cases, there is the need for incremental parsing of JSON texts. While this module always has to keep both CBOR text and resulting Perl data structure in memory at one time, it does allow you to parse a CBOR stream incrementally, using a similar to using &quot;decode_prefix&quot; to see if a full CBOR object is available, but is much more efficient.</p>
<p>It basically works by parsing as much of a CBOR string as possible - if the CBOR data is not complete yet, the parser will remember where it was, to be able to restart when more data has been accumulated. Once enough data is available to either decode a complete CBOR value or raise an error, a real decode will be attempted.</p>
<p>A typical use case would be a network protocol that consists of sending and receiving CBOR-encoded messages. The solution that works with CBOR and about anything else is by prepending a length to every CBOR value, so the receiver knows how many octets to read. More compact (and slightly slower) would be to just send CBOR values back-to-back, as &quot;CBOR::XS&quot; knows where a CBOR value ends, and doesn't need an explicit length.</p>
<p>The following methods help with this:</p>
<dl> 
<dt>@decoded = $cbor-&gt;incr_parse ($buffer)</dt> 
<dd>This method attempts to decode exactly one CBOR value from the beginning of the given $buffer. The value is removed from the $buffer on success. When $buffer doesn't contain a complete value yet, it returns nothing. Finally, when the $buffer doesn't start with something that could ever be a valid CBOR value, it raises an exception, just as &quot;decode&quot; would. In the latter case the decoder state is undefined and must be reset before being able to parse further. <p>This method modifies the $buffer in place. When no CBOR value can be decoded, the decoder stores the current string offset. On the next call, continues decoding at the place where it stopped before. For this to make sense, the $buffer must begin with the same octets as on previous unsuccessful calls.</p> <p>You can call this method in scalar context, in which case it either returns a decoded value or &quot;undef&quot;. This makes it impossible to distinguish between CBOR null values (which decode to &quot;undef&quot;) and an unsuccessful decode, which is often acceptable.</p> </dd> 
<dt>@decoded = $cbor-&gt;incr_parse_multiple ($buffer)</dt> 
<dd>Same as &quot;incr_parse&quot;, but attempts to decode as many CBOR values as possible in one go, instead of at most one. Calls to &quot;incr_parse&quot; and &quot;incr_parse_multiple&quot; can be interleaved.</dd> 
<dt>$cbor-&gt;incr_reset</dt> 
<dd>Resets the incremental decoder. This throws away any saved state, so that subsequent calls to &quot;incr_parse&quot; or &quot;incr_parse_multiple&quot; start to parse a new CBOR value from the beginning of the $buffer again. <p>This method can be called at any time, but it <i>must</i> be called if you want to change your $buffer or there was a decoding error and you want to reuse the $cbor object for future incremental parsings.</p> </dd>
</dl> <h2>MAPPING</h2>
<p>This section describes how CBOR::XS maps Perl values to CBOR values and vice versa. These mappings are designed to &quot;do the right thing&quot; in most circumstances automatically, preserving round-tripping characteristics (what you put in comes out as something equivalent).</p>
<p>For the more enlightened: note that in the following descriptions, lowercase <i>perl</i> refers to the Perl interpreter, while uppercase <i>Perl</i> refers to the abstract Perl language itself.</p> <h3>CBOR -&gt; PERL</h3>
<dl> 
<dt>integers</dt> 
<dd>CBOR integers become (numeric) perl scalars. On perls without 64 bit support, 64 bit integers will be truncated or otherwise corrupted.</dd> 
<dt>byte strings</dt> 
<dd>Byte strings will become octet strings in Perl (the Byte values 0..255 will simply become characters of the same value in Perl).</dd> 
<dt>UTF-8 strings</dt> 
<dd>UTF-8 strings in CBOR will be decoded, i.e. the UTF-8 octets will be decoded into proper Unicode code points. At the moment, the validity of the UTF-8 octets will not be validated - corrupt input will result in corrupted Perl strings.</dd> 
<dt>arrays, maps</dt> 
<dd>CBOR arrays and CBOR maps will be converted into references to a Perl array or hash, respectively. The keys of the map will be stringified during this process.</dd> 
<dt>null</dt> 
<dd>CBOR null becomes &quot;undef&quot; in Perl.</dd> 
<dt>true, false, undefined</dt> 
<dd>These CBOR values become &quot;Types:Serialiser::true&quot;, &quot;Types:Serialiser::false&quot; and &quot;Types::Serialiser::error&quot;, respectively. They are overloaded to act almost exactly like the numbers 1 and 0 (for true and false) or to throw an exception on access (for error). See the Types::Serialiser manpage for details.</dd> 
<dt>tagged values</dt> 
<dd>Tagged items consists of a numeric tag and another CBOR value. <p>See &quot;TAG HANDLING AND EXTENSIONS&quot; and the description of &quot;-&gt;filter&quot; for details on which tags are handled how.</p> </dd> 
<dt>anything else</dt> 
<dd>Anything else (e.g. unsupported simple values) will raise a decoding error.</dd>
</dl> <h3>PERL -&gt; CBOR</h3>
<p>The mapping from Perl to CBOR is slightly more difficult, as Perl is a typeless language. That means this module can only guess which CBOR type is meant by a perl value.</p>
<dl> 
<dt>hash references</dt> 
<dd>Perl hash references become CBOR maps. As there is no inherent ordering in hash keys (or CBOR maps), they will usually be encoded in a pseudo-random order. This order can be different each time a hash is encoded. <p>Currently, tied hashes will use the indefinite-length format, while normal hashes will use the fixed-length format.</p> </dd> 
<dt>array references</dt> 
<dd>Perl array references become fixed-length CBOR arrays.</dd> 
<dt>other references</dt> 
<dd>Other unblessed references will be represented using the indirection tag extension (tag value 22098, &lt;http://cbor.schmorp.de/indirection&gt;). CBOR decoders are guaranteed to be able to decode these values somehow, by either &quot;doing the right thing&quot;, decoding into a generic tagged object, simply ignoring the tag, or something else.</dd> 
<dt>CBOR::XS::Tagged objects</dt> 
<dd>Objects of this type must be arrays consisting of a single &quot;[tag, value]&quot; pair. The (numerical) tag will be encoded as a CBOR tag, the value will be encoded as appropriate for the value. You must use &quot;CBOR::XS::tag&quot; to create such objects.</dd> 
<dt>Types::Serialiser::true, Types::Serialiser::false, Types::Serialiser::error</dt> 
<dd>These special values become CBOR true, CBOR false and CBOR undefined values, respectively.</dd> 
<dt>other blessed objects</dt> 
<dd>Other blessed objects are serialised via &quot;TO_CBOR&quot; or &quot;FREEZE&quot;. See &quot;TAG HANDLING AND EXTENSIONS&quot; for specific classes handled by this module, and &quot;OBJECT SERIALISATION&quot; for generic object serialisation.</dd> 
<dt>simple scalars</dt> 
<dd>Simple Perl scalars (any scalar that is not a reference) are the most difficult objects to encode: CBOR::XS will encode undefined scalars as CBOR null values, scalars that have last been used in a string context before encoding as CBOR strings, and anything else as number value:  <pre>   # dump as number
   encode_cbor [2]                      # yields [2]
   encode_cbor [-3.0e17]                # yields [-3e+17]
   my $value = 5; encode_cbor [$value]  # yields [5]
   # used as string, so dump as string (either byte or text)
   print $value;
   encode_cbor [$value]                 # yields [&quot;5&quot;]
   # undef becomes null
   encode_cbor [undef]                  # yields [null]
    </pre> <p>You can force the type to be a CBOR string by stringifying it:</p>  <pre>   my $x = 3.1; # some variable containing a number
   &quot;$x&quot;;        # stringified
   $x .= &quot;&quot;;    # another, more awkward way to stringify
   print $x;    # perl does it for you, too, quite often
    </pre> <p>You can force whether a string is encoded as byte or text string by using &quot;utf8::upgrade&quot; and &quot;utf8::downgrade&quot; (if &quot;text_strings&quot; is disabled).</p>  <pre>  utf8::upgrade $x;   # encode $x as text string
  utf8::downgrade $x; # encode $x as byte string
    </pre> <p>More options are available, see &quot;TYPE CASTS&quot;, below, and the &quot;text_keys&quot; and &quot;text_strings&quot; options.</p> <p>Perl doesn't define what operations up- and downgrade strings, so if the difference between byte and text is important, you should up- or downgrade your string as late as possible before encoding. You can also force the use of CBOR text strings by using &quot;text_keys&quot; or &quot;text_strings&quot;.</p> <p>You can force the type to be a CBOR number by numifying it:</p>  <pre>   my $x = &quot;3&quot;; # some variable containing a string
   $x += 0;     # numify it, ensuring it will be dumped as a number
   $x *= 1;     # same thing, the choice is yours.
    </pre> <p>You can not currently force the type in other, less obscure, ways. Tell me if you need this capability (but don't forget to explain why it's needed :).</p> <p>Perl values that seem to be integers generally use the shortest possible representation. Floating-point values will use either the IEEE single format if possible without loss of precision, otherwise the IEEE double format will be used. Perls that use formats other than IEEE double to represent numerical values are supported, but might suffer loss of precision.</p> </dd>
</dl> <h3>TYPE CASTS</h3>
<p><b>EXPERIMENTAL</b>: As an experimental extension, &quot;CBOR::XS&quot; allows you to force specific CBOR types to be used when encoding. That allows you to encode types not normally accessible (e.g. half floats) as well as force string types even when &quot;text_strings&quot; is in effect.</p>
<p>Type forcing is done by calling a special &quot;cast&quot; function which keeps a copy of the value and returns a new value that can be handed over to any CBOR encoder function.</p>
<p>The following casts are currently available (all of which are unary operators, that is, have a prototype of &quot;$&quot;):</p>
<dl> 
<dt>CBOR::XS::as_int $value</dt> 
<dd>Forces the value to be encoded as some form of (basic, not bignum) integer type.</dd> 
<dt>CBOR::XS::as_text $value</dt> 
<dd>Forces the value to be encoded as (UTF-8) text values.</dd> 
<dt>CBOR::XS::as_bytes $value</dt> 
<dd>Forces the value to be encoded as a (binary) string value. <p>Example: encode a perl string as binary even though &quot;text_strings&quot; is in effect.</p>  <pre>   CBOR::XS-&gt;new-&gt;text_strings-&gt;encode ([4, &quot;text&quot;, CBOR::XS::bytes &quot;bytevalue&quot;]);
    </pre> </dd> 
<dt>CBOR::XS::as_bool $value</dt> 
<dd>Converts a Perl boolean (which can be any kind of scalar) into a CBOR boolean. Strictly the same, but shorter to write, than:  <pre>   $value ? Types::Serialiser::true : Types::Serialiser::false
    </pre> </dd> 
<dt>CBOR::XS::as_float16 $value</dt> 
<dd>Forces half-float (IEEE 754 binary16) encoding of the given value.</dd> 
<dt>CBOR::XS::as_float32 $value</dt> 
<dd>Forces single-float (IEEE 754 binary32) encoding of the given value.</dd> 
<dt>CBOR::XS::as_float64 $value</dt> 
<dd>Forces double-float (IEEE 754 binary64) encoding of the given value.</dd> 
<dt>CBOR::XS::as_cbor $cbor_text</dt> 
<dd>Not a type cast per-se, this type cast forces the argument to be encoded as-is. This can be used to embed pre-encoded CBOR data. <p>Note that no checking on the validity of the $cbor_text is done - it's the callers responsibility to correctly encode values.</p> </dd> 
<dt>CBOR::XS::as_map [key =&gt; value...]</dt> 
<dd>Treat the array reference as key value pairs and output a CBOR map. This allows you to generate CBOR maps with arbitrary key types (or, if you don't care about semantics, duplicate keys or pairs in a custom order), which is otherwise hard to do with Perl. <p>The single argument must be an array reference with an even number of elements.</p> <p>Note that only the reference to the array is copied, the array itself is not. Modifications done to the array before calling an encoding function will be reflected in the encoded output.</p> <p>Example: encode a CBOR map with a string and an integer as keys.</p>  <pre>   encode_cbor CBOR::XS::as_map [string =&gt; &quot;value&quot;, 5 =&gt; &quot;value&quot;]
    </pre> </dd>
</dl> <h3>OBJECT SERIALISATION</h3>
<p>This module implements both a CBOR-specific and the generic Types::Serialier object serialisation protocol. The following subsections explain both methods.</p>
<p><i>ENCODING</i></p>
<p>This module knows two way to serialise a Perl object: The CBOR-specific way, and the generic way.</p>
<p>Whenever the encoder encounters a Perl object that it cannot serialise directly (most of them), it will first look up the &quot;TO_CBOR&quot; method on it.</p>
<p>If it has a &quot;TO_CBOR&quot; method, it will call it with the object as only argument, and expects exactly one return value, which it will then substitute and encode it in the place of the object.</p>
<p>Otherwise, it will look up the &quot;FREEZE&quot; method. If it exists, it will call it with the object as first argument, and the constant string &quot;CBOR&quot; as the second argument, to distinguish it from other serialisers.</p>
<p>The &quot;FREEZE&quot; method can return any number of values (i.e. zero or more). These will be encoded as CBOR perl object, together with the classname.</p>
<p>These methods <i>MUST NOT</i> change the data structure that is being serialised. Failure to comply to this can result in memory corruption - and worse.</p>
<p>If an object supports neither &quot;TO_CBOR&quot; nor &quot;FREEZE&quot;, encoding will fail with an error.</p>
<p><i>DECODING</i></p>
<p>Objects encoded via &quot;TO_CBOR&quot; cannot (normally) be automatically decoded, but objects encoded via &quot;FREEZE&quot; can be decoded using the following protocol:</p>
<p>When an encoded CBOR perl object is encountered by the decoder, it will look up the &quot;THAW&quot; method, by using the stored classname, and will fail if the method cannot be found.</p>
<p>After the lookup it will call the &quot;THAW&quot; method with the stored classname as first argument, the constant string &quot;CBOR&quot; as second argument, and all values returned by &quot;FREEZE&quot; as remaining arguments.</p>
<p><i>EXAMPLES</i></p>
<p>Here is an example &quot;TO_CBOR&quot; method:</p>

<pre>   sub My::Object::TO_CBOR {
      my ($obj) = @_;
      [&quot;this is a serialised My::Object object&quot;, $obj-&gt;{id}]
   }
</pre>
<p>When a &quot;My::Object&quot; is encoded to CBOR, it will instead encode a simple array with two members: a string, and the &quot;object id&quot;. Decoding this CBOR string will yield a normal perl array reference in place of the object.</p>
<p>A more useful and practical example would be a serialisation method for the URI module. CBOR has a custom tag value for URIs, namely 32:</p>

<pre>  sub URI::TO_CBOR {
     my ($self) = @_;
     my $uri = &quot;$self&quot;; # stringify uri
     utf8::upgrade $uri; # make sure it will be encoded as UTF-8 string
     CBOR::XS::tag 32, &quot;$_[0]&quot;
  }
</pre>
<p>This will encode URIs as a UTF-8 string with tag 32, which indicates an URI.</p>
<p>Decoding such an URI will not (currently) give you an URI object, but instead a CBOR::XS::Tagged object with tag number 32 and the string - exactly what was returned by &quot;TO_CBOR&quot;.</p>
<p>To serialise an object so it can automatically be deserialised, you need to use &quot;FREEZE&quot; and &quot;THAW&quot;. To take the URI module as example, this would be a possible implementation:</p>

<pre>   sub URI::FREEZE {
      my ($self, $serialiser) = @_;
      &quot;$self&quot; # encode url string
   }
   sub URI::THAW {
      my ($class, $serialiser, $uri) = @_;
      $class-&gt;new ($uri)
   }
</pre>
<p>Unlike &quot;TO_CBOR&quot;, multiple values can be returned by &quot;FREEZE&quot;. For example, a &quot;FREEZE&quot; method that returns &quot;type&quot;, &quot;id&quot; and &quot;variant&quot; values would cause an invocation of &quot;THAW&quot; with 5 arguments:</p>

<pre>   sub My::Object::FREEZE {
      my ($self, $serialiser) = @_;
      ($self-&gt;{type}, $self-&gt;{id}, $self-&gt;{variant})
   }
   sub My::Object::THAW {
      my ($class, $serialiser, $type, $id, $variant) = @_;
      $class-&lt;new (type =&gt; $type, id =&gt; $id, variant =&gt; $variant)
   }
</pre> <h2>MAGIC HEADER</h2>
<p>There is no way to distinguish CBOR from other formats programmatically. To make it easier to distinguish CBOR from other formats, the CBOR specification has a special &quot;magic string&quot; that can be prepended to any CBOR string without changing its meaning.</p>
<p>This string is available as $CBOR::XS::MAGIC. This module does not prepend this string to the CBOR data it generates, but it will ignore it if present, so users can prepend this string as a &quot;file type&quot; indicator as required.</p> <h2>THE CBOR::XS::Tagged CLASS</h2>
<p>CBOR has the concept of tagged values - any CBOR value can be tagged with a numeric 64 bit number, which are centrally administered.</p>
<p>&quot;CBOR::XS&quot; handles a few tags internally when en- or decoding. You can also create tags yourself by encoding &quot;CBOR::XS::Tagged&quot; objects, and the decoder will create &quot;CBOR::XS::Tagged&quot; objects itself when it hits an unknown tag.</p>
<p>These objects are simply blessed array references - the first member of the array being the numerical tag, the second being the value.</p>
<p>You can interact with &quot;CBOR::XS::Tagged&quot; objects in the following ways:</p>
<dl> 
<dt>$tagged = CBOR::XS::tag $tag, $value</dt> 
<dd>This function(!) creates a new &quot;CBOR::XS::Tagged&quot; object using the given $tag (0..2**64-1) to tag the given $value (which can be any Perl value that can be encoded in CBOR, including serialisable Perl objects and &quot;CBOR::XS::Tagged&quot; objects).</dd> 
<dt>$tagged-&gt;[0]</dt> 
 
<dt>$tagged-&gt;[0] = $new_tag</dt> 
 
<dt>$tag = $tagged-&gt;tag</dt> 
 
<dt>$new_tag = $tagged-&gt;tag ($new_tag)</dt> 
<dd>Access/mutate the tag.</dd> 
<dt>$tagged-&gt;[1]</dt> 
 
<dt>$tagged-&gt;[1] = $new_value</dt> 
 
<dt>$value = $tagged-&gt;value</dt> 
 
<dt>$new_value = $tagged-&gt;value ($new_value)</dt> 
<dd>Access/mutate the tagged value.</dd>
</dl> <h3>EXAMPLES</h3>
<p>Here are some examples of &quot;CBOR::XS::Tagged&quot; uses to tag objects.</p>
<p>You can look up CBOR tag value and emanings in the IANA registry at &lt;http://www.iana.org/assignments/cbor-tags/cbor-tags.xhtml&gt;.</p>
<p>Prepend a magic header ($CBOR::XS::MAGIC):</p>

<pre>   my $cbor = encode_cbor CBOR::XS::tag 55799, $value;
   # same as:
   my $cbor = $CBOR::XS::MAGIC . encode_cbor $value;
</pre>
<p>Serialise some URIs and a regex in an array:</p>

<pre>   my $cbor = encode_cbor [
      (CBOR::XS::tag 32, &quot;http://www.nethype.de/&quot;),
      (CBOR::XS::tag 32, &quot;http://software.schmorp.de/&quot;),
      (CBOR::XS::tag 35, &quot;^[Pp][Ee][Rr][lL]\$&quot;),
   ];
</pre>
<p>Wrap CBOR data in CBOR:</p>

<pre>   my $cbor_cbor = encode_cbor
      CBOR::XS::tag 24,
         encode_cbor [1, 2, 3];
</pre> <h2>TAG HANDLING AND EXTENSIONS</h2>
<p>This section describes how this module handles specific tagged values and extensions. If a tag is not mentioned here and no additional filters are provided for it, then the default handling applies (creating a CBOR::XS::Tagged object on decoding, and only encoding the tag when explicitly requested).</p>
<p>Tags not handled specifically are currently converted into a CBOR::XS::Tagged object, which is simply a blessed array reference consisting of the numeric tag value followed by the (decoded) CBOR value.</p>
<p>Future versions of this module reserve the right to special case additional tags (such as base64url).</p> <h3>ENFORCED TAGS</h3>
<p>These tags are always handled when decoding, and their handling cannot be overridden by the user.</p>
<dl> 
<dt>26 (perl-object, &lt;http://cbor.schmorp.de/perl-object&gt;)</dt> 
<dd>These tags are automatically created (and decoded) for serialisable objects using the &quot;FREEZE/THAW&quot; methods (the Types::Serialier object serialisation protocol). See &quot;OBJECT SERIALISATION&quot; for details.</dd> 
<dt>28, 29 (shareable, sharedref, &lt;http://cbor.schmorp.de/value-sharing&gt;)</dt> 
<dd>These tags are automatically decoded when encountered (and they do not result in a cyclic data structure, see &quot;allow_cycles&quot;), resulting in shared values in the decoded object. They are only encoded, however, when &quot;allow_sharing&quot; is enabled. <p>Not all shared values can be successfully decoded: values that reference themselves will <i>currently</i> decode as &quot;undef&quot; (this is not the same as a reference pointing to itself, which will be represented as a value that contains an indirect reference to itself - these will be decoded properly).</p> <p>Note that considerably more shared value data structures can be decoded than will be encoded - currently, only values pointed to by references will be shared, others will not. While non-reference shared values can be generated in Perl with some effort, they were considered too unimportant to be supported in the encoder. The decoder, however, will decode these values as shared values.</p> </dd> 
<dt>256, 25 (stringref-namespace, stringref, &lt;http://cbor.schmorp.de/stringref&gt;)</dt> 
<dd>These tags are automatically decoded when encountered. They are only encoded, however, when &quot;pack_strings&quot; is enabled.</dd> 
<dt>22098 (indirection, &lt;http://cbor.schmorp.de/indirection&gt;)</dt> 
<dd>This tag is automatically generated when a reference are encountered (with the exception of hash and array references). It is converted to a reference when decoding.</dd> 
<dt>55799 (self-describe CBOR, RFC 7049)</dt> 
<dd>This value is not generated on encoding (unless explicitly requested by the user), and is simply ignored when decoding.</dd>
</dl> <h3>NON-ENFORCED TAGS</h3>
<p>These tags have default filters provided when decoding. Their handling can be overridden by changing the %CBOR::XS::FILTER entry for the tag, or by providing a custom &quot;filter&quot; callback when decoding.</p>
<p>When they result in decoding into a specific Perl class, the module usually provides a corresponding &quot;TO_CBOR&quot; method as well.</p>
<p>When any of these need to load additional modules that are not part of the perl core distribution (e.g. URI), it is (currently) up to the user to provide these modules. The decoding usually fails with an exception if the required module cannot be loaded.</p>
<dl> 
<dt>0, 1 (date/time string, seconds since the epoch)</dt> 
<dd>These tags are decoded into Time::Piece objects. The corresponding &quot;Time::Piece::TO_CBOR&quot; method always encodes into tag 1 values currently. <p>The Time::Piece API is generally surprisingly bad, and fractional seconds are only accidentally kept intact, so watch out. On the plus side, the module comes with perl since 5.10, which has to count for something.</p> </dd> 
<dt>2, 3 (positive/negative bignum)</dt> 
<dd>These tags are decoded into Math::BigInt objects. The corresponding &quot;Math::BigInt::TO_CBOR&quot; method encodes &quot;small&quot; bigints into normal CBOR integers, and others into positive/negative CBOR bignums.</dd> 
<dt>4, 5, 264, 265 (decimal fraction/bigfloat)</dt> 
<dd>Both decimal fractions and bigfloats are decoded into Math::BigFloat objects. The corresponding &quot;Math::BigFloat::TO_CBOR&quot; method <i>always</i> encodes into a decimal fraction (either tag 4 or 264). <p>NaN and infinities are not encoded properly, as they cannot be represented in CBOR.</p> <p>See &quot;BIGNUM SECURITY CONSIDERATIONS&quot; for more info.</p> </dd> 
<dt>30 (rational numbers)</dt> 
<dd>These tags are decoded into Math::BigRat objects. The corresponding &quot;Math::BigRat::TO_CBOR&quot; method encodes rational numbers with denominator 1 via their numerator only, i.e., they become normal integers or &quot;bignums&quot;. <p>See &quot;BIGNUM SECURITY CONSIDERATIONS&quot; for more info.</p> </dd> 
<dt>21, 22, 23 (expected later JSON conversion)</dt> 
<dd>CBOR::XS is not a CBOR-to-JSON converter, and will simply ignore these tags.</dd> 
<dt>32 (URI)</dt> 
<dd>These objects decode into URI objects. The corresponding &quot;URI::TO_CBOR&quot; method again results in a CBOR URI value.</dd>
</dl> <h2>CBOR and JSON</h2>
<p>CBOR is supposed to implement a superset of the JSON data model, and is, with some coercion, able to represent all JSON texts (something that other &quot;binary JSON&quot; formats such as BSON generally do not support).</p>
<p>CBOR implements some extra hints and support for JSON interoperability, and the spec offers further guidance for conversion between CBOR and JSON. None of this is currently implemented in CBOR, and the guidelines in the spec do not result in correct round-tripping of data. If JSON interoperability is improved in the future, then the goal will be to ensure that decoded JSON data will round-trip encoding and decoding to CBOR intact.</p> <h2>SECURITY CONSIDERATIONS</h2>
<p>Tl;dr... if you want to decode or encode CBOR from untrusted sources, you should start with a coder object created via &quot;new_safe&quot; (which implements the mitigations explained below):</p>

<pre>   my $coder = CBOR::XS-&gt;new_safe;
   my $data = $coder-&gt;decode ($cbor_text);
   my $cbor = $coder-&gt;encode ($data);
</pre>
<p>Longer version: When you are using CBOR in a protocol, talking to untrusted potentially hostile creatures requires some thought:</p>
<dl> 
<dt>Security of the CBOR decoder itself</dt> 
<dd>First and foremost, your CBOR decoder should be secure, that is, should not have any buffer overflows or similar bugs that could potentially be exploited. Obviously, this module should ensure that and I am trying hard on making that true, but you never know.</dd> 
<dt>CBOR::XS can invoke almost arbitrary callbacks during decoding</dt> 
<dd>CBOR::XS supports object serialisation - decoding CBOR can cause calls to <i>any</i> &quot;THAW&quot; method in <i>any</i> package that exists in your process (that is, CBOR::XS will not try to load modules, but any existing &quot;THAW&quot; method or function can be called, so they all have to be secure). <p>Less obviously, it will also invoke &quot;TO_CBOR&quot; and &quot;FREEZE&quot; methods - even if all your &quot;THAW&quot; methods are secure, encoding data structures from untrusted sources can invoke those and trigger bugs in those.</p> <p>So, if you are not sure about the security of all the modules you have loaded (you shouldn't), you should disable this part using &quot;forbid_objects&quot; or using &quot;new_safe&quot;.</p> </dd> 
<dt>CBOR can be extended with tags that call library code</dt> 
<dd>CBOR can be extended with tags, and &quot;CBOR::XS&quot; has a registry of conversion functions for many existing tags that can be extended via third-party modules (see the &quot;filter&quot; method). <p>If you don't trust these, you should configure the &quot;safe&quot; filter function, &quot;CBOR::XS::safe_filter&quot; (&quot;new_safe&quot; does this), which by default only includes conversion functions that are considered &quot;safe&quot; by the author (but again, they can be extended by third party modules).</p> <p>Depending on your level of paranoia, you can use the &quot;safe&quot; filter:</p>  <pre>   $cbor-&gt;filter (\&amp;CBOR::XS::safe_filter);
    </pre> <p>... your own filter...</p>  <pre>   $cbor-&gt;filter (sub { ... do your stuffs here ... });
    </pre> <p>... or even no filter at all, disabling all tag decoding:</p>  <pre>   $cbor-&gt;filter (sub { });
    </pre> <p>This is never a problem for encoding, as the tag mechanism only exists in CBOR texts.</p> </dd> 
<dt>Resource-starving attacks: object memory usage</dt> 
<dd>You need to avoid resource-starving attacks. That means you should limit the size of CBOR data you accept, or make sure then when your resources run out, that's just fine (e.g. by using a separate process that can crash safely). The size of a CBOR string in octets is usually a good indication of the size of the resources required to decode it into a Perl structure. While CBOR::XS can check the size of the CBOR text (using &quot;max_size&quot; - done by &quot;new_safe&quot;), it might be too late when you already have it in memory, so you might want to check the size before you accept the string. <p>As for encoding, it is possible to construct data structures that are relatively small but result in large CBOR texts (for example by having an array full of references to the same big data structure, which will all be deep-cloned during encoding by default). This is rarely an actual issue (and the worst case is still just running out of memory), but you can reduce this risk by using &quot;allow_sharing&quot;.</p> </dd> 
<dt>Resource-starving attacks: stack overflows</dt> 
<dd>CBOR::XS recurses using the C stack when decoding objects and arrays. The C stack is a limited resource: for instance, on my amd64 machine with 8MB of stack size I can decode around 180k nested arrays but only 14k nested CBOR objects (due to perl itself recursing deeply on croak to free the temporary). If that is exceeded, the program crashes. To be conservative, the default nesting limit is set to 512. If your process has a smaller stack, you should adjust this setting accordingly with the &quot;max_depth&quot; method.</dd> 
<dt>Resource-starving attacks: CPU en-/decoding complexity</dt> 
<dd>CBOR::XS will use the Math::BigInt, Math::BigFloat and Math::BigRat libraries to represent encode/decode bignums. These can be very slow (as in, centuries of CPU time) and can even crash your program (and are generally not very trustworthy). See the next section on bignum security for details.</dd> 
<dt>Data breaches: leaking information in error messages</dt> 
<dd>CBOR::XS might leak contents of your Perl data structures in its error messages, so when you serialise sensitive information you might want to make sure that exceptions thrown by CBOR::XS will not end up in front of untrusted eyes.</dd> 
<dt>Something else...</dt> 
<dd>Something else could bomb you, too, that I forgot to think of. In that case, you get to keep the pieces. I am always open for hints, though...</dd>
</dl> <h2>BIGNUM SECURITY CONSIDERATIONS</h2>
<p>CBOR::XS provides a &quot;TO_CBOR&quot; method for both Math::BigInt and Math::BigFloat that tries to encode the number in the simplest possible way, that is, either a CBOR integer, a CBOR bigint/decimal fraction (tag 4) or an arbitrary-exponent decimal fraction (tag 264). Rational numbers (Math::BigRat, tag 30) can also contain bignums as members.</p>
<p>CBOR::XS will also understand base-2 bigfloat or arbitrary-exponent bigfloats (tags 5 and 265), but it will never generate these on its own.</p>
<p>Using the built-in Math::BigInt::Calc support, encoding and decoding decimal fractions is generally fast. Decoding bigints can be slow for very big numbers (tens of thousands of digits, something that could potentially be caught by limiting the size of CBOR texts), and decoding bigfloats or arbitrary-exponent bigfloats can be <i>extremely</i> slow (minutes, decades) for large exponents (roughly 40 bit and longer).</p>
<p>Additionally, Math::BigInt can take advantage of other bignum libraries, such as Math::GMP, which cannot handle big floats with large exponents, and might simply abort or crash your program, due to their code quality.</p>
<p>This can be a concern if you want to parse untrusted CBOR. If it is, you might want to disable decoding of tag 2 (bigint) and 3 (negative bigint) types. You should also disable types 5 and 265, as these can be slow even without bigints.</p>
<p>Disabling bigints will also partially or fully disable types that rely on them, e.g. rational numbers that use bignums.</p> <h2>CBOR IMPLEMENTATION NOTES</h2>
<p>This section contains some random implementation notes. They do not describe guaranteed behaviour, but merely behaviour as-is implemented right now.</p>
<p>64 bit integers are only properly decoded when Perl was built with 64 bit support.</p>
<p>Strings and arrays are encoded with a definite length. Hashes as well, unless they are tied (or otherwise magical).</p>
<p>Only the double data type is supported for NV data types - when Perl uses long double to represent floating point values, they might not be encoded properly. Half precision types are accepted, but not encoded.</p>
<p>Strict mode and canonical mode are not implemented.</p> <h2>LIMITATIONS ON PERLS WITHOUT 64-BIT INTEGER SUPPORT</h2>
<p>On perls that were built without 64 bit integer support (these are rare nowadays, even on 32 bit architectures, as all major Perl distributions are built with 64 bit integer support), support for any kind of 64 bit value in CBOR is very limited - most likely, these 64 bit values will be truncated, corrupted, or otherwise not decoded correctly. This also includes string, float, array and map sizes that are stored as 64 bit integers.</p> <h2>THREADS</h2>
<p>This module is <i>not</i> guaranteed to be thread safe and there are no plans to change this until Perl gets thread support (as opposed to the horribly slow so-called &quot;threads&quot; which are simply slow and bloated process simulations - use fork, it's <i>much</i> faster, cheaper, better).</p>
<p>(It might actually work, but you have been warned).</p> <h2>BUGS</h2>
<p>While the goal of this module is to be correct, that unfortunately does not mean it's bug-free, only that I think its design is bug-free. If you keep reporting bugs they will be fixed swiftly, though.</p>
<p>Please refrain from using rt.cpan.org or any other bug reporting service. I put the contact address into my modules for a reason.</p> <h2>SEE ALSO</h2>
<p>The JSON and JSON::XS modules that do similar, but human-readable, serialisation.</p>
<p>The Types::Serialiser module provides the data model for true, false and error values.</p> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://home.schmorp.de/
</pre>
