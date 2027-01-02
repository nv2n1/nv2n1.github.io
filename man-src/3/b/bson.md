---
title: "BSON(3)"
name: "bson"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson/"
description: "BSON – BSON serialization and deserialization (EOL)"
---

<p>BSON – BSON serialization and deserialization (EOL)</p> <h2>VERSION</h2>
<p>version v1.12.2</p> <h2>END OF LIFE NOTICE</h2>
<p>Version v1.12.0 was the final feature release of the MongoDB BSON library and version v1.12.2 is the final patch release.</p>
<p><b>As of August 13, 2020, the MongoDB Perl driver and related libraries have</b> <b>reached end of life and are no longer supported by MongoDB.</b> See the August 2019 deprecation notice &lt;https://www.mongodb.com/blog/post/the-mongodb-perl-driver-is-being-deprecated&gt; for rationale.</p>
<p>If members of the community wish to continue development, they are welcome to fork the code under the terms of the Apache 2 license and release it under a new namespace. Specifications and test files for MongoDB drivers and libraries are published in an open repository: mongodb/specifications &lt;https://github.com/mongodb/specifications/tree/master/source&gt;.</p> <h2>SYNOPSIS</h2>
<pre><code>    use BSON;
    use BSON::Types ':all';
    use boolean;
    my $codec = BSON-&gt;new;
    my $document = {
        _id             =&gt; bson_oid(),
        creation_time   =&gt; bson_time(), # now
        zip_code        =&gt; bson_string("08544"),
        hidden          =&gt; false,
    };
    my $bson = $codec-&gt;encode_one( $document );
    my $doc  = $codec-&gt;decode_one( $bson     );</code></pre><h2>DESCRIPTION</h2>
<p>This class implements a BSON encoder/decoder (&quot;codec&quot;). It consumes &quot;documents&quot; (typically hash references) and emits BSON strings and vice versa in accordance with the BSON Specification &lt;http://bsonspec.org&gt;.</p>
<p>BSON is the primary data representation for MongoDB. While this module has several features that support MongoDB-specific needs and conventions, it can be used as a standalone serialization format.</p>
<p>The codec may be customized through attributes on the codec option as well as encode/decode specific options on methods:</p>

<pre>    my $codec = BSON-&gt;new( \%global_attributes );
    my $bson = $codec-&gt;encode_one( $document, \%encode_options );
    my $doc  = $codec-&gt;decode_one( $bson    , \%decode_options );
