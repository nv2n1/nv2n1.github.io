---
title: "Sereal::Encoder(3)"
name: "sereal-encoder"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sereal-encoder/"
description: "Sereal::Encoder – Fast, compact, powerful binary serialization"
---

<p>Sereal::Encoder – Fast, compact, powerful binary serialization</p> <h2>SYNOPSIS</h2>
<pre><code>  use Sereal::Encoder qw(encode_sereal sereal_encode_with_object);
  my $encoder = Sereal::Encoder-&gt;new({...options...});
  my $out = $encoder-&gt;encode($structure);
  # alternatively the functional interface:
  $out = sereal_encode_with_object($encoder, $structure);
  # much slower functional interface with no persistent objects:
  $out = encode_sereal($structure, {... options ...});</code></pre><h2>DESCRIPTION</h2>
<p>This library implements an efficient, compact-output, and feature-rich serializer using a binary protocol called <i>Sereal</i>. Its sister module Sereal::Decoder implements a decoder for this format. The two are released separately to allow for independent and safer upgrading. If you care greatly about performance, consider reading the Sereal::Performance documentation after finishing this document.</p>
<p>The Sereal protocol version emitted by this encoder implementation is currently protocol version 5 by default.</p>
<p>The protocol specification and many other bits of documentation can be found in the github repository. Right now, the specification is at &lt;https://github.com/Sereal/Sereal/blob/master/sereal_spec.pod&gt;, there is a discussion of the design objectives in &lt;https://github.com/Sereal/Sereal/blob/master/README.pod&gt;, and the output of our benchmarks can be seen at &lt;https://github.com/Sereal/Sereal/wiki/Sereal-Comparison-Graphs&gt;. For more information on getting the best performance out of Sereal, have a look at the &quot;PERFORMANCE&quot; section below.</p> <h2>CLASS METHODS</h2> <h3>new</h3>
<p>Constructor. Optionally takes a hash reference as first parameter. This hash reference may contain any number of options that influence the behaviour of the encoder.</p>
<p>Currently, the following options are recognized, none of them are on by default.</p>
<p><i>compress</i></p>
<p>If this option provided and true, compression of the document body is enabled. As of Sereal version 4, three different compression techniques are supported and can be enabled by setting &quot;compress&quot; to the respective named constants (exportable from the &quot;Sereal::Encoder&quot; module): Snappy (named constant: &quot;SRL_SNAPPY&quot;), Zlib (&quot;SRL_ZLIB&quot;) and Zstd (&quot;SRL_ZSTD&quot;). For your convenience, there is also a &quot;SRL_UNCOMPRESSED&quot; constant.</p>
<p>If this option is set, then the Snappy-related options below are ignored. They are otherwise recognized for compatibility only.</p>
<p><i>compress_threshold</i></p>
<p>The size threshold (in bytes) of the uncompressed output below which compression is not even attempted even if enabled. Defaults to one kilobyte (1024 bytes). Set this to 0 and &quot;compress&quot; to a non-&quot;SRL_UNCOMPRESSED&quot; value to always attempt to compress. Note that the document will not be compressed if the resulting size will be bigger than the original size (even if &quot;compress_threshold&quot; is 0).</p>
<p><i>compress_level</i></p>
<p>If Zlib or Zstd compressions are used, then this option will set a compression level: Zlib uses range from 1 (fastest) to 9 (best). Defaults to 6. Zstd uses range from 1 (fastest) to 22 (best). Default is 3.</p>
<p><i>snappy</i></p>
<p>See also the &quot;compress&quot; option. This option is provided only for compatibility with Sereal V1.</p>
<p>If set, the main payload of the Sereal document will be compressed using Google's Snappy algorithm. This can yield anywhere from no effect to significant savings on output size at rather low run time cost. If in doubt, test with your data whether this helps or not.</p>
<p>The decoder (version 0.04 and up) will know how to handle Snappy-compressed Sereal documents transparently.</p>
<p><b>Note:</b> The &quot;snappy_incr&quot; and &quot;snappy&quot; options are identical in Sereal protocol v2 and up (so by default). If using an older protocol version (see &quot;protocol_version&quot; and &quot;use_protocol_v1&quot; options below) to emit Sereal V1 documents, this emits non-incrementally decodable documents. See &quot;snappy_incr&quot; in those cases.</p>
<p><i>snappy_incr</i></p>
<p>See also the &quot;compress&quot; option. This option is provided only for compatibility with Sereal V1.</p>
<p>Same as the &quot;snappy&quot; option for default operation (that is in Sereal v2 or up).</p>
<p>In Sereal V1, enables a version of the Snappy protocol which is suitable for incremental parsing of packets. See also the &quot;snappy&quot; option above for more details.</p>
<p><i>snappy_threshold</i></p>
<p>See also the &quot;compress&quot; option. This option is provided only for compatibility with Sereal V1.</p>
<p>This option is a synonym for the &quot;compress_threshold&quot; option, but only if Snappy compression is enabled.</p>
<p><i>croak_on_bless</i></p>
<p>If this option is set, then the encoder will refuse to serialize blessed references and throw an exception instead.</p>
<p>This can be important because blessed references can mean executing a destructor on a remote system or generally executing code based on data.</p>
<p>See also &quot;no_bless_objects&quot; to skip the blessing of objects. When both flags are set, &quot;croak_on_bless&quot; has a higher precedence then &quot;no_bless_objects&quot;.</p>
<p><i>freeze_callbacks</i></p>
<p>This option was introduced in Sereal v2 and needs a Sereal v2 decoder.</p>
<p>If this option is set, the encoder will check for and possibly invoke the &quot;FREEZE&quot; method on any object in the input data. An object that was serialized using its &quot;FREEZE&quot; method will have its corresponding &quot;THAW&quot; class method called during deserialization. The exact semantics are documented below under &quot;FREEZE/THAW CALLBACK MECHANISM&quot;.</p>
<p>Beware that using this functionality means a significant slowdown for object serialization. Even when serializing objects without a &quot;FREEZE&quot; method, the additional method look up will cost a small amount of runtime. Yes, &quot;Sereal::Encoder&quot; is so fast that this may make a difference.</p>
<p><i>no_bless_objects</i></p>
<p>If this option is set, then the encoder will serialize blessed references without the bless information and provide plain data structures instead.</p>
<p>See also the &quot;croak_on_bless&quot; option above for more details.</p>
<p><i>undef_unknown</i></p>
<p>If set, unknown/unsupported data structures will be encoded as &quot;undef&quot; instead of throwing an exception.</p>
<p>Mutually exclusive with &quot;stringify_unknown&quot;. See also &quot;warn_unknown&quot; below.</p>
<p><i>stringify_unknown</i></p>
<p>If set, unknown/unsupported data structures will be stringified and encoded as that string instead of throwing an exception. The stringification may cause a warning to be emitted by perl.</p>
<p>Mutually exclusive with &quot;undef_unknown&quot;. See also &quot;warn_unknown&quot; below.</p>
<p><i>warn_unknown</i></p>
<p>Only has an effect if &quot;undef_unknown&quot; or &quot;stringify_unknown&quot; are enabled.</p>
<p>If set to a positive integer, any unknown/unsupported data structure encountered will emit a warning. If set to a negative integer, it will warn for unsupported data structures just the same as for a positive value with one exception: For blessed, unsupported items that have string overloading, we silently stringify without warning.</p>
<p><i>max_recursion_depth</i></p>
<p>&quot;Sereal::Encoder&quot; is recursive. If you pass it a Perl data structure that is deeply nested, it will eventually exhaust the C stack. Therefore, there is a limit on the depth of recursion that is accepted. It defaults to 10000 nested calls. You may choose to override this value with the &quot;max_recursion_depth&quot; option. Beware that setting it too high can cause hard crashes, so only do that if you <b>KNOW</b> that it is safe to do so.</p>
<p>Do note that the setting is somewhat approximate. Setting it to 10000 may break at somewhere between 9997 and 10003 nested structures depending on their types.</p>
<p><i>canonical</i></p>
<p>Enable all options which are related to producing canonical output, so that two strucutures with similar contents produce the same serialized form.</p>
<p>See the caveats elsewhere in this document about producing canonical output.</p>
<p>Currently sets the default for the following parameters: &quot;canonical_refs&quot; and &quot;sort_keys&quot;. If the option is explicitly set then this setting is ignored. More options may be added in the future.</p>
<p>You are warned that use of this option may incur additional performance penalties in a future release by enabling other options than those listed here.</p>
<p><i>canonical_refs</i></p>
<p>Normally &quot;Sereal::Encoder&quot; will ARRAYREF and HASHREF tags when the item contains less than 16 items, and and is not referenced more than once. This flag will override this optimization and use a standard REFN ARRAY style tag output. This is primarily useful for producing canonical output and for testing Sereal itself.</p>
<p>See &quot;CANONICAL REPRESENTATION&quot; for why you might want to use this, and for the various caveats involved.</p>
<p><i>sort_keys</i></p>
<p>Normally &quot;Sereal::Encoder&quot; will output hashes in whatever order is convenient, generally that used by perl to actually store the hash, or whatever order was returned by a tied hash.</p>
<p>If this option is enabled then the Encoder will sort the keys before outputting them. It uses more memory, and is quite a bit slower than the default.</p>
<p>Generally speaking this should mean that a hash and a copy should produce the same output. Nevertheless the user is warned that Perl has a way of &quot;morphing&quot; variables on use, and some of its rules are a little arcane (for instance utf8 keys), and so two hashes that might appear to be the same might still produce different output as far as Sereal is concerned.</p>
<p>As of 3.006_007 (prerelease candidate for 3.007) the sort order has been changed to the following: order by length of keys (in bytes) ascending, then by byte order of the raw underlying string, then by utf8ness, with non-utf8 first. This order was chosen because it is the most efficient to implement, both in terms of memory and time. This sort order is enabled when sort_keys is set to 1.</p>
<p>You may also produce output in Perl &quot;cmp&quot; order, by setting sort_keys to 2. And for backwards compatibility you may also produce output in reverse Perl &quot;cmp&quot; order by setting sort_keys to 3. Prior to 3.006_007 this was the only sort order possible, although it was not explicitly defined what it was.</p>
<p>Note that comparatively speaking both of the &quot;cmp&quot; sort orders are slow and memory inefficient. Unless you have a really good reason stick to the default which is fast and as lean as possible.</p>
<p>Unless you are concerned with &quot;cross process canonical representation&quot; then it doesn't matter what option you choose.</p>
<p>See &quot;CANONICAL REPRESENTATION&quot; for why you might want to use this, and for the various caveats involved.</p>
<p><i>no_shared_hashkeys</i></p>
<p>When the &quot;no_shared_hashkeys&quot; option is set to a true value, then the encoder will disable the detection and elimination of repeated hash keys. This only has an effect for serializing structures containing hashes. By skipping the detection of repeated hash keys, performance goes up a bit, but the size of the output can potentially be much larger.</p>
<p>Do not disable this unless you have a reason to.</p>
<p><i>dedupe_strings</i></p>
<p>If this is option is enabled/true then Sereal will use a hash to encode duplicates of strings during serialization efficiently using (internal) backreferences. This has a performance and memory penalty during encoding so it defaults to off. On the other hand, data structures with many duplicated strings will see a significant reduction in the size of the encoded form. Currently only strings longer than 3 characters will be deduped, however this may change in the future.</p>
<p>Note that Sereal will perform certain types of deduping automatically even without this option. In particular class names and hash keys (see also the &quot;no_shared_hashkeys&quot; setting) are deduped regardless of this option. Only enable this if you have good reason to believe that there are many duplicated strings as values in your data structure.</p>
<p>Use of this option does not require an upgraded decoder (this option was added in Sereal::Encoder 0.32). The deduping is performed in such a way that older decoders should handle it just fine. In other words, the output of a Sereal <b>decoder</b> should not depend on whether this option was used during <b>encoding</b>. See also below: <i>aliased_dedupe_strings</i>.</p>
<p><i>aliased_dedupe_strings</i></p>
<p>This is an advanced option that should be used only after fully understanding its ramifications.</p>
<p>This option enables a mode of operation that is similar to <i>dedupe_strings</i> and if both options are set, <i>aliased_dedupe_strings</i> takes precedence.</p>
<p>The behaviour of <i>aliased_dedupe_strings</i> differs from <i>dedupe_strings</i> in that the duplicate occurrences of strings are emitted as Perl language level <b>aliases</b> instead of as Sereal-internal backreferences. This means that using this option actually produces a different output data structure when decoding. The upshot is that with this option, the application using (decoding) the data may save a lot of memory in some situations but at the cost of potential action at a distance due to the aliasing.</p>
<p><i>Beware:</i> The test suite currently does not cover this option as well as it probably should. Patches welcome.</p>
<p><i>use_standard_double</i></p>
<p>This option can be used to force Perls built with uselongdouble or quadmath to use DOUBLE instead of the native floating point. This can be helpful interoperating with Perls which do not support larger sized floats. Note that &quot;uselongdouble&quot; means different things in different places, so this option may be helpful for such builds. We do not enable this option by default for backwards compatibility reasons, and because doing so would lose precision.</p>
<p><i>protocol_version</i></p>
<p>Specifies the version of the Sereal protocol to emit. Valid are integers between 1 and the current version. If not specified, the most recent protocol version will be used. See also &quot;use_protocol_v1&quot;:</p>
<p>It is strongly advised to use the latest protocol version outside of migration periods.</p>
<p><i>use_protocol_v1</i></p>
<p>This option is deprecated in favour of the &quot;protocol_version&quot; option (see above).</p>
<p>If set, the encoder will emit Sereal documents following protocol version 1. This is strongly discouraged except for temporary compatibility/migration purposes.</p> <h2>INSTANCE METHODS</h2> <h3>encode</h3>
<p>Given a Perl data structure, serializes that data structure and returns a binary string that can be turned back into the original data structure by Sereal::Decoder. The method expects a data structure to serialize as first argument, optionally followed by a header data structure.</p>
<p>A header is intended for embedding small amounts of meta data, such as routing information, in a document that allows users to avoid deserializing main body needlessly.</p> <h3>encode_to_file</h3>
<pre>    Sereal::Encoder-&gt;encode_to_file($file,$data,$append);
    $encoder-&gt;encode_to_file($file,$data,$append);
