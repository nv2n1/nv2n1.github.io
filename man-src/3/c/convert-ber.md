---
title: "Convert::BER(3)"
name: "convert-ber"
section: "3"
letter: "c"
url: "/docs/linux/man/3-convert-ber/"
description: "Convert::BER – ASN.1 Basic Encoding Rules"
---

<p>Convert::BER – ASN.1 Basic Encoding Rules</p> <h2>SYNOPSIS</h2>
<pre><code>    use Convert::BER;
    
    $ber = new Convert::BER;
    
    $ber-&gt;encode(
        INTEGER =&gt; 1,
        SEQUENCE =&gt; [
            BOOLEAN =&gt; 0,
            STRING =&gt; "Hello",
        ],
        REAL =&gt; 3.7,
    );
    
    $ber-&gt;decode(
        INTEGER =&gt; \$i,
        SEQUENCE =&gt; [
            BOOLEAN =&gt; \$b,
            STRING =&gt; \$s,
        ],
        REAL =&gt; \$r,
    );</code></pre><h2>DESCRIPTION</h2>
<p><b>WARNING</b> this module is no longer supported, See Convert::ASN1</p>
<p>&quot;Convert::BER&quot; provides an OO interface to encoding and decoding data using the ASN.1 Basic Encoding Rules (BER), a platform independent way of encoding structured binary data together with the structure.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
 
<dt>new ( BUFFER )</dt> 
 
<dt>new ( opList )</dt> 
<dd>&quot;new&quot; creates a new &quot;Convert::BER&quot; object.</dd> 
<dt>encode ( opList )</dt> 
<dd>Encode data in <i>opList</i> appending to the data in the buffer.</dd> 
<dt>decode ( opList )</dt> 
<dd>Decode the data in the buffer as described by <i>opList</i>, starting where the last decode finished or position set by &quot;pos&quot;.</dd> 
<dt>buffer ( [ BUFFER ] )</dt> 
<dd>Return the buffer contents. If <i>BUFFER</i> is specified set the buffer contents and reset pos to zero.</dd> 
<dt>pos ( [ POS ] )</dt> 
<dd>Without any arguments &quot;pos&quot; returns the offset where the last decode finished, or the last offset set by &quot;pos&quot;. If <i>POS</i> is specified then <i>POS</i> will be where the next decode starts.</dd> 
<dt>tag ( )</dt> 
<dd>Returns the tag at the current position in the buffer.</dd> 
<dt>length ( )</dt> 
<dd>Returns the length of the buffer.</dd> 
<dt>error ( )</dt> 
<dd>Returns the error message associated with the last method, if any. This value is not automatically reset. If &quot;encode&quot; or &quot;decode&quot; returns undef, check this.</dd> 
<dt>dump ( [ FH ] )</dt> 
<dd>Dump the buffer to the filehandle &quot;FH&quot;, or STDERR if not specified. The output contains the hex dump of each element, and an ASN.1-like text representation of that element.</dd> 
<dt>hexdump ( [ FH ] )</dt> 
<dd>Dump the buffer to the filehandle &quot;FH&quot;, or STDERR if not specified. The output is hex with the possibly-printable text alongside.</dd>
</dl> <h2>IO METHODS</h2>
<dl> 
<dt>read ( IO )</dt> 
 
<dt>write ( IO )</dt> 
 
<dt>recv ( SOCK )</dt> 
 
<dt>send ( SOCK [, ADDR ] )</dt> 