</pre>
<p>Because BSON is strongly-typed and Perl is not, this module supports a number of &quot;type wrappers&quot; – classes that wrap Perl data to indicate how they should serialize. The BSON::Types module describes these and provides associated helper functions. See &quot;PERL-BSON TYPE MAPPING&quot; for more details.</p>
<p>When decoding, type wrappers are used for any data that has no native Perl representation. Optionally, all data may be wrapped for precise control of round-trip encoding.</p>
<p>Please read the configuration attributes carefully to understand more about how to control encoding and decoding.</p>
<p>At compile time, this module will select an implementation backend. It will prefer &quot;BSON::XS&quot; (released separately) if available, or will fall back to BSON::PP (bundled with this module). See &quot;ENVIRONMENT&quot; for a way to control the selection of the backend.</p> <h2>ATTRIBUTES</h2> <h3>error_callback</h3>
<p>This attribute specifies a function reference that will be called with three positional arguments:</p>
<ul> <li>an error string argument describing the error condition</li> <li>a reference to the problematic document or byte-string</li> <li>the method in which the error occurred (e.g. &quot;encode_one&quot; or &quot;decode_one&quot;)</li>
</ul>
<p>Note: for decoding errors, the byte-string is passed as a reference to avoid copying possibly large strings.</p>
<p>If not provided, errors messages will be thrown with &quot;Carp::croak&quot;.</p> <h3>invalid_chars</h3>
<p>A string containing ASCII characters that must not appear in keys. The default is the empty string, meaning there are no invalid characters.</p> <h3>max_length</h3>
<p>This attribute defines the maximum document size. The default is 0, which disables any maximum.</p>
<p>If set to a positive number, it applies to both encoding <b>and</b> decoding (the latter is necessary for prevention of resource consumption attacks).</p> <h3>op_char</h3>
<p>This is a single character to use for special MongoDB-specific query operators. If a key starts with &quot;op_char&quot;, the &quot;op_char&quot; character will be replaced with &quot;$&quot;.</p>
<p>The default is &quot;$&quot;, meaning that no replacement is necessary.</p> <h3>ordered</h3>
<p>If set to a true value, then decoding will return a reference to a tied hash that preserves key order. Otherwise, a regular (unordered) hash reference will be returned.</p>
<p><b>IMPORTANT CAVEATS</b>:</p>
<ul> <li>When 'ordered' is true, users must not rely on the return value being any particular tied hash implementation. It may change in the future for efficiency.</li> <li>Turning this option on entails a significant speed penalty as tied hashes are slower than regular Perl hashes.</li>
</ul>
<p>The default is false.</p> <h3>prefer_numeric</h3>
<p>When false, scalar values will be encoded as a number if they were originally a number or were ever used in a numeric context. However, a string that looks like a number but was never used in a numeric context (e.g. &quot;42&quot;) will be encoded as a string.</p>
<p>If &quot;prefer_numeric&quot; is set to true, the encoder will attempt to coerce strings that look like a number into a numeric value. If the string doesn't look like a double or integer, it will be encoded as a string.</p>
<p><b>IMPORTANT CAVEAT</b>: the heuristics for determining whether something is a string or number are less accurate on older Perls. See BSON::Types for wrapper classes that specify exact serialization types.</p>
<p>The default is false.</p> <h3>wrap_dbrefs</h3>
<p>If set to true, during decoding, documents with the fields '$id' and '$ref' (literal dollar signs, not variables) will be wrapped as BSON::DBRef objects. If false, they are decoded into ordinary hash references (or ordered hashes, if &quot;ordered&quot; is true).</p>
<p>The default is true.</p> <h3>wrap_numbers</h3>
<p>If set to true, during decoding, numeric values will be wrapped into BSON type-wrappers: BSON::Double, BSON::Int64 or BSON::Int32. While very slow, this can help ensure fields can round-trip if unmodified.</p>
<p>The default is false.</p> <h3>wrap_strings</h3>
<p>If set to true, during decoding, string values will be wrapped into a BSON type-wrappers, BSON::String. While very slow, this can help ensure fields can round-trip if unmodified.</p>
<p>The default is false.</p> <h3>dt_type (Discouraged)</h3>
<p>Sets the type of object which is returned for BSON DateTime fields. The default is &quot;undef&quot;, which returns objects of type BSON::Time. This is overloaded to be the integer epoch value when used as a number or string, so is somewhat backwards compatible with &quot;dt_type&quot; in the MongoDB driver.</p>
<p>Other acceptable values are BSON::Time (explicitly), DateTime, Time::Moment, DateTime::Tiny, Mango::BSON::Time.</p>
<p>Because BSON::Time objects have methods to convert to DateTime, Time::Moment or DateTime::Tiny, use of this field is discouraged. Users should use these methods on demand. This option is provided for backwards compatibility only.</p> <h2>METHODS</h2> <h3>encode_one</h3>
<pre>    $byte_string = $codec-&gt;encode_one( $doc );
    $byte_string = $codec-&gt;encode_one( $doc, \%options );
</pre>
<p>Takes a &quot;document&quot;, typically a hash reference, an array reference, or a Tie::IxHash object and returns a byte string with the BSON representation of the document.</p>
<p>An optional hash reference of options may be provided. Valid options include:</p>
<ul> <li>first_key – if &quot;first_key&quot; is defined, it and &quot;first_value&quot; will be encoded first in the output BSON; any matching key found in the document will be ignored.</li> <li>first_value - value to assign to &quot;first_key&quot;; will encode as Null if omitted</li> <li>error_callback – overrides codec default</li> <li>invalid_chars – overrides codec default</li> <li>max_length – overrides codec default</li> <li>op_char – overrides codec default</li> <li>prefer_numeric – overrides codec default</li>
</ul> <h3>decode_one</h3>
<pre>    $doc = $codec-&gt;decode_one( $byte_string );
    $doc = $codec-&gt;decode_one( $byte_string, \%options );