</pre>
<p>Encode the data specified and write it the named file. If $append is true then the written data is appended to any existing data, otherwise any existing data will be overwritten. Dies if any errors occur during writing the encoded data.</p> <h2>EXPORTABLE FUNCTIONS</h2> <h3>sereal_encode_with_object</h3>
<p>The functional interface that is equivalent to using &quot;encode&quot;. Takes an encoder object reference as first argument, followed by a data structure and optional header to serialize.</p>
<p>This functional interface is marginally faster than the OO interface since it avoids method resolution overhead and, on sufficiently modern Perl versions, can usually avoid subroutine call overhead.</p> <h3>encode_sereal</h3>
<p>The functional interface that is equivalent to using &quot;new&quot; and &quot;encode&quot;. Expects a data structure to serialize as first argument, optionally followed by a hash reference of options (see documentation for new()).</p>
<p>This function cannot be used for encoding a data structure with a header. See &quot;encode_sereal_with_header_data&quot;.</p>
<p>This functional interface is significantly slower than the OO interface since it cannot reuse the encoder object.</p> <h3>encode_sereal_with_header_data</h3>
<p>The functional interface that is equivalent to using &quot;new&quot; and &quot;encode&quot;. Expects a data structure and a header to serialize as first and second arguments, optionally followed by a hash reference of options (see documentation for new()).</p>
<p>This functional interface is significantly slower than the OO interface since it cannot reuse the encoder object.</p> <h2>PERFORMANCE</h2>
<p>See Sereal::Performance for detailed considerations on performance tuning. Let it just be said that:</p>
<p><b>If you care about performance at all, then use &quot;sereal_encode_with_object&quot; or the</b> <b>OO interface instead of &quot;encode_sereal&quot;. It's a significant difference</b> <b>in performance if you are serializing small data structures.</b></p>
<p>The exact performance in time and space depends heavily on the data structure to be serialized. Often there is a trade-off between space and time. If in doubt, do your own testing and most importantly ALWAYS TEST WITH REAL DATA. If you care purely about speed at the expense of output size, you can use the &quot;no_shared_hashkeys&quot; option for a small speed-up. If you need smaller output at the cost of higher CPU load and more memory used during encoding/decoding, try the &quot;dedupe_strings&quot; option and enable Snappy compression.</p>
<p>For ready-made comparison scripts, see the <i>author_tools/bench.pl</i> and <i>author_tools/dbench.pl</i> programs that are part of this distribution. Suffice to say that this library is easily competitive in both time and space efficiency with the best alternatives.</p> <h2>FREEZE/THAW CALLBACK MECHANISM</h2>
<p>Some objects do not lend themselves naturally to naive perl datastructure level serialization. For instance XS code might use a hidden structure that would not get serialized, or an object may contain volatile data like a filehandle that would not be reconstituted properly. To support cases like this &quot;Sereal&quot; supports a FREEZE and THAW api. When objects are serialized their FREEZE method is asked for a replacement representation, and when objects are deserialized their THAW method is asked to convert that replacement back to something useful.</p>
<p>This mechanism is enabled using the &quot;freeze_callbacks&quot; option of the encoder. It is inspired by the equivalent mechanism in CBOR::XS. The general mechanism is documented in the <i>A GENERIC OBJECT SERIALIATION PROTOCOL</i> section of Types::Serialiser. Similar to CBOR using &quot;CBOR&quot;, Sereal uses the string &quot;Sereal&quot; as a serializer identifier for the callbacks.</p>
<p>Here is a contrived example of a class implementing the &quot;FREEZE&quot; / &quot;THAW&quot; mechanism.</p>