</dl> <h2>OPLIST</h2>
<p>An <i>opList</i> is a list of <i>operator</i>-<i>value</i> pairs. An operator can be any of those defined below, or any defined by sub-classing &quot;Convert::BER&quot;, which will probably be derived from the primitives given here.</p>
<p>The <i>value</i>s depend on whether BER is being encoded or decoded:</p>
<dl> 
<dt>Encoding</dt> 
<dd>If the <i>value</i> is a scalar, just encode it. If the <i>value</i> is a reference to a list, then encode each item in the list in turn. If the <i>value</i> is a code reference, then execute the code. If the returned value is a scalar, encode that value. If the returned value is a reference to a list, encode each item in the list in turn.</dd> 
<dt>Decoding</dt> 
<dd>If the <i>value</i> is a reference to a scalar, decode the value into the scalar. If the <i>value</i> is a reference to a list, then decode all the items of this type into the list. Note that there must be at least one item to decode, otherwise the decode will fail. If the <i>value</i> is a code reference, then execute the code and decode the value into the reference returned from the evaluated code.</dd>
</dl> <h2>PRIMITIVE OPERATORS</h2>
<p>These operators encode and decode the basic primitive types defined by BER.</p> <h3>BOOLEAN</h3>
<p>A BOOLEAN value is either true or false.</p>
<dl> 
<dt>Encoding</dt> 
<dd>The <i>value</i> is tested for boolean truth, and encoded appropriately.  <pre>    # Encode a TRUE value
    $ber-&gt;encode(
        BOOLEAN =&gt; 1,
    ) or die;
    </pre> </dd> 
<dt>Decoding</dt> 
<dd>The decoded <i>value</i>s will be either 1 or 0.  <pre>    # Decode a boolean value into $bval
    $ber-&gt;decode(
        BOOLEAN =&gt; \$bval,
    ) or die;
    </pre> </dd>
</dl> <h3>INTEGER</h3>
<p>An INTEGER value is either a positive whole number, or a negative whole number, or zero. Numbers can either be native perl integers, or values of the &quot;Math::BigInt&quot; class.</p>
<dl> 
<dt>Encoding</dt> 
<dd>The <i>value</i> is the integer value to be encoded.  <pre>    $ber-&gt;encode(
        INTEGER =&gt; -123456,
    ) or die;
    </pre> </dd> 
<dt>Decoding</dt> 
<dd>The <i>value</i> will be the decoded integer value.  <pre>    $ber-&gt;decode(
        INTEGER =&gt; \$ival,
    ) or die;
    </pre> </dd>
</dl> <h3>STRING</h3>
<p>This is an OCTET STRING, which is an arbitrarily long binary value.</p>
<dl> 
<dt>Encoding</dt> 
<dd>The <i>value</i> contains the binary value to be encoded.  <pre>    $ber-&gt;encode(
        STRING =&gt; &quot;\xC0First character is hex C0&quot;,
    ) or die;
    </pre> </dd> 
<dt>Decoding</dt> 
<dd>The <i>value</i> will be the binary bytes.  <pre>    $ber-&gt;decode(
        STRING =&gt; \$sval,
    ) or die;
    </pre> </dd>
</dl> <h3>NULL</h3>
<p>There is no value for NULL. You often use NULL in ASN.1 when you want to denote that something else is absent rather than just not encoding the 'something else'.</p>
<dl> 
<dt>Encoding</dt> 
<dd>The <i>value</i>s are ignored, but must be present.  <pre>    $ber-&gt;encode(
        NULL =&gt; undef,
    ) or die;
    </pre> </dd> 
<dt>Decoding</dt> 
<dd>Dummy values are stored in the returned <i>value</i>s, as though they were present in the encoding.  <pre>    $ber-&gt;decode(
        NULL =&gt; \$nval,
    ) or die;
    </pre> </dd>
</dl> <h3>OBJECT_ID</h3>
<p>An OBJECT_ID value is an OBJECT IDENTIFIER (also called an OID). This is a hierarchically structured value that is used in protocols to uniquely identify something. For example, SNMP (the Simple Network Management Protocol) uses OIDs to denote the information being requested, and LDAP (the Lightweight Directory Access Protocol, RFC 2251) uses OIDs to denote each attribute in a directory entry.</p>
<p>Each level of the OID hierarchy is either zero or a positive integer.</p>
<dl> 
<dt>Encoding</dt> 
<dd>The <i>value</i> should be a dotted-decimal representation of the OID.  <pre>    $ber-&gt;encode(
        OBJECT_ID =&gt; '2.5.4.0', # LDAP objectClass
    ) or die;
    </pre> </dd> 