</pre>
<p>Takes a byte string with a BSON-encoded document and returns a hash reference representing the decoded document.</p>
<p>An optional hash reference of options may be provided. Valid options include:</p>
<ul> <li>dt_type – overrides codec default</li> <li>error_callback – overrides codec default</li> <li>max_length – overrides codec default</li> <li>ordered - overrides codec default</li> <li>wrap_dbrefs - overrides codec default</li> <li>wrap_numbers - overrides codec default</li> <li>wrap_strings - overrides codec default</li>
</ul> <h3>clone</h3>
<pre>    $copy = $codec-&gt;clone( ordered =&gt; 1 );
</pre>
<p>Constructs a copy of the original codec, but allows changing attributes in the copy.</p> <h3>create_oid</h3>
<pre>    $oid = BSON-&gt;create_oid;
</pre>
<p>This class method returns a new BSON::OID. This abstracts OID generation away from any specific Object ID class and makes it an interface on a BSON codec. Alternative BSON codecs should define a similar class method that returns an Object ID of whatever type is appropriate.</p> <h3>inflate_extjson (DEPRECATED)</h3>
<p>This legacy method does not follow the MongoDB Extended JSON &lt;https://github.com/mongodb/specifications/blob/master/source/extended-json.rst&gt; specification.</p>
<p>Use &quot;extjson_to_perl&quot; instead.</p> <h3>perl_to_extjson</h3>
<pre>    use JSON::MaybeXS;
    my $ext = BSON-&gt;perl_to_extjson($data, \%options);
    my $json = encode_json($ext);
</pre>
<p>Takes a perl data structure (i.e. hashref) and turns it into an MongoDB Extended JSON &lt;https://github.com/mongodb/specifications/blob/master/source/extended-json.rst&gt; structure. Note that the structure will still have to be serialized.</p>
<p>Possible options are:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;relaxed&quot; A boolean indicating if &quot;relaxed extended JSON&quot; should <p>be generated. If not set, the default value is taken from the &quot;BSON_EXTJSON_RELAXED&quot; environment variable.</p> </dd>
</dl> <h3>extjson_to_perl</h3>
<pre>    use JSON::MaybeXS;
    my $ext = decode_json($json);
    my $data = $bson-&gt;extjson_to_perl($ext);
</pre>
<p>Takes an MongoDB Extended JSON &lt;https://github.com/mongodb/specifications/blob/master/source/extended-json.rst&gt; data structure and inflates it into a Perl data structure. Note that you have to decode the JSON string manually beforehand.</p>
<p>Canonically specified numerical values like &quot;{&quot;$numberInt&quot;:&quot;23&quot;}&quot; will be inflated into their respective &quot;BSON::*&quot; wrapper types. Plain numeric values will be left as-is.</p> <h2>FUNCTIONS</h2> <h3>encode</h3>
<pre>    my $bson = encode({ bar =&gt; 'foo' }, \%options);
</pre>
<p>This is the legacy, functional interface and is only exported on demand. It takes a hashref and returns a BSON string. It uses an internal codec singleton with default attributes.</p> <h3>decode</h3>
<pre>    my $hash = decode( $bson, \%options );
</pre>
<p>This is the legacy, functional interface and is only exported on demand. It takes a BSON string and returns a hashref. It uses an internal codec singleton with default attributes.</p> <h2>PERL-BSON TYPE MAPPING</h2>
<p>BSON has numerous data types and Perl does not.</p>
<p>When <b>decoding</b>, each BSON type should result in a single, predictable Perl type. Where no native Perl type is appropriate, BSON decodes to an object of a particular class (a &quot;type wrapper&quot;).</p>
<p>When <b>encoding</b>, for historical reasons, there may be many Perl representations that should encode to a particular BSON type. For example, all the popular &quot;boolean&quot; type modules on CPAN should encode to the BSON boolean type. Likewise, as this module is intended to supersede the type wrappers that have shipped with the MongoDB module, those type wrapper are supported by this codec.</p>
<p>The table below describes the BSON/Perl mapping for both encoding and decoding.</p>
<p>On the left are all the Perl types or classes this BSON codec knows how to serialize to BSON. The middle column is the BSON type for each class. The right-most column is the Perl type or class that the BSON type deserializes to. Footnotes indicate variations or special behaviors.</p>