<pre>  package
    File;
  use Moo;
  has 'path' =&gt; (is =&gt; 'ro');
  has 'fh' =&gt; (is =&gt; 'rw');
  # open file handle if necessary and return it
  sub get_fh {
    my $self = shift;
    # This could also be done with fancier Moo(se) syntax
    my $fh = $self-&gt;fh;
    if (not $fh) {
      open $fh, &quot;&lt;&quot;, $self-&gt;path or die $!;
      $self-&gt;fh($fh);
    }
    return $fh;
  }
  sub FREEZE {
    my ($self, $serializer) = @_;
    # Could switch on $serializer here: JSON, CBOR, Sereal, ...
    # But this case is so simple that it will work with ALL of them.
    # Do not try to serialize our file handle! Path will be enough
    # to recreate.
    return $self-&gt;path;
  }
  sub THAW {
    my ($class, $serializer, $data) = @_;
    # Turn back into object.
    return $class-&gt;new(path =&gt; $data);
  }
</pre>
<p>Why is the &quot;FREEZE&quot;/&quot;THAW&quot; mechanism important here? Our contrived &quot;File&quot; class may contain a file handle which can't be serialized. So &quot;FREEZE&quot; not only returns just the path (which is more compact than encoding the actual object contents), but it strips the file handle which can be lazily reopened on the other side of the serialization/deserialization pipe. But this example also shows that a naive implementation can easily end up with subtle bugs. A file handle itself has state (position in file, etc). Thus the deserialization in the above example won't accurately reproduce the original state. It can't, of course, if it's deserialized in a different environment anyway.</p> <h2>THREAD-SAFETY</h2>
<p>&quot;Sereal::Encoder&quot; is thread-safe on Perl's 5.8.7 and higher. This means &quot;thread-safe&quot; in the sense that if you create a new thread, all &quot;Sereal::Encoder&quot; objects will become a reference to undef in the new thread. This might change in a future release to become a full clone of the encoder object.</p> <h2>CANONICAL REPRESENTATION</h2>
<p>You might want to compare two data structures by comparing their serialized byte strings. For that to work reliably the serialization must take extra steps to ensure that identical data structures are encoded into identical serialized byte strings (a so-called &quot;canonical representation&quot;).</p>
<p>Unfortunately in Perl there is no such thing as a &quot;canonical representation&quot;. Most people are interested in &quot;structural equivalence&quot; but even that is less well defined than most people think. For instance in the following example:</p>