<dt>Decoding</dt> 
<dd>The <i>value</i> will be the dotted-decimal representation of the OID.  <pre>    $ber-&gt;decode(
        OBJECT_ID =&gt; \$oval,
    ) or die;
    </pre> </dd>
</dl> <h3>ENUM</h3>
<p>The ENUMERATED type is effectively the same as the INTEGER type. It exists so that friendly names can be assigned to certain integer values. To be useful, you should sub-class this operator.</p> <h3>BIT_STRING</h3>
<p>The BIT STRING type is an arbitrarily long string of bits - 0's and 1's.</p>
<dl> 
<dt>Encoding</dt> 
<dd>The <i>value</i> is a string of arbitrary 0 and 1 characters. As these are packed into 8-bit octets when encoding and there may not be a multiple of 8 bits to be encoded, trailing padding bits are added in the encoding.  <pre>    $ber-&gt;encode(
        BIT_STRING =&gt; '0011',
    ) or die;
    </pre> </dd> 
<dt>Decoding</dt> 
<dd>The <i>value</i> will be a string of 0 and 1 characters. The string will have the same number of bits as were encoded (the padding bits are ignored.)  <pre>    $ber-&gt;decode(
        BIT_STRING =&gt; \$bval,
    ) or die;
    </pre> </dd>
</dl> <h3>BIT_STRING8</h3>
<p>This is a variation of the BIT_STRING operator, which is optimized for writing bit strings which are multiples of 8-bits in length. You can use the BIT_STRING operator to decode BER encoded with the BIT_STRING8 operator (and vice-versa.)</p>
<dl> 
<dt>Encoding</dt> 
<dd>The <i>value</i> should be the packed bits to encode, <b>not</b> a string of 0 and 1 characters.  <pre>    $ber-&gt;encode(
        BIT_STRING8 =&gt; pack('B8', '10110101'),
    ) or die;
    </pre> </dd> 
<dt>Decoding</dt> 
<dd>The <i>value</i> will be the decoded packed bits.  <pre>    $ber-&gt;decode(
        BIT_STRING8 =&gt; \$bval,
    ) or die;
    </pre> </dd>
</dl> <h3>REAL</h3>
<p>The REAL type encodes an floating-point number. It requires the POSIX module.</p>
<dl> 
<dt>Encoding</dt> 
<dd>The <i>value</i> should be the number to encode.  <pre>    $ber-&gt;encode(
        REAL =&gt; 3.14159265358979,
    ) or die;
    </pre> </dd> 
<dt>Decoding</dt> 
<dd>The <i>value</i> will be the decoded floating-point value.  <pre>    $ber-&gt;decode(
        REAL =&gt; \$rval,
    );
    </pre> </dd>
</dl> <h3>ObjectDescriptor</h3>
<p>The ObjectDescriptor type encodes an ObjectDescriptor string. It is a sub-class of &quot;STRING&quot;.</p> <h3>UTF8String</h3>
<p>The UTF8String type encodes a string encoded in UTF-8. It is a sub-class of &quot;STRING&quot;.</p> <h3>NumericString</h3>
<p>The NumericString type encodes a NumericString, which is defined to only contain the characters 0-9 and space. It is a sub-class of &quot;STRING&quot;.</p> <h3>PrintableString</h3>
<p>The PrintableString type encodes a PrintableString, which is defined to only contain the characters A-Z, a-z, 0-9, space, and the punctuation characters ()-+=:',./?. It is a sub-class of &quot;STRING&quot;.</p> <h3>TeletexString/T61String</h3>
<p>The TeletexString type encodes a TeletexString, which is a string containing characters according to the T.61 character set. Each T.61 character may be one or more bytes wide. It is a sub-class of &quot;STRING&quot;.</p>
<p>T61String is an alternative name for TeletexString.</p> <h3>VideotexString</h3>
<p>The VideotexString type encodes a VideotexString, which is a string. It is a sub-class of &quot;STRING&quot;.</p> <h3>IA5String</h3>
<p>The IA5String type encodes an IA5String. IA5 (International Alphabet 5) is equivalent to US-ASCII. It is a sub-class of &quot;STRING&quot;.</p> <h3>UTCTime</h3>
<p>The UTCTime type encodes a UTCTime value. Note this value only represents years using two digits, so it is not recommended in Y2K-compliant applications. It is a sub-class of &quot;STRING&quot;.</p>
<p>UTCTime values must be strings like:</p>