<pre>    Perl type/class -&gt;          BSON type        -&gt; Perl type/class
    -------------------------------------------------------------------
    float[1]                    0x01 DOUBLE         float[2]
    BSON::Double
    -------------------------------------------------------------------
    string[3]                   0x02 UTF8           string[2]
    BSON::String
    -------------------------------------------------------------------
    hashref                     0x03 DOCUMENT       hashref[4][5]
    BSON::Doc
    BSON::Raw
    MongoDB::BSON::Raw[d]
    Tie::IxHash
    -------------------------------------------------------------------
    arrayref                    0x04 ARRAY          arrayref
    -------------------------------------------------------------------
    BSON::Bytes                 0x05 BINARY         BSON::Bytes
    scalarref
    BSON::Binary[d]
    MongoDB::BSON::Binary[d]
    -------------------------------------------------------------------
    n/a                         0x06 UNDEFINED[d]   undef
    -------------------------------------------------------------------
    BSON::OID                   0x07 OID            BSON::OID
    BSON::ObjectId[d]
    MongoDB::OID[d]
    -------------------------------------------------------------------
    boolean                     0x08 BOOL           boolean
    BSON::Bool[d]
    JSON::XS::Boolean
    JSON::PP::Boolean
    JSON::Tiny::_Bool
    Mojo::JSON::_Bool
    Cpanel::JSON::XS::Boolean
    Types::Serialiser::Boolean
    -------------------------------------------------------------------
    BSON::Time                  0x09 DATE_TIME      BSON::Time
    DateTime
    DateTime::Tiny
    Time::Moment
    Mango::BSON::Time
    -------------------------------------------------------------------
    undef                       0x0a NULL           undef
    -------------------------------------------------------------------
    BSON::Regex                 0x0b REGEX          BSON::Regex
    qr// reference
    MongoDB::BSON::Regexp[d]
    -------------------------------------------------------------------
    n/a                         0x0c DBPOINTER[d]   BSON::DBRef
    -------------------------------------------------------------------
    BSON::Code[6]               0x0d CODE           BSON::Code
    MongoDB::Code[6]
    -------------------------------------------------------------------
    n/a                         0x0e SYMBOL[d]      string
    -------------------------------------------------------------------
    BSON::Code[6]               0x0f CODEWSCOPE     BSON::Code
    MongoDB::Code[6]
    -------------------------------------------------------------------
    integer[7][8]               0x10 INT32          integer[2]
    BSON::Int32
    -------------------------------------------------------------------
    BSON::Timestamp             0x11 TIMESTAMP      BSON::Timestamp
    MongoDB::Timestamp[d]
    -------------------------------------------------------------------
    integer[7]                  0x12 INT64          integer[2][9]
    BSON::Int64
    Math::BigInt
    Math::Int64
    -------------------------------------------------------------------
    BSON::MaxKey                0x7F MAXKEY         BSON::MaxKey
    MongoDB::MaxKey[d]
    -------------------------------------------------------------------
    BSON::MinKey                0xFF MINKEY         BSON::MinKey
    MongoDB::MinKey[d]
    [d] Deprecated or soon to be deprecated.
    [1] Scalar with &quot;NV&quot; internal representation or a string that looks
        like a float if the 'prefer_numeric' option is true.
    [2] If the 'wrap_numbers' option is true, numeric types will be wrapped
        as BSON::Double, BSON::Int32 or BSON::Int64 as appropriate to ensure
        round-tripping. If the 'wrap_strings' option is true, strings will
        be wrapped as BSON::String, likewise.
    [3] Scalar without &quot;NV&quot; or &quot;IV&quot; representation and not identified as a
        number by notes [1] or [7].
    [4] If 'ordered' option is set, will return a tied hash that preserves
        order (deprecated 'ixhash' option still works).
    [5] If the document appears to contain a DBRef and a 'dbref_callback'
        exists, that callback is executed with the deserialized document.
    [6] Code is serialized as CODE or CODEWSCOPE depending on whether a
        scope hashref exists in BSON::Code/MongoDB::Code.
    [7] Scalar with &quot;IV&quot; internal representation or a string that looks like
        an integer if the 'prefer_numeric' option is true.
    [8] Only if the integer fits in 32 bits.
    [9] On 32-bit platforms, 64-bit integers are deserialized to
        Math::BigInt objects (even if subsequently wrapped into
        BSON::Int64 if 'wrap_scalars' is true).