<pre>    my $array1= [ 0, 0 ];
    my $array2= do {
        my $zero= 0;
        sub{ \@_ }-&gt;($zero,$zero);
    };
</pre>
<p>the question of whether $array1 is structurally equivalent to $array2 is a subjective one. Sereal for instance would <b>NOT</b> consider them equivalent but &quot;Test::Deep&quot; would. There are many examples of this in Perl. Simply stringifying a number technically changes the scalar. Storable would notice this, but Sereal generally would not.</p>
<p>Despite this as of 3.002 the Sereal encoder supports a &quot;canonical&quot; option which will make a &quot;best effort&quot; attempt at producing a canonical representation of a data structure. This mode is actually a combination of several other modes which may also be enabled independently, and as and when we add new options to the encoder that would assist in this regard then the &quot;canonical&quot; will also enable them. These options may come with a performance penalty so care should be taken to read the Changes file and test the performance implications when upgrading a system that uses this option.</p>
<p>It is important to note that using canonical representation to determine if two data structures are different is subject to false-positives. If two Sereal encodings are identical you can generally assume that the two data structures are functionally equivalent from the point of view of normal Perl code (XS code might disagree). However if two Sereal encodings differ the data structures may actually be functionally equivalent. In practice it seems the the false-positive rate is low, but your milage may vary.</p>
<p>Some of the issues with producing a true canonical representation are outlined below:</p>
<dl> 
<dt>Sereal doesn't order the hash keys by default.</dt> 
<dd>This can be enabled via the &quot;sort_keys&quot;, which is itself enabled by &quot;canonical&quot; option.</dd> 
<dt>Sereal output is sensitive to refcounts</dt> 
<dd>This can be somewhat mitigated by the use of &quot;canonical_refs&quot;, see above.</dd> 
<dt>There are multiple valid Sereal documents that you can produce for the same Perl data structure.</dt> 
<dd>Just sorting hash keys is not enough. Some of the reasons are outlined below. These issues are especially relevant when considering language interoperability.</dd>
</dl> <dl> 
<dt>PAD bytes</dt> 
<dd>A trivial example is PAD bytes which mean nothing and are skipped. They mostly exist for encoder optimizations to prevent certain nasty backtracking situations from becoming O(n) at the cost of one byte of output. An explicit canonical mode would have to outlaw them (or add more of them) and thus require a much more complicated implementation of refcount/weakref handing in the encoder while at the same time causing some operations to go from O(1) to a full memcpy of everything after the point of where we backtracked to. Nasty.</dd> 
<dt>COPY tag</dt> 
<dd>Another example is COPY. The COPY tag indicates that the next element is an identical copy of a previous element (which is itself forbidden from including COPY's other than for class names). COPY is purely internal. The Perl/XS implementation uses it to share hash keys and class names. One could use it for other strings (theoretically), but doesn't for time-efficiency reasons. We'd have to outlaw the use of this (significant) optimization of canonicalization.</dd> 
<dt>REF representation</dt> 
<dd>Sereal represents a reference to an array as a sequence of tags which, in its simplest form, reads <i>REF, ARRAY </i><i>$array_length</i><i> TAG1 TAG2 ...</i>. The separation of &quot;REF&quot; and &quot;ARRAY&quot; is necessary to properly implement all of Perl's referencing and aliasing semantics correctly. Quite frequently, however, your array is only referenced once and plainly so. If it's also at most 15 elements long, Sereal optimizes all of the &quot;REF&quot; and &quot;ARRAY&quot; tags, as well as the length into a special one byte ARRAYREF tag. This is a very significant optimization for common cases. This, however, does mean that most arrays up to 15 elements could be represented in two different, yet perfectly valid forms. ARRAYREF would have to be outlawed for a properly canonical form. The exact same logic applies to HASH vs. HASHREF. This behavior can be overridden by the &quot;canonical_refs&quot; option, which disables use of HASHREF and ARRAYREF.</dd> 
<dt>Numeric representation</dt> 
<dd>Similar to how Sereal can represent arrays and hashes in a full and a compact form. For small integers (between -16 and +15 inclusive), Sereal emits only one byte including the encoding of the type of data. For larger integers, it can use either variants (positive only) or zigzag encoding, which can also represent negative numbers. For a canonical mode, the space optimizations would have to be turned off and it would have to be explicitly specified whether variant or zigzag encoding is to be used for encoding positive integers. <p>Perl may choose to retain multiple representations of a scalar. Specifically, it can convert integers, floating point numbers, and strings on the fly and will aggressively cache the results. Normally, it remembers which of the representations can be considered canonical, that means, which can be used to recreate the others reliably. For example, 0 and &quot;0&quot; can both be considered canonical since they naturally transform into each other. Beyond intrinsic ambiguity, there are ways to trick Perl into allowing a single scalar to have distinct string, integer, and floating point representations that are all flagged as canonical, but can't be transformed into each other. These are the so-called dualvars. Sereal cannot represent dualvars (and that's a good thing).</p> <p>Floating point values can appear to be the same but serialize to different byte strings due to insignificant 'noise' in the floating point representation. Sereal supports different floating point precisions and will generally choose the most compact that can represent your floating point number correctly.</p> </dd>
</dl> <p>There's also a few cases where Sereal will produce different documents for values that you might think are the same thing, because if you e.g. compared them with &quot;eq&quot; or &quot;==&quot; in perl itself would think they were equivalent. However for the purposes of serialization they're not the same value.</p>
<p>A good example of these cases is where Test::Deep and Sereal's canonical mode differ. We have tests for some of these cases in <i>t/030_canonical_vs_test_deep.t</i>. Here's the issues we've noticed so far:</p>
<dl> 
<dt>Sereal considers ASCII strings with the UTF-8 flag to be different from the same string without the UTF-8 flag</dt> 
<dd>Consider:  <pre>    my $language_code = &quot;en&quot;;
    </pre> <p>v.s.:</p>  <pre>    my $language_code = &quot;en&quot;;
    utf8::upgrade($en);
    </pre> <p>Sereal's canonical mode will encode these strings differently, as it should, since the UTF-8 flag will be passed along on interpolation.</p> <p>But this can be confusing if you're just getting some user-supplied ASCII strings that you may inadvertently toggle the UTF-8 flag on, e.g. because you're comparing an ASCII value in a database to a value submitted in a UTF-8 web form.</p> </dd> 