<pre>    yymmddHHMM[SS]Z
or:
    yymmddHHMM[SS]sHHMM
</pre>
<p>Where yy is the year, mm is the month (01-12), dd is the day (01-31), HH is the hour (00-23), MM is the minutes (00-60). SS is the optional seconds (00-61).</p>
<p>The time is either terminated by the literal character Z, or a timezone offset. The &quot;Z&quot; character indicates Zulu time or UTC. The timezone offset specifies the sign s, which is + or -, and the difference in hours and minutes.</p> <h3>GeneralizedTime</h3>
<p>The GeneralizedTime type encodes a GeneralizedTime value. Unlike &quot;UTCTime&quot; it represents years using 4 digits, so is Y2K-compliant. It is a sub-class of &quot;STRING&quot;.</p>
<p>GeneralizedTime values must be strings like:</p>

<pre>    yyyymmddHHMM[SS][.U][Z]
or:
    yyyymmddHHMM[SS][.U]sHHMM
</pre>
<p>Where yyyy is the year, mm is the month (01-12), dd is the day (01-31), HH is the hour (00-23), MM is the minutes (00-60). SS is the optional seconds (00-61). U is the optional fractional seconds value; a comma is permitted instead of a dot before this value.</p>
<p>The time may be terminated by the literal character Z, or a timezone offset. The &quot;Z&quot; character indicates Zulu time or UTC. The timezone offset specifies the sign s, which is + or -, and the difference in hours and minutes. If there is timezone specified UTC is assumed.</p> <h3>GraphicString</h3>
<p>The GraphicString type encodes a GraphicString value. It is a sub-class of &quot;STRING&quot;.</p> <h3>VisibleString/ISO646String</h3>
<p>The VisibleString type encodes a VisibleString value, which is a value using the ISO646 character set. It is a sub-class of &quot;STRING&quot;.</p>
<p>ISO646String is an alternative name for VisibleString.</p> <h3>GeneralString</h3>
<p>The GeneralString type encodes a GeneralString value. It is a sub-class of &quot;STRING&quot;.</p> <h3>UniversalString/CharacterString</h3>
<p>The UniveralString type encodes a UniveralString value, which is a value using the ISO10646 character set. Each character in ISO10646 is 4-bytes wide. It is a sub-class of &quot;STRING&quot;.</p>
<p>CharacterString is an alternative name for UniversalString.</p> <h3>BMPString</h3>
<p>The BMPString type encodes a BMPString value, which is a value using the Unicode character set. Each character in the Unicode character set is 2-bytes wide. It is a sub-class of &quot;STRING&quot;.</p> <h2>CONSTRUCTED OPERATORS</h2>
<p>These operators are used to build constructed types, which contain values in different types, like a C structure.</p> <h3>SEQUENCE</h3>
<p>A SEQUENCE is a complex type that contains other types, a bit like a C structure. Elements inside a SEQUENCE are encoded and decoded in the order given.</p>
<dl> 
<dt>Encoding</dt> 
<dd>The <i>value</i> should be a reference to an array containing another <i>opList</i> which defines the elements inside the SEQUENCE.  <pre>    $ber-&gt;encode(
        SEQUENCE =&gt; [
            INTEGER =&gt; 123,
            BOOLEAN =&gt; [ 1, 0 ],
        ]
    ) or die;
    </pre> </dd> 