</pre> <h2>THREADS</h2>
<p>Threads are never recommended in Perl, but this module is thread safe.</p> <h2>ENVIRONMENT</h2>
<ul> <li>PERL_BSON_BACKEND – if set at compile time, this will be treated as a module name. The module will be loaded and used as the BSON backend implementation. It must implement the same API as &quot;BSON::PP&quot;.</li> <li>BSON_EXTJSON - if set, serializing BSON type wrappers via &quot;TO_JSON&quot; will produce Extended JSON v2 output.</li> <li>BSON_EXTJSON_RELAXED - if producing Extended JSON output, if this is true, values will use the &quot;Relaxed&quot; form of Extended JSON, which sacrifices type round-tripping for improved human readability.</li>
</ul> <h2>SEMANTIC VERSIONING SCHEME</h2>
<p>Starting with BSON &quot;v0.999.0&quot;, this module is using a &quot;tick-tock&quot; three-part version-tuple numbering scheme: &quot;vX.Y.Z&quot;</p>
<ul> <li>In stable releases, &quot;X&quot; will be incremented for incompatible API changes.</li> <li>Even-value increments of &quot;Y&quot; indicate stable releases with new functionality. &quot;Z&quot; will be incremented for bug fixes.</li> <li>Odd-value increments of &quot;Y&quot; indicate unstable (&quot;development&quot;) releases that should not be used in production. &quot;Z&quot; increments have no semantic meaning; they indicate only successive development releases. Development releases may have API-breaking changes, usually indicated by &quot;Y&quot; equal to &quot;999&quot;.</li>
</ul> <h2>HISTORY AND ROADMAP</h2>
<p>This module was originally written by Stefan G. In 2014, he graciously transferred ongoing maintenance to MongoDB, Inc.</p>
<p>The &quot;bson_xxxx&quot; helper functions in BSON::Types were inspired by similar work in Mango::BSON by Sebastian Riedel.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Stefan G. &lt;minimalist@lavabit.com&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Eric Daniels &lt;eric.daniels@mongodb.com&gt;</li> <li>Finn &lt;toyou1995@gmail.com&gt;</li> <li>Olivier Duclos &lt;odc@cpan.org&gt;</li> <li>Pat Gunn &lt;pgunn@mongodb.com&gt;</li> <li>Petr Písař &lt;ppisar@redhat.com&gt;</li> <li>Robert Sedlacek &lt;rs@474.at&gt;</li> <li>Thomas Bloor &lt;tbsliver@shadow.cat&gt;</li> <li>Tobias Leich &lt;email@froggs.de&gt;</li> <li>Wallace Reis &lt;wallace@reis.me&gt;</li> <li>Yury Zavarin &lt;yury.zavarin@gmail.com&gt;</li> <li>Oleg Kostyuk &lt;cub@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Stefan G. and MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