<dt>Sereal will encode strings that look like numbers as strings, unless they've been used in numeric context</dt> 
<dd>I.e. these values will be encoded differently, respectively:  <pre>    my $IV_x = &quot;12345&quot;;
    my $IV_y = &quot;12345&quot; + 0;
    my $NV_x = &quot;12.345&quot;;
    my $NV_y = &quot;12.345&quot; + 0;
    </pre> <p>But as noted above something like Test::Deep will consider these to be the same thing.</p> </dd>
</dl> <p>We might produce certain aggressive flags to the canonical mode in the future to deal with this. For the cases noted above some combination of turning the UTF-8 flag on on all strings, or stripping it from strings that have it but are ASCII-only would &quot;work&quot;, similarly we could scan strings to see if they match looks_like_number() and if so numify them.</p>
<p>This would produce output that either would be a lot bigger (having to encode all numbers as strings), or would be more expensive to generate (having to scan strings for numeric or non-ASCII context), and for some cases like the UTF-8 flag munging wouldn't be suitable for general use outside of canonicialization.</p> <p>Often, people don't actually care about &quot;canonical&quot; in the strict sense required for real <i>identity</i> checking. They just require a best-effort sort of thing for caching. But it's a slippery slope!</p>
<p>In a nutshell, the &quot;canonical&quot; option may be sufficient for an application which is simply serializing a cache key, and thus there's little harm in an occasional false-negative, but think carefully before applying Sereal in other use-cases.</p> <h2>KNOWN ISSUES</h2>
<dl> 
<dt>Strings Or Numbers</dt> 
<dd>Perl does not make a strong distinction between strings and numbers, and from an internal point of view it can be difficult to tell what the &quot;right&quot; representation is for a given variable. <p>Sereal tries to not be lossy. So if it detects that the string value of a var, and the numeric value are different it will generally round trip the *string* value. This means that &quot;special&quot; strings often used in Perl function returns, like &quot;0 but true&quot;, and &quot;0e0&quot;, will round trip in a way that their normal Perl semantics are preserved. However this also means that &quot;non canonical&quot; values, like &quot; 100 &quot;, which will numify as 100 without warnings, will round trip as their string values.</p> <p>Perl also has some operators, the binary operators, ^, | and &amp;, which do different things depending on whether their arguments had been used in numeric context as the following examples show:</p>  <pre>    perl -le'my $x=&quot;1&quot;; $i=int($x); print unpack &quot;H*&quot;, $x ^ &quot;1&quot;'
    30
    perl -le'my $x=&quot;1&quot;; print unpack &quot;H*&quot;, $x ^ &quot;1&quot;'
    00
    perl -le'my $x=&quot; 1 &quot;; $i=int($x); print unpack &quot;H*&quot;, $x ^ &quot;1&quot;'
    30
    perl -le'my $x=&quot; 1 &quot;; print unpack &quot;H*&quot;, $x ^ &quot;1&quot;'
    113120
    </pre> <p>Sereal currently cannot round trip this property properly.</p> <p>An extreme case of this problem is that of &quot;dualvars&quot;, which can be created using the <b>Scalar::Util::dualvar()</b> function. This function allows one to create variables which have string and integer values which are completely unrelated to each other. Sereal currently will choose the *string* value when it detects these items.</p> <p>It is possible that a future release of the protocol will fix these issues.</p> </dd> 