<dt>Decoding</dt> 
<dd>The <i>value</i> should a reference to an array that contains the <i>opList</i> which decodes the contents of the SEQUENCE.  <pre>    $ber-&gt;decode(
        SEQUENCE =&gt; [
            INTEGER =&gt; \$ival,
            BOOLEAN =&gt; \@bvals,
        ]
    ) or die;
    </pre> </dd>
</dl> <h3>SET</h3>
<p>A SET is an complex type that contains other types, rather like a SEQUENCE. Elements inside a SET may be present in any order.</p>
<dl> 
<dt>Encoding</dt> 
<dd>The <i>value</i> is the same as for the SEQUENCE operator.  <pre>    $ber-&gt;encode(
        SET =&gt; [
            INTEGER =&gt; 13,
            STRING =&gt; 'Hello',
        ]
    ) or die;
    </pre> </dd> 
<dt>Decoding</dt> 
<dd>The <i>value</i> should be a reference to an <b>equivalent</b> <i>opList</i> to that used to encode the SET. The ordering of the <i>opList</i> should not matter.  <pre>    $ber-&gt;decode(
        SET =&gt; [
            STRING =&gt; \$sval,
            INTEGER =&gt; \$ival,
        ]
    ) or die;
    </pre> </dd>
</dl> <h3>SEQUENCE_OF</h3>
<p>A SEQUENCE_OF is an ordered list of other types.</p>
<dl> 
<dt>Encoding</dt> 
<dd>The <i>value</i> is a <i>ref</i> followed by an <i>opList</i>. The <i>ref</i> must be a reference to a list or a hash: if it is to a list, then the <i>opList</i> will be repeated once for every element in the list. If it is to a hash, then the <i>opList</i> will be repeated once for every key in the hash (note that ordering of keys in a hash is not guaranteed by perl.) <p>The remaining <i>opList</i> will then usually contain <i>value</i>s which are code references. If the <i>ref</i> is to a list, then the contents of that item in the list are passed as the only argument to the code reference. If the <i>ref</i> is to a hash, then only the key is passed to the code.</p>  <pre>    @vals = ( [ 10, 'Foo' ], [ 20, 'Bar' ] ); # List of refs to lists
    $ber-&gt;encode(
        SEQUENCE_OF =&gt; [ \@vals,
            SEQUENCE =&gt; [
                INTEGER =&gt; sub { $_[0][0] }, # Passed a ref to the inner list
                STRING =&gt; sub { $_[0][1] }, # Passed a ref to the inner list
            ]
        ]
    ) or die;
    %hash = ( 40 =&gt; 'Baz', 30 =&gt; 'Bletch' ); # Just a hash
    $ber-&gt;decode(
        SEQUENCE_OF =&gt; [ \%hash,
            SEQUENCE =&gt; [
                INTEGER =&gt; sub { $_[0] }, # Passed the key
                STRING =&gt; sub { $hash{$_[0]} }, # Passed the key
            ]
        ]
    );
    </pre> </dd> 
<dt>Decoding</dt> 
<dd>The <i>value</i> must be a reference to a list containing a <i>ref</i> and an <i>opList</i>. The <i>ref</i> must always be a reference to a scalar. Each value in the &lt;opList&gt; is usually a code reference. The code referenced is called with the value of the <i>ref</i> (dereferenced); the value of the <i>ref</i> is incremented for each item in the SEQUENCE_OF.  <pre>    $ber-&gt;decode(
        SEQUENCE_OF =&gt; [ \$count,
            # In the following subs, make space at the end of an array, and
            # return a reference to that newly created space.
            SEQUENCE =&gt; [
                INTEGER =&gt; sub { $ival[$_[0]] = undef; \$ival[-1] },
                STRING =&gt; sub { $sval[$_[0]] = undef; \$sval[-1] },
            ]
        ]
    ) or die;
    </pre> </dd>
</dl> <h3>SET_OF</h3>
<p>A SET_OF is an unordered list. This is treated in an identical way to a SEQUENCE_OF, except that no ordering should be inferred from the list passed or returned.</p> <h2>SPECIAL OPERATORS</h2> <h3>BER</h3>
<p>It is sometimes useful to construct or deconstruct BER encodings in several pieces. The BER operator lets you do this.</p>
<dl> 
<dt>Encoding</dt> 
<dd>The <i>value</i> should be another &quot;Convert::BER&quot; object, which will be inserted into the buffer. If <i>value</i> is undefined then nothing is added.  <pre>    $tmp-&gt;encode(
        SEQUENCE =&gt; [
            INTEGER =&gt; 20,
            STRING =&gt; 'Foo',
        ]
    );
    $ber-&gt;encode(
        BER =&gt; $tmp,
        BOOLEAN =&gt; 1
    );
    </pre> </dd> 
<dt>Decoding</dt> 
<dd><i>value</i> should be a reference to a scalar, which will contain a &quot;Convert::BER&quot; object. This object will contain the remainder of the current sequence or set being decoded.  <pre>    # After this, ber2 will contain the encoded INTEGER B&lt;and&gt; STRING.
    # sval will be ignored and left undefined, but bval will be decoded. The
    # decode of ber2 will return the integer and string values.
    $ber-&gt;decode(
        SEQUENCE =&gt; [
            BER =&gt; \$ber2,
            STRING =&gt; \$sval,
        ],
        BOOLEAN =&gt; \$bval,
    );
    $ber2-&gt;decode(
        INTEGER =&gt; \$ival,
        STRING =&gt; \$sval2,
    );
    </pre> </dd>
</dl> <h3>ANY</h3>
<p>This is like the &quot;BER&quot; operator except that when decoding only the next item is decoded and placed into the &quot;Convert::BER&quot; object returned. There is no difference when encoding.</p>
<dl> 
<dt>Decoding</dt> 
<dd><i>value</i> should be a reference to a scalar, which will contain a &quot;Convert::BER&quot; object. This object will only contain the next single item in the current sequence being decoded.  <pre>    # After this, ber2 will decode further, and ival and sval
    # will be decoded.
    $ber-&gt;decode(
        INTEGER = \$ival,
        ANY =&gt; \$ber2,
        STRING =&gt; \$sval,
    );
    </pre> </dd>
</dl> <h3>OPTIONAL</h3>
<p>This operator allows you to specify that an element is absent from the encoding.</p>
<dl> 
<dt>Encoding</dt> 
<dd>The <i>value</i> should be a reference to another list with another <i>opList</i>. If all of the values of the inner <i>opList</i> are defined, the entire OPTIONAL <i>value</i> will be encoded, otherwise it will be omitted.  <pre>    $ber-&gt;encode(
        SEQUENCE =&gt; [
            INTEGER =&gt; 16, # Will be encoded
            OPTIONAL =&gt; [
                INTEGER =&gt; undef, # Will not be encoded
            ],
            STRING =&gt; 'Foo', # Will be encoded
        ]
    );
    </pre> </dd> 
<dt>Decoding</dt> 
<dd>The contents of <i>value</i> are decoded if possible, if not then decode continues at the next <i>operator</i>-<i>value</i> pair.  <pre>    $ber-&gt;decode(
        SEQUENCE =&gt; [
            INTEGER =&gt; \$ival1,
            OPTIONAL =&gt; [
                INTEGER =&gt; \$ival2,
            ],
            STRING =&gt; \$sval,
        ]
    );
    </pre> </dd>