<dt>Booleans</dt> 
<dd>As of Perl 5.36 and protocol version 5 Sereal now supports booleans. The new tags SRL_HDR_YES and SRL_HDR_NO now represent perl bools, the old special variables that SRL_HDR_TRUE and SRL_HDR_FALSE may still be generated, but beyond being readonly these are equivalent to SRL_HDR_YES and SRL_HDR_NO.</dd>
</dl> <h2>BUGS, CONTACT AND SUPPORT</h2>
<p>For reporting bugs, please use the github bug tracker at &lt;http://github.com/Sereal/Sereal/issues&gt;.</p>
<p>For support and discussion of Sereal, there are two Google Groups:</p>
<p>Announcements around Sereal (extremely low volume): &lt;https://groups.google.com/forum/?fromgroups#!forum/sereal-announce&gt;</p>
<p>Sereal development list: &lt;https://groups.google.com/forum/?fromgroups#!forum/sereal-dev&gt;</p> <h2>AUTHORS AND CONTRIBUTORS</h2>
<p>Yves Orton &lt;demerphq@gmail.com&gt;</p>
<p>Damian Gryski</p>
<p>Steffen Mueller &lt;smueller@cpan.org&gt;</p>
<p>Rafaël Garcia-Suarez</p>
<p>Ævar Arnfjörð Bjarmason &lt;avar@cpan.org&gt;</p>
<p>Tim Bunce</p>
<p>Daniel Dragan &lt;bulkdd@cpan.org&gt; (Windows support and bugfixes)</p>
<p>Zefram</p>
<p>Borislav Nikolov</p>
<p>Ivan Kruglov &lt;ivan.kruglov@yahoo.com&gt;</p>
<p>Some inspiration and code was taken from Marc Lehmann's excellent JSON::XS module due to obvious overlap in problem domain. Thank you!</p> <h2>ACKNOWLEDGMENT</h2>
<p>This module was originally developed for Booking.com. With approval from Booking.com, this module was generalized and published on CPAN, for which the authors would like to express their gratitude.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2012, 2013, 2014 by Steffen Mueller Copyright (C) 2012, 2013, 2014 by Yves Orton</p>
<p>The license for the code in this distribution is the following, with the exceptions listed below:</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Except portions taken from Marc Lehmann's code for the JSON::XS module, which is licensed under the same terms as this module.</p>
<p>Also except the code for Snappy compression library, whose license is reproduced below and which, to the best of our knowledge, is compatible with this module's license. The license for the enclosed Snappy code is:</p>

<pre>  Copyright 2011, Google Inc.
  All rights reserved.
  Redistribution and use in source and binary forms, with or without
  modification, are permitted provided that the following conditions are
  met:
    * Redistributions of source code must retain the above copyright
  notice, this list of conditions and the following disclaimer.
    * Redistributions in binary form must reproduce the above
  copyright notice, this list of conditions and the following disclaimer
  in the documentation and/or other materials provided with the
  distribution.
    * Neither the name of Google Inc. nor the names of its
  contributors may be used to endorse or promote products derived from
  this software without specific prior written permission.
  THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
  &quot;AS IS&quot; AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
  LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
  A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
  OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
  SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
  LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE,
  DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY
  THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
  (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
  OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
</pre>