</dl> <h3>CHOICE</h3>
<p>The <i>opList</i> is a list of alternate <i>operator</i>-<i>value</i> pairs. Only one will be encoded, and only one will be decoded.</p>
<dl> 
<dt>Encoding</dt> 
<dd>A scalar at the start of the <i>opList</i> identifies which <i>opList</i> alternative to use for encoding the value. A value of 0 means the first one is used, 1 means the second one, etc.  <pre>    # Encode the BMPString alternate of the CHOICE
    $ber-&gt;encode(
        CHOICE =&gt; [ 2,
            PrintableString =&gt; 'Printable',
            TeletexString   =&gt; 'Teletex/T61',
            BMPString       =&gt; 'BMP/Unicode',
            UniversalString =&gt; 'Universal/ISO10646',
        ]
    ) or die;
    </pre> </dd> 
<dt>Decoding</dt> 
<dd>A reference to a scalar at the start of the <i>opList</i> is used to store which alternative is decoded (0 for the first one, 1 for the second one, etc.) Pass undef instead of the ref if you don't care about this, or you store all the alternate values in different variables.  <pre>    # Decode the above.
    # Afterwards, $alt will be set to 2, $str will be set to 'BMP/Unicode'.
    $ber-&gt;decode(
        CHOICE =&gt; [ \$alt,
            PrintableString =&gt; \$str,
            TeletexString   =&gt; \$str,
            BMPString       =&gt; \$str,
            UniversalString =&gt; \$str,
        ]
    ) or die;
    </pre> </dd>
</dl> <h2>TAGS</h2>
<p>In BER everything being encoded has a tag, a length, and a value. Normally the tag is derived from the operator - so INTEGER has a different tag from a BOOLEAN, for instance.</p>
<p>In some applications it is necessary to change the tags used. For example, a SET may need to contain two different INTEGER values. Tags may be changed in two ways, either IMPLICITly or EXPLICITly. With IMPLICIT tagging, the new tag completely replaces the old tag. With EXPLICIT tagging, the new tag is used <b>as well as</b> the old tag.</p>
<p>&quot;Convert::BER&quot; supports two ways of using IMPLICIT tagging. One method is to sub-class &quot;Convert::BER&quot;, which is described in the next section. For small applications or those that think sub-classing is just too much then the operator may be passed an arrayref. The array must contain two elements, the first is the usual operator name and the second is the tag value to use, as shown below.</p>

<pre>    $ber-&gt;encode(
        [ SEQUENCE =&gt; 0x34 ] =&gt; [
            INTEGER =&gt; 10,
            STRING  =&gt; &quot;A&quot;
        ]
    ) or die;
</pre>
<p>This will encode a sequence, with a tag value of 0x34, which will contain and integer and a string which will have their default tag values.</p>
<p>You may wish to construct your tags using some pre-defined functions such as &amp;Convert::BER::BER_APPLICATION, &amp;Convert::BER::BER_CONTEXT, etc, instead of calculating the tag values yourself.</p>
<p>To use EXPLICIT tagging, enclose the original element in a SEQUENCE, and just override the SEQUENCE's tag as above. Don't forget to set the constructed bit using &amp;Convert::BER::BER_CONSTRUCTOR. For example, the ASN.1 definition:</p>

<pre>    Foo ::= SEQUENCE {
        [0] EXPLICIT INTEGER,
        INTEGER
    }
</pre>
<p>might be encoded using this:</p>

<pre>    $ber-&gt;encode(
        SEQUENCE =&gt; [
            [ SEQUENCE =&gt; &amp;Convert::BER::BER_CONTEXT |
                          &amp;Convert::BER::BER_CONSTRUCTOR | 0 ] =&gt; [
                INTEGER =&gt; 10,
            ],
            INTEGER =&gt; 11,
        ],
    ) or die;
</pre> <h2>SUB-CLASSING</h2>
<p>For large applications where operators with non default tags are used a lot the above mechanism can be very error-prone. For this reason, &quot;Convert::BER&quot; may be sub-classed.</p>
<p>To do this the sub-class must call a static method &quot;define&quot;. The arguments to &quot;define&quot; is a list of arrayrefs. Each arrayref will define one new operator. Each arrayref contains three values, the first is the name of the operator, the second is how the data is encoded and the third is the tag value. To aid with the creation of these arguments &quot;Convert::BER&quot; exports some variables and constant subroutines.</p>
<p>For each operator defined by &quot;Convert::BER&quot;, or a &quot;Convert::BER&quot; sub-class, a scalar variable with the same name is available for import, for example $INTEGER is available from &quot;Convert::BER&quot;. And any operators defined by a new sub-class will be available for import from that class. One of these variables may be used as the second element of each arrayref.</p>
<p>&quot;Convert::BER&quot; also exports some constant subroutines that can be used to create the tag value. The subroutines exported are:</p>

<pre>        BER_BOOLEAN
        BER_INTEGER
        BER_BIT_STR
        BER_OCTET_STR
        BER_NULL
        BER_OBJECT_ID
        BER_SEQUENCE
        BER_SET
    
        BER_UNIVERSAL
        BER_APPLICATION
        BER_CONTEXT
        BER_PRIVATE
        BER_PRIMITIVE
        BER_CONSTRUCTOR
</pre>
<p>&quot;Convert::BER&quot; also provides a subroutine called &quot;ber_tag&quot; to calculate an integer value that will be used to represent a tag. For tags with values less than 30 this is not needed, but for tags &gt;= 30 then tag value passed for an operator definition must be the result of &quot;ber_tag&quot;</p>
<p>&quot;ber_tag&quot; takes two arguments, the first is the tag class and the second is the tag value.</p>
<p>Using this information a sub-class of Convert::BER can be created as shown below.</p>

<pre>    package Net::LDAP::BER;
    use Convert::BER qw(/^(\$|BER_)/);
    use strict;
    use vars qw($VERSION @ISA);
    @ISA = qw(Convert::BER);
    $VERSION = &quot;1.00&quot;;
    Net::LDAP::BER-&gt;define(
      # Name            Type      Tag
      ########################################
      [ REQ_UNBIND     =&gt; $NULL,
                          BER_APPLICATION                   | 0x02 ],
    
      [ REQ_COMPARE    =&gt; $SEQUENCE,
                          BER_APPLICATION | BER_CONSTRUCTOR | 0x0E ],
    
      [ REQ_ABANDON    =&gt; $INTEGER,
                          ber_tag(BER_APPLICATION, 0x10) ],
    );
</pre>
<p>This will create a new class &quot;Net::LDAP::BER&quot; which has three new operators available. This class then may be used as follows</p>

<pre>    $ber = new Net::LDAP::BER;
    
    $ber-&gt;encode(
        REQ_UNBIND =&gt; 0,
        REQ_COMPARE =&gt; [
            REQ_ABANDON =&gt; 123,
        ]
    );
    $ber-&gt;decode(
        REQ_UNBIND =&gt; \$var,
        REQ_COMPARE =&gt; [
            REQ_ABANDON =&gt; \$num,
        ]
    );
</pre>
<p>Which will encode or decode the data using the formats and tags defined in the &quot;Net::LDAP::BER&quot; sub-class. It also helps to make the code more readable.</p> <h3>DEFINING NEW PACKING OPERATORS</h3>
<p>As well as defining new operators which inherit from existing operators it is also possible to define a new operator and how data is encoded and decoded. The interface for doing this is still changing but will be documented here when it is done. To be continued ...</p> <h2>LIMITATIONS</h2>
<p>Convert::BER cannot support tags that contain more bits than can be stored in a scalar variable, typically this is 32 bits.</p>
<p>Convert::BER cannot support items that have a packed length which cannot be stored in 32 bits.</p> <h2>BUGS</h2>
<p>The &quot;SET&quot; decode method fails if the encoded order is different to the <i>opList</i> order.</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com&gt;</p>
<p>Significant POD updates from Chris Ridd &lt;Chris.Ridd@messagingdirect.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1995-2000 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
